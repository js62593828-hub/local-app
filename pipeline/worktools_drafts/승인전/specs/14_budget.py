# 14. 엑셀 가계부 양식 — 내역 40줄 + 요약(SUMIFS 월×항목) + 오류예시(날짜를 글자로 입력)
import datetime as dt, random
SLUG, TOOL, CATEGORY = "budget_template", "excel", "엑셀"
KEYWORD = "엑셀 가계부 양식"
TITLE = "엑셀 가계부 양식: 월별·항목별 합계가 자동으로 나오는 표 만들기"
ITEMS = ["식비", "교통", "주거통신", "쇼핑", "문화", "의료", "기타"]
MONTHS = [dt.date(2026, 9, 1), dt.date(2026, 10, 1), dt.date(2026, 11, 1)]
random.seed(14)
MEMO = {"식비": ["마트 장보기", "점심 식사", "카페", "배달 주문"], "교통": ["지하철 충전", "택시", "주유"],
        "주거통신": ["관리비", "휴대폰 요금", "인터넷"], "쇼핑": ["생활용품", "의류", "온라인 주문"],
        "문화": ["영화", "도서 구입", "공연 예매"], "의료": ["약국", "병원 진료"], "기타": ["경조사", "기부", "문구류"]}
LOG = []
for i in range(40):
    m = MONTHS[i * 3 // 40] if False else MONTHS[min(i // 13, 2)]
    day = random.randint(1, 28)
    it = random.choices(ITEMS, weights=[5, 3, 2, 3, 2, 1, 1])[0]
    LOG.append((dt.date(m.year, m.month, day), it, random.choice(MEMO[it]), random.randrange(3, 150) * 1000))
LOG.sort(key=lambda x: x[0])
rows = [["날짜", "항목", "내용", "금액"]] + [list(x) for x in LOG]
# 요약: 행=항목, 열=월 (B1:D1 = 월 시작일)
srows = [["항목"] + MONTHS + ["합계"]]
for k, it in enumerate(ITEMS):
    r = k + 2
    srows.append([it] + [f'=SUMIFS(내역!$D$2:$D$41,내역!$B$2:$B$41,$A{r},내역!$A$2:$A$41,">="&{c}$1,내역!$A$2:$A$41,"<"&EDATE({c}$1,1))' for c in "BCD"] + [f"=SUM(B{r}:D{r})"])
srows.append(["월 합계"] + [f"=SUM({c}2:{c}8)" for c in "BCDE"])
srows.append([""] * 5)
srows.append(["내역 전체 합계", "=SUM(내역!D2:D41)", "", "", ""])
srows.append(["차이(누락 점검)", "=B11-E9", "", "", ""])
# 오류 예시: 날짜 하나를 글자로 입력
ERR = [(dt.date(2026, 10, 3), "식비", 12000), (dt.date(2026, 10, 9), "식비", 8000), ("2026-10-15", "식비", 30000),
       (dt.date(2026, 10, 21), "식비", 15000), (dt.date(2026, 10, 27), "교통", 20000)]
erows = [["날짜", "항목", "금액", "날짜로 인식?", "", "10월 식비 합계(SUMIFS)", "내가 계산한 합계"]]
for i, e in enumerate(ERR):
    r = i + 2
    erows.append(list(e) + [f'=IF(ISNUMBER(A{r}),"예","아니오(글자)")', "", "", ""])
erows[1][5:7] = ['=SUMIFS(C2:C6,B2:B6,"식비",A2:A6,">="&DATE(2026,10,1),A2:A6,"<"&DATE(2026,11,1))', "=SUMIFS(C2:C6,B2:B6,\"식비\")"]
SHEETS = [
    {"name": "내역", "rows": rows, "formats": {"A2:A41": "yyyy-mm-dd", "D2:D41": "#,##0"}, "widths": {"A": 12, "B": 10, "C": 16, "D": 11}},
    {"name": "요약", "rows": srows, "formats": {"B1:D1": "yyyy-mm", "B2:E9": "#,##0", "B11:B12": "#,##0"}, "widths": {"A": 16, "B": 12, "C": 12, "D": 12, "E": 12}},
    {"name": "오류예시", "rows": erows, "formats": {"A2:A3": "yyyy-mm-dd", "A5:A6": "yyyy-mm-dd", "A4": "@", "C2:C6": "#,##0", "F2:G2": "#,##0"},
     "widths": {"A": 12, "B": 8, "C": 10, "D": 16, "F": 24, "G": 18}},
]
def amt(it, m): return sum(x[3] for x in LOG if x[1] == it and x[0].month == m.month)
CHECKS = []
for k, it in enumerate(ITEMS):
    for c, m in zip("BCD", MONTHS):
        CHECKS.append(("요약", f"{c}{k+2}", amt(it, m), f"{it} {m.month}월"))
    CHECKS.append(("요약", f"E{k+2}", sum(amt(it, m) for m in MONTHS), f"{it} 합계"))
for c, m in zip("BCD", MONTHS):
    CHECKS.append(("요약", f"{c}9", sum(x[3] for x in LOG if x[0].month == m.month), f"{m.month}월 합계"))
tot = sum(x[3] for x in LOG)
CHECKS += [("요약", "E9", tot, "전체 합계"), ("요약", "B11", tot, "내역 전체 합계"), ("요약", "B12", 0, "누락 점검 차이(깨끗한 내역은 0)")]
CHECKS += [("오류예시", f"D{i+2}", "아니오(글자)" if isinstance(e[0], str) else "예", "날짜 인식 여부") for i, e in enumerate(ERR)]
CHECKS += [("오류예시", "F2", sum(e[2] for e in ERR if not isinstance(e[0], str) and e[1] == "식비"), "SUMIFS 가 센 10월 식비(글자 날짜 줄 빠짐)"),
           ("오류예시", "G2", sum(e[2] for e in ERR if e[1] == "식비"), "실제 식비 합계(글자 날짜 포함)")]
SHOTS = [
    {"name": "01_log", "desc": "날짜·항목·내용·금액을 적는 내역 시트(가상 40줄)", "sheet": "내역", "range": "A1:D20"},
    {"name": "02_summary", "desc": "월×항목 합계가 자동으로 채워진 요약 표", "sheet": "요약", "range": "A1:E9"},
    {"name": "03_sumifs", "desc": "SUMIFS 수식이 들어 있는 요약 칸", "sheet": "요약", "range": "B2"},
    {"name": "04_check", "desc": "내역 전체 합계와 요약 합계의 차이(0이면 누락 없음)", "sheet": "요약", "range": "A11:B12"},
    {"name": "05_text_date", "desc": "날짜를 글자로 넣은 줄이 합계에서 빠져 두 합계가 달라진 화면", "sheet": "오류예시", "range": "A1:G6"},
    {"name": "10_dropdown", "desc": "항목 칸을 눌렀을 때 나오는 드롭다운 목록", "needs_ui": True, "sheet": "내역",
     "steps": ["내역 시트에서 B2 칸 클릭", "칸 오른쪽의 화살표(드롭다운) 클릭", "7개 항목 목록이 펼쳐진 화면 캡처"]},
    {"name": "11_validation_dialog", "desc": "데이터 > 데이터 유효성 검사 설정 창(목록, 원본 =요약!$A$2:$A$8)", "needs_ui": True, "sheet": "내역",
     "steps": ["B2:B41 선택 후 데이터 > 데이터 유효성 검사 클릭", "허용: 목록, 원본 칸이 보이는 창 캡처"]},
    {"name": "12_text_date_cell", "desc": "글자로 입력된 날짜 칸(왼쪽 정렬, 녹색 삼각형 경고)", "needs_ui": True, "sheet": "오류예시",
     "steps": ["오류예시 시트 A4 칸 선택", "칸 옆 경고 표시(느낌표)가 보이는 화면 캡처"]},
]
