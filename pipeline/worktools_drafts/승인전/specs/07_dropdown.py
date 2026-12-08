# 7번 (엑셀·단계형) 드롭다운. 데이터 유효성(목록/표)은 캡처 때 웹에서 설정한다.
SLUG, TOOL, CATEGORY = "07_dropdown", "excel", "엑셀"
KEYWORD = "엑셀 드롭다운"
TITLE = "엑셀 드롭다운 목록 만들기: 항목을 추가해도 목록이 따라오게"
TASKS = [("월간 보고서 작성", "직원A", "진행", "12월 10일"), ("거래처 견적 발송", "직원B", "완료", "12월 3일"),
         ("재고 실사 일정 조율", "직원C", "보류", "12월 20일"), ("신규 양식 배포", "직원A", "완료", "12월 5일"),
         ("회의실 예약 정리", "직원D", "진행", "12월 12일"), ("교육 자료 검토", "직원B", "진행중", "12월 15일"),
         ("비품 발주", "직원C", "완료", "12월 2일"), ("고객 문의 회신", "직원D", "진행", "12월 8일"),
         ("연말 정산 안내문", "직원A", "보류", "12월 18일"), ("서버 계정 점검", "직원B", "완료", "12월 6일")]
OK = ["진행", "완료", "보류"]
rows = [["업무", "담당", "상태", "마감", "목록에 있는 값인가"]]
for i, (t, who, st, due) in enumerate(TASKS):
    r = i + 2
    rows.append([t, who, st, due, f'=IF(COUNTIF(목록!$A$2:$A$4,C{r})>0,"허용","목록에 없음")'])
rows.append([])
rows.append(["진행 건수", "", '=COUNTIF(C2:C11,"진행")'])
rows.append(["완료 건수", "", '=COUNTIF(C2:C11,"완료")'])
rows.append(["보류 건수", "", '=COUNTIF(C2:C11,"보류")'])
lst = [["상태 목록(범위 방식)", "", "상태 목록(표 방식)"]] + [[s, "", s] for s in OK]
SHEETS = [{"name": "업무표", "rows": rows, "widths": {"A": 24, "B": 8, "C": 10, "D": 12, "E": 20},
           "highlight": [("E2:E11", 'E2="목록에 없음"')]},
          {"name": "목록", "rows": lst, "widths": {"A": 22, "B": 4, "C": 22}}]
CHECKS = []
for i, (_, _, st, _) in enumerate(TASKS):
    CHECKS.append(("업무표", f"E{i + 2}", "허용" if st in OK else "목록에 없음", f"'{st}' 가 목록에 있는지"))
for k, s in enumerate(OK):
    CHECKS.append(("업무표", f"C{13 + k}", sum(1 for t in TASKS if t[2] == s), f"{s} 건수"))
SHOTS = [{"name": "01_tasks", "desc": "상태 칸이 글자로 들어 있는 업무표 10줄", "sheet": "업무표", "range": "A1:E11"},
         {"name": "02_list_sheet", "desc": "드롭다운에 쓸 상태 목록 시트(범위 방식과 표 방식)", "sheet": "목록", "range": "A1:C4"},
         {"name": "03_not_in_list", "desc": "'진행중' 처럼 목록에 없는 값이 섞인 줄을 COUNTIF 로 찾아낸 화면", "sheet": "업무표", "range": "C6:E6"},
         {"name": "04_counts", "desc": "상태별 건수를 COUNTIF 로 센 화면", "sheet": "업무표", "range": "A13:C15"},
         {"name": "05_validation_dialog", "desc": "데이터 유효성 검사 창에서 허용 '목록', 원본을 고른 화면", "sheet": "업무표", "range": "C2:C11", "needs_ui": True,
          "steps": ["C2:C11 선택", "데이터 탭 클릭", "데이터 유효성 검사 클릭", "허용에서 '목록' 선택", "원본 칸에 =목록!$A$2:$A$4 입력"]},
         {"name": "06_dropdown_open", "desc": "상태 칸을 눌러 드롭다운이 펼쳐진 화면", "sheet": "업무표", "range": "C2", "needs_ui": True,
          "steps": ["C2 클릭", "오른쪽 화살표 클릭해 목록 펼치기"]},
         {"name": "07_error_alert", "desc": "목록에 없는 값을 넣었을 때 경고창이 뜬 화면", "sheet": "업무표", "range": "C2", "needs_ui": True,
          "steps": ["C2에 '검토중' 직접 입력 후 Enter", "경고 창 확인"]},
         {"name": "08_range_not_follow", "desc": "목록 시트 A5에 '검토'를 추가했는데 범위 방식 드롭다운에는 안 나오는 화면", "sheet": "업무표", "range": "C2", "needs_ui": True,
          "steps": ["목록 시트 A5에 '검토' 입력", "업무표 C2 드롭다운 펼쳐 '검토'가 없는 것 확인", "표 방식(C열 표)은 새 항목이 따라오는 것 확인"]}]
