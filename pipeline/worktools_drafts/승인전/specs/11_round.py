# 11번 (엑셀·비교형) 반올림·올림·내림
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_UP, ROUND_DOWN
SLUG, TOOL, CATEGORY = "11_round", "excel", "엑셀"
KEYWORD = "엑셀 반올림"
TITLE = "엑셀 반올림·올림·내림: ROUND 계열과 셀 서식 반올림이 다른 이유"
ITEMS = [("A4 용지(낱권)", "1234.55", 7), ("볼펜(낱개)", "387.65", 23), ("스테이플러 심", "512.75", 14), ("라벨 스티커", "96.45", 127),
         ("클리어 파일", "275.5", 41), ("포스트잇", "1480.75", 9), ("USB 케이블", "4350.95", 3), ("마스킹 테이프", "699.65", 17),
         ("탁상 달력", "2210.5", 7), ("건전지(낱개)", "845.35", 11)]
hdr = ["품목", "단가", "수량", "금액(소수 그대로)", "ROUND(,0)", "ROUNDUP(,0)", "ROUNDDOWN(,0)", "ROUND(,-1)", "ROUNDDOWN(,-1)", "ROUND(,-2)", "셀 서식만 정수로 보이게"]
rows = [hdr]
for i, (n, p, q) in enumerate(ITEMS):
    r = i + 2
    rows.append([n, float(p), q, f"=B{r}*C{r}", f"=ROUND(D{r},0)", f"=ROUNDUP(D{r},0)", f"=ROUNDDOWN(D{r},0)",
                 f"=ROUND(D{r},-1)", f"=ROUNDDOWN(D{r},-1)", f"=ROUND(D{r},-2)", f"=D{r}"])
rows.append(["합계", "", "", "=SUM(D2:D11)"] + [f"=SUM({c}2:{c}11)" for c in "EFGHIJK"])
rows.append(["보이는 값끼리 더한 합계", "", "", "", "", "", "", "", "", "", "=SUMPRODUCT(ROUND(K2:K11,0))"])
rows.append(["차이(표시 합계 - 실제 합계)", "", "", "", "", "", "", "", "", "", "=K13-K12"])
SHEETS = [{"name": "금액", "rows": rows,
           "widths": {"A": 26, "B": 10, "C": 6, "D": 16, "E": 11, "F": 12, "G": 14, "H": 12, "I": 15, "J": 12, "K": 22},
           "formats": {"B2:B11": "#,##0.00", "D2:D12": "#,##0.00", "E2:J12": "#,##0", "K2:K12": "#,##0", "K13:K14": "#,##0"}}]
def rd(x, mode, nd):
    q = D(1).scaleb(-nd)
    return float(x.quantize(q, rounding=mode)) if nd >= 0 else float((x / D(10) ** -nd).quantize(D(1), rounding=mode) * D(10) ** -nd)
CHECKS = []
cols = {"E": (ROUND_HALF_UP, 0), "F": (ROUND_UP, 0), "G": (ROUND_DOWN, 0), "H": (ROUND_HALF_UP, -1), "I": (ROUND_DOWN, -1), "J": (ROUND_HALF_UP, -2)}
amts = [D(p) * q for _, p, q in ITEMS]
for i, a in enumerate(amts):
    r = i + 2
    CHECKS.append(("금액", f"D{r}", float(a), "단가x수량"))
    for c, (m, nd) in cols.items():
        CHECKS.append(("금액", f"{c}{r}", rd(a, m, nd), f"{c}열 계산"))
tot = sum(amts)
shown = sum(rd(a, ROUND_HALF_UP, 0) for a in amts)
assert abs(shown - float(tot)) >= 0.5, (shown, tot)
CHECKS += [("금액", "D12", float(tot), "실제 합계"), ("금액", "K12", float(tot), "셀 서식만 바꾼 열의 합계(실제 값 그대로)"),
           ("금액", "E12", shown, "ROUND 한 값의 합계"), ("금액", "K13", shown, "표시된 정수끼리 더한 합계"),
           ("금액", "K14", shown - float(tot), "표시 합계와 실제 합계 차이")]
for c, (m, nd) in cols.items():
    CHECKS.append(("금액", f"{c}12", sum(rd(a, m, nd) for a in amts), f"{c}열 합계"))
SHOTS = [{"name": "01_compare", "desc": "금액 하나를 ROUND·ROUNDUP·ROUNDDOWN 으로 처리한 값 비교표", "sheet": "금액", "range": "A1:J6"},
         {"name": "02_format_only", "desc": "셀 서식만 정수로 바꾼 열(화면은 정수, 실제 값은 소수)", "sheet": "금액", "range": "K2:K6"},
         {"name": "03_total_gap", "desc": "셀 서식만 바꾼 열의 합계와 표시 값끼리 더한 합계가 다른 화면", "sheet": "금액", "range": "J12:K14"},
         {"name": "04_negative", "desc": "자릿수를 -1, -2 로 주면 십·백 원 단위로 처리되는 결과", "sheet": "금액", "range": "H1:J6"},
         {"name": "05_format_dialog", "desc": "셀 서식 창에서 소수 자릿수만 0으로 줄이는 화면", "sheet": "금액", "range": "K2:K11", "needs_ui": True,
          "steps": ["K2:K11 선택", "홈 탭에서 소수 자릿수 줄임 클릭(또는 셀 서식 > 숫자 > 소수 자릿수 0)"]}]
