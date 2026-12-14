# -*- coding: utf-8 -*-
"""업무도구 원고 검사(읽기 전용). lt_draft_check.py 를 바탕으로 새로 만든 것(글자 수 하한·alt 줄 수·FAQ 쌍·해요체 기준 없음).

사용: python tools/wt_draft_check.py <글 폴더> [<글 폴더> ...]
글 폴더 = 원고.md · 대조.json · captures.json · captures/  (같은 상위 폴더의 다른 글과 문장 겹침을 본다)
원고.md = 코드 블록 A(본문) + 코드 블록 B(메타데이터)
  A: '제목: …' 줄, 본문, 캡처 자리 '{{CAPTURE:captures/01_x.jpg|설명}}', 예제 줄 '{{EXAMPLE:파일.xlsx}}'
  B: '키워드: …' '카테고리: …' '메타 디스크립션: …' '본문 값: 시트!칸=본문에 쓴 표기' (여러 줄 가능)
발행된 글 목록: pipeline/worktools_drafts/published.json  [{"url": ..., "title": ...}]
사람이 눈으로 볼 것(도구가 못 봄): 캡처 그림 안에 계정 정보가 남았는지, 문장이 캡처 화면과 맞는지."""
import glob
import os
import re
import sys

import wt_common as C

BANNED = ["무조건", "100%", "역대급", "완벽하게 해결", "반드시 해결", "제가 직접 써", "써 보니", "회사에서 일하면서"]
OFFICIAL = ("support.microsoft.com", "learn.microsoft.com", "support.google.com", "help.openai.com",
            "support.claude.com", "notion.com/help", "notion.com/ko/help", "helpx.adobe.com")
CAPTURE = re.compile(r"\{\{CAPTURE:([^|}]+)(?:\|([^}]*))?\}\}")
URL = re.compile(r"https?://[^\s)\]\"'<>]+")


def split_blocks(md):
    blocks = re.findall(r"^```[^\n]*\n(.*?)^```", md, flags=re.MULTILINE | re.DOTALL)
    return (blocks[0] if blocks else ""), (blocks[1] if len(blocks) > 1 else "")


def sentences(body):
    body = CAPTURE.sub("", body)
    out = set()
    for line in body.splitlines():
        if line.startswith(("|", "#", "제목:", "{{")):
            continue
        for s in re.split(r"(?<=[.?!])\s+", URL.sub("", line)):
            n = re.sub(r"[\s*_`>-]+", "", s)
            if len(n) >= 25:
                out.add(n)
    return out


def norm_formula(s):
    # 파일에 저장된 새 함수 접두어(_xlfn. 등)는 독자가 입력하는 모양과 같게 뗀다
    return re.sub(r"_XL(FN|WS|UDF)\.", "", re.sub(r"\s+", "", s).upper())


def extra_known(folder):
    """대조.json 셀 수식 밖에서 확인된 수식: 예제 xlsx 의 조건부 서식·데이터 유효성 규칙,
    그리고 대조.md·캡처_관찰.md(실제로 확인·관찰한 기록)에 적힌 수식."""
    forms, text = set(), ""
    for x in glob.glob(os.path.join(folder, "*.xlsx")):
        try:
            import openpyxl
            wb = openpyxl.load_workbook(x)
            for ws in wb.worksheets:
                for rng in ws.conditional_formatting:
                    for r in rng.rules:
                        for f in (r.formula or []):
                            forms.add(norm_formula("=" + f.lstrip("=")))
                for dv in ws.data_validations.dataValidation:
                    if dv.formula1:
                        forms.add(norm_formula("=" + dv.formula1.lstrip("=")))
        except Exception:
            pass
    for name in ("대조.md", "캡처_관찰.md"):
        p = os.path.join(folder, name)
        if os.path.exists(p):
            text += norm_formula(open(p, encoding="utf-8").read())
    return forms, text


def field(block, name):
    m = re.search(rf"^{name}:[ \t]*(.*?)[ \t]*$", block, flags=re.MULTILINE)
    return m.group(1) if m else ""


