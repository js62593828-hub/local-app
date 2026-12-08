# 10. 구글 시트 체크박스 (TRUE/FALSE 값 → 이후 UI에서 체크박스로 변환)
SLUG, TOOL, CATEGORY = "gsheet_checkbox_todo", "gsheet", "구글 시트"
KEYWORD = "구글 시트 체크박스"
TITLE = "구글 시트 체크박스: 체크 개수 세기와 진행률, 체크하면 줄 긋기"
TASKS = [(True, "주간 회의 자료 만들기", "김가온", "12/09"), (True, "거래처 견적서 보내기", "이나비", "12/09"),
         (False, "신규 입고 재고 확인", "박다온", "12/10"), (True, "월말 정산표 검토", "김가온", "12/10"),
         (True, "사무용품 주문", "이나비", "12/11"), (False, "고객 문의 답변 정리", "박다온", "12/11"),
         (True, "교육 일정 공지", "김가온", "12/12"), (False, "계약서 서명본 보관", "이나비", "12/12"),
         (True, "회의실 예약 확인", "박다온", "12/13"), (False, "다음 달 일정표 작성", "김가온", "12/14"),
         (True, "출장 경비 정리", "이나비", "12/15"), (False, "분기 보고서 초안", "박다온", "12/16")]
rows = [["완료", "할 일", "담당", "마감", "", "요약", "값"]]
for t in TASKS:
    rows.append(list(t) + ["", "", ""])
rows[1][5:7] = ["전체 할 일", "=COUNTA(B2:B13)"]
rows[2][5:7] = ["완료 개수", "=COUNTIF(A2:A13,TRUE)"]
rows[3][5:7] = ["남은 개수", "=COUNTIF(A2:A13,FALSE)"]
rows[4][5:7] = ["진행률", "=G3/G2"]
rows[5][5:7] = ["김가온 완료", '=COUNTIFS(A2:A13,TRUE,C2:C13,"김가온")']
rows[6][5:7] = ["진행 막대", '=REPT("■",G3)&REPT("□",G2-G3)']
done = sum(1 for t in TASKS if t[0])
SHEETS = [{"name": "할일", "rows": rows, "formats": {"G5": "0%"}, "widths": {"A": 7, "B": 26, "C": 9, "D": 8, "F": 14, "G": 18}}]
CHECKS = [("할일", "G2", len(TASKS), "전체 할 일"), ("할일", "G3", done, "완료 개수"), ("할일", "G4", len(TASKS) - done, "남은 개수"),
          ("할일", "G5", done / len(TASKS), "진행률"),
          ("할일", "G6", sum(1 for t in TASKS if t[0] and t[2] == "김가온"), "김가온 완료"),
          ("할일", "G7", "■" * done + "□" * (len(TASKS) - done), "진행 막대"),
          ("할일", "A2", True, "체크 값은 TRUE"), ("할일", "A4", False, "미체크 값은 FALSE")]
SHOTS = [
    {"name": "01_list", "desc": "할 일 12개와 완료 열의 TRUE/FALSE 값", "sheet": "할일", "range": "A1:D13"},
    {"name": "02_count", "desc": "COUNTIF(범위,TRUE)로 센 완료 개수와 남은 개수", "sheet": "할일", "range": "F1:G4"},
    {"name": "03_progress", "desc": "완료 개수 ÷ 전체로 계산한 진행률(7/12)", "sheet": "할일", "range": "G5"},
    {"name": "04_bar", "desc": "REPT 로 만든 진행 막대", "sheet": "할일", "range": "G7"},
    {"name": "10_insert_checkbox", "desc": "삽입 > 체크박스 메뉴", "needs_ui": True,
     "steps": ["A2:A13 범위를 선택", "메뉴 삽입 > 체크박스 클릭", "TRUE 칸은 체크되고 FALSE 칸은 빈 상자가 된 화면 캡처"]},
    {"name": "11_cell_value", "desc": "체크된 칸을 선택했을 때 수식 입력줄에 보이는 TRUE", "needs_ui": True,
     "steps": ["A2 칸 클릭", "수식 입력줄에 TRUE 가 보이는 화면 캡처"]},
    {"name": "12_cf_strike", "desc": "조건부 서식에서 맞춤 수식 =$A2=TRUE 와 취소선 설정", "needs_ui": True,
     "steps": ["B2:B13 선택 후 서식 > 조건부 서식", "'맞춤 수식'에 =$A2=TRUE 입력, 서식 스타일에서 취소선 선택", "설정 창 캡처"]},
    {"name": "13_result", "desc": "체크하면 줄에 취소선이 그어진 결과", "needs_ui": True,
     "steps": ["A4 체크박스를 클릭해 체크", "B4 가 취소선으로 바뀌고 완료 개수가 8로 늘어난 화면 캡처(캡처 후 다시 해제)"]},
]
