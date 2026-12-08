# 5번 (엑셀·단계형) 피벗테이블. 피벗은 캡처 때 웹에서 만들고, 여기서는 원본+SUMIFS 요약을 대조한다.
import datetime as dt, random
SLUG, TOOL, CATEGORY = "05_pivot", "excel", "엑셀"
KEYWORD = "엑셀 피벗테이블"
TITLE = "엑셀 피벗테이블 만들기: 담당자별·월별 매출 합계를 한 표로"
random.seed(5)
REPS = ["직원A", "직원B", "직원C", "직원D"]
ITEMS = {"사무용지": 24000, "볼펜 세트": 8500, "파일 보관함": 15000, "라벨 프린터": 89000, "토너": 54000}
MONTHS = [10, 11, 12]
DATA = []
for k in range(60):
    m = MONTHS[k // 20]
    day = random.randint(1, 28)
    item = random.choice(list(ITEMS))
    qty = random.randint(1, 12)
    DATA.append((dt.date(2026, m, day), random.choice(REPS), item, ITEMS[item] * qty))
DATA.sort(key=lambda x: x[0])
rows = [["날짜", "담당자", "품목", "금액", "월"]]
for i, (d, rep, item, amt) in enumerate(DATA):
    rows.append([d, rep, item, amt, f"=MONTH(A{i + 2})"])
summ = [["담당자", "10월", "11월", "12월", "합계"]]
# 머리글은 글자("10월")이므로 SUMIFS 조건은 숫자 월을 별도 줄(7행)에 둔다
for j, rep in enumerate(REPS):
    r = j + 2
    summ.append([rep] + [f"=SUMIFS(매출!$D$2:$D$61,매출!$B$2:$B$61,$A{r},매출!$E$2:$E$61,{c}$8)" for c in "BCD"] + [f"=SUM(B{r}:D{r})"])
summ.append(["합계"] + [f"=SUM({c}2:{c}5)" for c in "BCDE"])
summ.append([])
summ.append(["월 번호(조건용)", 10, 11, 12])
SHEETS = [{"name": "매출", "rows": rows, "widths": {"A": 12, "B": 10, "C": 14, "D": 12, "E": 6},
           "formats": {"A2:A61": "yyyy-mm-dd", "D2:D61": "#,##0"}},
          {"name": "요약", "rows": summ, "widths": {"A": 16, "B": 12, "C": 12, "D": 12, "E": 14},
           "formats": {"B2:E6": "#,##0"}}]
tot = {(rep, m): sum(a for d, r, _, a in DATA if r == rep and d.month == m) for rep in REPS for m in MONTHS}
CHECKS = []
for j, rep in enumerate(REPS):
    for c, m in zip("BCD", MONTHS):
        CHECKS.append(("요약", f"{c}{j + 2}", tot[(rep, m)], f"{rep} {m}월 합계"))
    CHECKS.append(("요약", f"E{j + 2}", sum(tot[(rep, m)] for m in MONTHS), f"{rep} 3개월 합계"))
for c, m in zip("BCD", MONTHS):
    CHECKS.append(("요약", f"{c}6", sum(tot[(r, m)] for r in REPS), f"{m}월 전체 합계"))
CHECKS.append(("요약", "E6", sum(a for *_, a in DATA), "전체 합계"))
CHECKS += [("매출", f"E{i + 2}", d.month, "월 열") for i, (d, *_ ) in enumerate(DATA[:5])]
SHOTS = [{"name": "01_source", "desc": "날짜·담당자·품목·금액이 한 줄씩 쌓인 매출 원본 표(60줄)", "sheet": "매출", "range": "A1:E20"},
         {"name": "02_sumifs", "desc": "SUMIFS 로 담당자별·월별 합계를 미리 계산해 둔 대조용 표", "sheet": "요약", "range": "A1:E6"},
         {"name": "03_check_cell", "desc": "직원A의 10월 합계를 SUMIFS 로 구한 칸", "sheet": "요약", "range": "B2"},
         {"name": "04_total", "desc": "전체 합계 칸(피벗 총합계와 비교할 값)", "sheet": "요약", "range": "E6"},
         {"name": "05_pivot_dialog", "desc": "피벗테이블 만들기 창에서 표 범위와 위치를 고르는 화면", "sheet": "매출", "range": "A1:E61", "needs_ui": True,
          "steps": ["매출 시트의 표 안쪽 셀 클릭", "삽입 탭 클릭", "피벗 테이블 클릭", "표/범위가 매출!A1:E61 인지 확인", "새 워크시트 선택 후 확인"]},
         {"name": "06_pivot_fields", "desc": "필드 목록에서 담당자는 행, 월은 열, 금액은 값에 놓은 화면", "sheet": "매출", "range": "A1:E61", "needs_ui": True,
          "steps": ["피벗 필드 목록에서 담당자를 행 영역으로 끌기", "월을 열 영역으로 끌기", "금액을 값 영역으로 끌기(합계)"]},
         {"name": "07_pivot_result", "desc": "담당자별·월별 합계가 나온 피벗 결과 표", "sheet": "매출", "range": "A1:E61", "needs_ui": True,
          "steps": ["피벗 결과 표 전체가 보이게 선택"]},
         {"name": "08_not_refreshed", "desc": "원본에 줄을 추가했는데 새로 고침 전이라 피벗 합계가 그대로인 화면", "sheet": "매출", "range": "A1:E61", "needs_ui": True,
          "steps": ["매출 시트 맨 아래에 2026-12-29 / 직원A / 토너 / 54000 줄 추가", "피벗 시트로 가서 합계가 안 바뀐 것 확인", "피벗 우클릭 > 새로 고침 후 바뀐 것 확인"]}]