def check(folder, published):
    items = []

    def add(name, ok, msg):
        items.append((name, ok, msg))

    path = os.path.join(folder, "원고.md")
    if not os.path.exists(path):
        return [("원고", False, "원고.md 없음")], None
    a, b = split_blocks(open(path, encoding="utf-8").read())
    if not a or not b:
        return [("원고", False, "코드 블록 A(본문)·B(메타데이터) 둘 다 필요")], None
    chars = len(re.sub(r"\s+", "", URL.sub("", re.sub(r"\{\{.*?\}\}|^제목:.*$|[#*`|]", "", a, flags=re.MULTILINE))))

    cap = C.read_json(os.path.join(folder, "captures.json"), {}) or {}
    good = {s["file"]: s for s in cap.get("shots", [])
            if s.get("ok") and s.get("desc") and os.path.exists(os.path.join(folder, s["file"]))}
    used = CAPTURE.findall(a)
    names = [u[0].strip() for u in used]
    bad = [n for n in names if n not in good]
    add("캡처 3장 이상", len(set(names) & set(good)) >= 3 and not bad,
        f"본문 {len(set(names))}장" + (f" · 없는/가림 확인 안 된 캡처 {bad}" if bad else ""))
    nodesc = [n for n, d in used if not d.strip()]
    add("캡처 설명 줄", bool(used) and not nodesc, "모두 있음" if used and not nodesc else f"설명 없음 {nodesc or '(캡처 없음)'}")

    dj = C.read_json(os.path.join(folder, "대조.json"), None)
    problems = []
    in_formulas = re.findall(r"`(=[^`\n]+)`", a) + [ln.strip() for ln in a.splitlines() if ln.strip().startswith("=")]
    no_calc = (dj is None and os.path.exists(os.path.join(folder, "대조.md"))
               and not in_formulas)
    if no_calc:
        pass  # 수식 없는 글(예: PDF): 엑셀 예제가 없어 대조.md 로 사람이 대조, 본문에 수식이 없으면 통과
    elif dj and not dj.get("ok") and dj.get("status") in ("✔", "해당 없음"):
        pass  # 새 형식(status): 수식 없는 글이거나 대조.md 로 확인한 글
    elif not dj or not dj.get("ok"):
        problems.append("대조.json 이 없거나 ✖")
    else:
        known = [norm_formula(f) for f in dj["formulas"]]
        rule_forms, record_text = extra_known(folder)
        for f in in_formulas:
            n = norm_formula(f)
            if n not in known and n not in rule_forms and n not in record_text:
                problems.append(f"예제에 없는 수식 {f}")
        cells = {f"{c['sheet']}!{c['cell']}" for c in dj["checks"]}
        values = re.findall(r"^본문 값:[ \t]*([^=\n]+![A-Z]+\d+)=(.+?)[ \t]*$", b, flags=re.MULTILINE)
        if not values:
            problems.append("'본문 값:' 줄 없음")
        for ref, shown in values:
            if ref not in cells:
                problems.append(f"{ref} 는 대조한 칸이 아님")
                continue
            row = next(c for c in dj["checks"] if f"{c['sheet']}!{c['cell']}" == ref)
            v = row["excel"]
            ok_forms = {str(v)}
            if isinstance(v, bool):
                ok_forms |= {str(v).upper()}
            elif isinstance(v, (int, float)):
                ok_forms |= {f"{v:,.1f}", f"{v:,.2f}", f"{v:.1f}", f"{v:.2f}",
                             f"{v * 100:.0f}%", f"{v * 100:.1f}%"}
                ok_forms |= {f"{v:,.0f}", f"{v:g}"}
                mins = round(v * 1440)
                ok_forms |= {f"{mins // 60}:{mins % 60:02d}", f"{mins // 60 % 24}:{mins % 60:02d}"}
            if shown not in ok_forms:
                problems.append(f"{ref} 본문 표기 '{shown}' ≠ 예제 값 {v}")
            elif shown not in a:
                problems.append(f"{ref} 값 '{shown}' 이 본문에 없음")
    add("수식·값 대조", not problems, "일치" if not problems else "; ".join(problems))

    mine = sentences(a)
    dup = []
    for other in glob.glob(os.path.join(os.path.dirname(os.path.abspath(folder)), "*", "원고.md")):
        if os.path.abspath(other) == os.path.abspath(path):
            continue
        for s in mine & sentences(split_blocks(open(other, encoding="utf-8").read())[0]):
            dup.append(f"{os.path.basename(os.path.dirname(other))}: {s[:30]}…")
    add("다른 글과 문장 겹침", not dup, "없음" if not dup else f"{len(dup)}개 — " + " / ".join(dup[:3]))

    hits = [w for w in BANNED if w in a or w in b]
    add("금지 표현", not hits, "0개" if not hits else ", ".join(hits))

    title, kw = field(a, "제목"), field(b, "키워드")
    squash = lambda s: re.sub(r"[\s,]+", "", s).upper()  # noqa: E731
    first = squash(kw.split()[0]) if kw.split() else ""
    add("제목 키워드 앞쪽", bool(first) and first in squash(title)[:len(first) + 8], f"'{title}' / 키워드 '{kw}'")
    add("카테고리", field(b, "카테고리") in C.CATEGORIES, f"'{field(b, '카테고리')}'")
    add("메타 디스크립션", bool(field(b, "메타 디스크립션")), "있음" if field(b, "메타 디스크립션") else "없음")

    urls = [u.rstrip(".,") for u in URL.findall(a)]
    official = [u for u in urls if any(d in u for d in OFFICIAL)]
    add("공식 도움말 링크 1개", len(official) == 1, f"{len(official)}개")
    pub = {p["url"] for p in published}
    others = [u for u in urls if u not in official]
    wrong = [u for u in others if u not in pub]
    need = min(2, len(pub))
    add("내부 링크", not wrong and need <= len(others) <= 3,
        f"{len(others)}개(발행 글 {len(pub)}편, 필요 {need}~3)" + (f" · 발행 안 된 주소 {wrong}" if wrong else ""))
    if glob.glob(os.path.join(folder, "*.xlsx")):
        add("예제 내려받기 줄", "{{EXAMPLE:" in a, "있음" if "{{EXAMPLE:" in a else "없음")
    return items, chars


def main():
    folders = sys.argv[1:]
    if not folders:
        sys.exit(__doc__)
    published = C.read_json(os.path.join(C.DRAFTS, "published.json"), []) or []
    # 31편부터: link_targets.json 중 이 글보다 앞 번호 글만 링크 가능(예약 글 포함, 이 글보다 먼저 공개됨)
    targets = C.read_json(os.path.join(C.DRAFTS, "link_targets.json"), []) or []
    fails = 0
    for folder in folders:
        m = re.match(r"(\d+)_", os.path.basename(os.path.normpath(folder)))
        n = int(m.group(1)) if m else 0
        allowed = [t for t in targets if t.get("url") and t["num"] < n] if n >= 31 else published
        items, chars = check(folder, allowed)
        bad = sum(not i[1] for i in items)
        fails += bad
        print(f"{'✖' if bad else '✔'} {os.path.basename(os.path.normpath(folder))} · "
              f"{'?' if chars is None else f'{chars:,}자'} · 걸린 항목 {bad}개")
        for name, ok, msg in items:
            print(f"    {'✔' if ok else '✖'} {name}: {msg}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
