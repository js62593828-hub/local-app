# 15번: 글자 PDF(fpdf2) + 스캔형 PDF(Pillow 이미지만) + 원문.txt
import os, sys, io, json
from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
FONT = "C:/Windows/Fonts/malgun.ttf"; FONTB = "C:/Windows/Fonts/malgunbd.ttf"
PAGES = [
  {"title": "2026년 4분기 물품 구매 현황 보고", "blocks": [
    ("p", ["이 문서는 가상의 사무용품 구매 내역을 정리한 예시입니다.",
           "작성 부서는 총무팀이며 기준일은 2026년 12월 8일입니다.",
           "실제 회사와 사람 이름은 사용하지 않았습니다."]),
    ("h", "1. 구매 개요"),
    ("p", ["4분기 동안 사무용품 다섯 종류를 구매했습니다.",
           "총 구매 금액은 1,130,000원이며 전 분기보다 8% 늘었습니다.",
           "증가한 이유는 신규 입사자 장비 준비 때문입니다.",
           "주문은 매월 첫째 주에 한 번씩 모아서 진행했습니다."]),
    ("h", "2. 확인한 내용"),
    ("p", ["거래처 세 곳의 견적을 비교해 가장 낮은 곳을 골랐습니다.",
           "배송은 평균 이틀이 걸렸고 반품 건은 없었습니다.",
           "영수증은 총무팀 공유 폴더에 PDF로 보관합니다."])]},
  {"title": "3. 품목별 구매 내역", "blocks": [
    ("p", ["아래 표는 품목별 수량과 금액을 정리한 것입니다.",
           "금액은 부가세 포함이며 단위는 원입니다."]),
    ("t", [["품목", "수량", "단가", "금액"],
           ["무선 마우스", "12", "18,000", "216,000"],
           ["모니터 받침대", "8", "21,000", "168,000"],
           ["노트북 파우치", "15", "12,000", "180,000"],
           ["USB 허브", "10", "32,000", "320,000"],
           ["스탠딩 거치대", "6", "41,000", "246,000"],
           ["합계", "51", "", "1,130,000"]]),
    ("h", "4. 다음 계획"),
    ("p", ["내년 1분기에는 의자와 책상 정리함을 추가로 구매합니다.",
           "예산안은 1월 둘째 주 회의에서 확정할 예정입니다.",
           "문의는 총무팀 내선 번호 1234로 연락해 주세요."])]},
]
# 원문.txt
txt = []
for i, pg in enumerate(PAGES, 1):
    txt.append(f"[{i}쪽]"); txt.append(pg["title"])
    for kind, v in pg["blocks"]:
        if kind == "p": txt += v
        elif kind == "h": txt.append(v)
        else:
            for r in v: txt.append(" | ".join(r))
    txt.append("")
open(os.path.join(out, "원문.txt"), "w", encoding="utf-8").write("\n".join(txt))
# 레이아웃(mm)
LM, TOP, LH, TBL_ROW, COLW = 20, 25, 8.0, 10.0, [60, 25, 40, 45]
def layout(pg):
    """ (kind, x, y, text, extra) 목록을 만든다 — 두 PDF가 같은 좌표를 쓴다 """
    y = TOP; ops = [("title", LM, y, pg["title"], None)]; y += 16
    for kind, v in pg["blocks"]:
        if kind == "p":
            for ln in v: ops.append(("text", LM, y, ln, None)); y += LH
            y += 3
        elif kind == "h":
            y += 2; ops.append(("head", LM, y, v, None)); y += LH + 1
        else:
            for ri, r in enumerate(v):
                x = LM
                for ci, cell in enumerate(r):
                    ops.append(("cell", x, y, cell, (COLW[ci], TBL_ROW, ri == 0 or ri == len(v) - 1, ci)))
                    x += COLW[ci]
                y += TBL_ROW
            y += 4
    return ops
# 글자 PDF
pdf = FPDF(unit="mm", format="A4"); pdf.set_auto_page_break(False)
pdf.add_font("mg", "", FONT); pdf.add_font("mg", "B", FONTB)
for pg in PAGES:
    pdf.add_page()
    for k, x, y, t, ex in layout(pg):
        if k == "title": pdf.set_font("mg", "B", 17); pdf.text(x, y + 6, t)
        elif k == "head": pdf.set_font("mg", "B", 13); pdf.text(x, y + 6, t)
        elif k == "text": pdf.set_font("mg", "", 11); pdf.text(x, y + 6, t)
        else:
            w, h, bold, ci = ex
            pdf.rect(x, y, w, h)
            pdf.set_font("mg", "B" if bold else "", 11)
            tw = pdf.get_string_width(t)
            tx = x + w - 3 - tw if ci >= 1 else x + 3
            pdf.text(tx, y + 6.8, t)
pdf.output(os.path.join(out, "sample_text.pdf"))
# 스캔형 PDF (이미지만): 150dpi
DPI = 150; S = DPI / 25.4
W, H = int(210 * S), int(297 * S)
fonts = {s: (ImageFont.truetype(FONT, int(s * 1.0 * DPI / 72)), ImageFont.truetype(FONTB, int(s * DPI / 72))) for s in (11, 13, 17)}
imgs = []
for pg in PAGES:
    im = Image.new("L", (W, H), 255); d = ImageDraw.Draw(im)
    for k, x, y, t, ex in layout(pg):
        px, py = x * S, y * S
        if k == "title": d.text((px, py + 1 * S), t, font=fonts[17][1], fill=0)
        elif k == "head": d.text((px, py + 1.2 * S), t, font=fonts[13][1], fill=0)
        elif k == "text": d.text((px, py + 1.6 * S), t, font=fonts[11][0], fill=0)
        else:
            w, h, bold, ci = ex
            d.rectangle([px, py, px + w * S, py + h * S], outline=0, width=2)
            f = fonts[11][1 if bold else 0]
            tw = d.textlength(t, font=f)
            tx = px + (w - 3) * S - tw if ci >= 1 else px + 3 * S
            d.text((tx, py + 2.4 * S), t, font=f, fill=0)
    # 스캔 느낌: 아주 약한 기울기와 회색 잡음 없이 대비만 낮춤(결과 재현성 위해 무작위 없음)
    im = im.rotate(0.4, resample=Image.BICUBIC, fillcolor=255)
    imgs.append(im)
imgs[0].save(os.path.join(out, "sample_scan.pdf"), "PDF", resolution=DPI, save_all=True, append_images=imgs[1:])
for i, im in enumerate(imgs, 1):
    im.save(os.path.join(out, f"_scan_page{i}.png"))
print("pdf made")
