# 6번 CSV 3종 생성 + 읽어서 검증 + 대조.md 에 덧붙임
import csv, io, sys, importlib.util, os
spec_path, out = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location("s", spec_path); m = importlib.util.module_from_spec(sp); sys.dont_write_bytecode = True; sp.loader.exec_module(m)
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\r\n")
w.writerow(["주문번호", "주문일", "고객명", "상품명", "수량", "단가", "금액"])
for o in m.ORDERS:
    w.writerow(list(o) + [o[4] * o[5]])
text = buf.getvalue()
files = {"orders_utf8.csv": text.encode("utf-8"), "orders_utf8_bom.csv": text.encode("utf-8-sig"), "orders_cp949.csv": text.encode("cp949")}
for n, b in files.items():
    open(os.path.join(out, n), "wb").write(b)
lines = ["", "## CSV 3종 인코딩 실측 (파이썬으로 다시 읽어 확인)", "",
         "같은 내용(가상 주문 10줄 + 머리글, 줄바꿈 CRLF, 쉼표 구분)을 세 인코딩으로 저장.", "",
         "| 파일 | 바이트 수 | 앞 3바이트(hex) | 첫 글자 '주'의 바이트(hex) | 읽기 확인 |", "|-|-|-|-|-|"]
ok_all = True
for n, b in files.items():
    enc = {"orders_utf8.csv": "utf-8", "orders_utf8_bom.csv": "utf-8-sig", "orders_cp949.csv": "cp949"}[n]
    raw = open(os.path.join(out, n), "rb").read()
    back = raw.decode(enc)
    ok = back == text and len(back.splitlines()) == 11
    if n == "orders_utf8.csv":
        ok = ok and not raw.startswith(b"\xef\xbb\xbf")
    if n == "orders_utf8_bom.csv":
        ok = ok and raw.startswith(b"\xef\xbb\xbf")
    first = "주".encode("cp949" if enc == "cp949" else "utf-8").hex()
    # 다른 인코딩으로 잘못 읽으면 어떻게 되는지(파이썬 기준 참고값)
    ok_all &= ok
    lines.append(f"| {n} | {len(raw)} | {raw[:3].hex()} | {first} | {'✔ ' + enc + '로 디코드 일치, 11줄' if ok else '✖'} |")
wrong = files["orders_cp949.csv"].decode("utf-8", "replace").splitlines()[1][:40]
wrong2 = files["orders_utf8.csv"].decode("cp949", "replace").splitlines()[1][:40]
lines += ["", "참고(파이썬에서 일부러 틀린 인코딩으로 읽은 첫 데이터 줄 일부, 구글 시트 실측은 캡처 단계에서 확인):",
          f"- CP949 파일을 UTF-8로 읽음: `{wrong}`", f"- UTF-8 파일을 CP949로 읽음: `{wrong2}`",
          "", "※ 구글 시트 가져오기에서 어느 파일이 깨지는지는 아직 확인 전입니다(캡처 단계 needs_ui 4장에서 실측).",
          "※ 합계 기준: 줄 수 10, 수량 합계 19, 금액 합계 " + f"{sum(o[4]*o[5] for o in m.ORDERS):,}" + " (xlsx 대조와 동일)."]
with open(os.path.join(out, "대조.md"), "a", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("CSV", "✔" if ok_all else "✖")
sys.exit(0 if ok_all else 1)
