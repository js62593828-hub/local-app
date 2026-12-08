# 시험 3 (구글 시트·단계형)
from collections import Counter
SLUG, TOOL, CATEGORY = "02_gsheet_duplicate", "gsheet", "구글 시트"
KEYWORD = "구글 스프레드시트 중복값 표시"
TITLE = "구글 스프레드시트 중복값 표시: COUNTIF 하나로 중복 행 색칠하기"
IDS = ["M-001", "M-002", "M-003", "M-002", "M-004", "M-005", "M-001", "M-006", "M-007", "M-002"]
rows = [["신청 회원번호", "나온 횟수", "표시", "", "중복에 해당하는 줄 수"]]
for i, v in enumerate(IDS):
    r = i + 2
    rows.append([v, f"=COUNTIF($A$2:$A$11,A{r})", f'=IF(B{r}>1,"중복","")', "",
                 "=COUNTIF($B$2:$B$11,\">1\")" if r == 2 else ""])
SHEETS = [{"name": "신청명단", "rows": rows, "widths": {"A": 16, "B": 12, "C": 8, "E": 22},
           "highlight": [("A2:A11", "COUNTIF($A$2:$A$11,$A2)>1")]}]
count = Counter(IDS)
CHECKS = []
for i, v in enumerate(IDS):
    CHECKS += [("신청명단", f"B{i + 2}", count[v], f"{v} 횟수"),
               ("신청명단", f"C{i + 2}", "중복" if count[v] > 1 else "", "표시")]
CHECKS.append(("신청명단", "E2", sum(1 for v in IDS if count[v] > 1), "중복 줄 수"))
SHOTS = [{"name": "01_list", "desc": "같은 회원번호가 섞여 있는 신청 명단", "sheet": "신청명단", "range": "A2"},
         {"name": "02_countif", "desc": "COUNTIF 로 번호마다 몇 번 나왔는지 센 화면", "sheet": "신청명단", "range": "B3"},
         {"name": "03_label", "desc": "두 번 이상이면 '중복' 글자가 붙은 화면", "sheet": "신청명단", "range": "C3"},
         {"name": "04_total", "desc": "중복에 해당하는 줄 수를 센 화면", "sheet": "신청명단", "range": "E2"}]
SHOTS += [{"name": "05_cf_dialog", "desc": "조건부 서식 창에서 맞춤 수식에 COUNTIF 를 입력한 화면", "sheet": "신청명단", "range": "A2:A11", "needs_ui": True,
           "steps": ["A2:A11 범위 선택", "서식 메뉴 > 조건부 서식 클릭", "서식 규칙에서 '맞춤 수식' 선택", "=COUNTIF($A$2:$A$11,$A2)>1 입력"]},
          {"name": "06_no_dollar", "desc": "수식에서 $ 를 빼서 엉뚱한 칸이 칠해진 화면", "sheet": "신청명단", "range": "A2:A11", "needs_ui": True,
           "steps": ["조건부 서식 규칙의 수식을 =COUNTIF(A2:A11,A2)>1 로 바꿈", "완료 클릭 후 색칠 결과 확인"]}]
