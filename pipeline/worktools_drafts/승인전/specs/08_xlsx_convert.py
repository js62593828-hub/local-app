# 8. 엑셀 → 구글 스프레드시트 변환 (xlsx 에 차이 후보 요소를 일부러 넣음). 부가 요소는 extras/08_post.py 가 추가.
import datetime as dt
SLUG, TOOL, CATEGORY = "xlsx_to_gsheet_convert", "gsheet", "구글 시트"
KEYWORD = "엑셀 구글시트 변환"
TITLE = "엑셀 파일 구글 스프레드시트 변환: 그대로 열기와 변환 저장"
D = dt.date
SALES = [  # 주문일, 지점, 품목, 수량, 단가, 담당
    (D(2026, 10, 5), "서울", "노트북", 3, 1200000, "김가온"),
    (D(2026, 10, 12), "부산", "모니터", 5, 280000, "이나비"),
    (D(2026, 10, 19), "서울", "키보드", 10, 45000, "김가온"),
    (D(2026, 11, 2), "대구", "노트북", 2, 1200000, "박다온"),
    (D(2026, 11, 9), "부산", "키보드", 8, 45000, "이나비"),
    (D(2026, 11, 16), "서울", "모니터", 4, 280000, "박다온"),
    (D(2026, 11, 23), "대구", "모니터", 6, 280000, "김가온"),
    (D(2026, 12, 1), "서울", "노트북", 1, 1200000, "이나비"),
]
rows = [["주문일", "지점", "품목", "수량", "단가", "금액", "담당", "등급", "", "요약", "값"]]
for i, s in enumerate(SALES):
    r = i + 2
    rows.append([s[0], s[1], s[2], s[3], s[4], f"=D{r}*E{r}", s[5], f'=IF(F{r}>=1000000,"A",IF(F{r}>=500000,"B","C"))', "", "", ""])
rows[1][9:11] = ["전체 금액 합계", "=SUM(F2:F9)"]
rows[2][9:11] = ["서울 금액 합계", '=SUMIFS(F2:F9,B2:B9,"서울")']
rows[3][9:11] = ["11월 금액 합계", '=SUMIFS(F2:F9,A2:A9,">="&DATE(2026,11,1),A2:A9,"<"&DATE(2026,12,1))']
rows[4][9:11] = ["키보드 단가(VLOOKUP)", '=VLOOKUP("키보드",C2:E9,3,FALSE)']
rows[5][9:11] = ["A등급 건수", '=COUNTIF(H2:H9,"A")']
rows[6][9:11] = ["없는 품목 조회", '=IFERROR(VLOOKUP("프린터",C2:E9,3,FALSE),"없음")']
SHEETS = [{"name": "판매", "rows": rows,
           "formats": {"A2:A9": "yyyy-mm-dd", "E2:F9": "#,##0", "K2:K5": "#,##0"},
           "widths": {"A": 13, "B": 8, "C": 10, "D": 7, "E": 12, "F": 14, "G": 10, "H": 7, "J": 22, "K": 14},
           # 조건부 서식 1: 금액 100만 원 이상 행 색칠(수식형). 2: 아래 post 에서 값 비교형을 추가
           "highlight": [("A2:H9", "$F2>=1000000")]},
          {"name": "메모", "rows": [["항목", "내용"], ["기준일", dt.date(2026, 12, 8)], ["확인 도구", "변환 전후 비교용 메모 칸"]],
           "formats": {"B2": "yyyy\"년\" m\"월\" d\"일\""}, "widths": {"A": 12, "B": 26}}]
tot = [s[3] * s[4] for s in SALES]
CHECKS = [("판매", f"F{i+2}", t, f"{s[2]} 금액") for i, (s, t) in enumerate(zip(SALES, tot))]
CHECKS += [("판매", f"H{i+2}", "A" if t >= 1000000 else "B" if t >= 500000 else "C", "등급") for i, t in enumerate(tot)]
CHECKS += [("판매", "K2", sum(tot), "전체 합계"),
           ("판매", "K3", sum(t for s, t in zip(SALES, tot) if s[1] == "서울"), "서울 합계"),
           ("판매", "K4", sum(t for s, t in zip(SALES, tot) if s[0].month == 11), "11월 합계"),
           ("판매", "K5", 45000, "키보드 단가"),
           ("판매", "K6", sum(1 for t in tot if t >= 1000000), "A등급 건수"),
           ("판매", "K7", "없음", "없는 품목")]
SHOTS = [
    {"name": "01_sheet", "desc": "변환 전 원본 xlsx 의 판매 시트(날짜·금액·등급)", "sheet": "판매", "range": "A1:H9"},
    {"name": "02_summary", "desc": "SUMIFS·VLOOKUP·IFERROR 요약 칸", "sheet": "판매", "range": "J1:K7"},
    {"name": "03_date", "desc": "yyyy-mm-dd 날짜 서식이 걸린 주문일 열", "sheet": "판매", "range": "A2:A9"},
    {"name": "04_merged", "desc": "병합된 제목 칸(M1:O1)과 아래 메모", "sheet": "판매", "range": "M1:O3"},
    {"name": "10_open_as_xlsx", "desc": "xlsx 를 구글 시트에서 그대로 연 화면(파일명 옆 .XLSX 표시)", "needs_ui": True,
     "steps": ["구글 드라이브에 xlsx_to_gsheet_convert.xlsx 업로드", "파일을 더블클릭해 구글 시트로 열기", "상단 파일명 옆의 .XLSX 표시가 보이게 캡처"]},
    {"name": "11_convert_menu", "desc": "파일 > Google 스프레드시트로 저장 메뉴", "needs_ui": True,
     "steps": ["파일 메뉴 클릭", "'Google 스프레드시트로 저장' 항목에 마우스를 올린 화면 캡처"]},
    {"name": "12_after_convert", "desc": "변환 후 시트(조건부 서식·드롭다운·병합·날짜가 어떻게 보이는지)", "needs_ui": True,
     "steps": ["변환 저장된 구글 시트가 열리면 판매 시트 전체 캡처", "조건부 서식 창(서식 > 조건부 서식)과 데이터 확인 창(데이터 > 데이터 확인)을 각각 열어 규칙이 남았는지 캡처"]},
    {"name": "13_changed_cells", "desc": "변환 전과 달라 보이는 칸(실측 후 해당 칸을 지정)", "needs_ui": True,
     "steps": ["요약 칸(K2:K7), 날짜 열(A), 병합 칸(M1)을 변환 전 대조표와 비교", "달라진 칸이 있으면 그 칸을 선택한 화면 캡처"]},
]
