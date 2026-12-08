# 13. 구글 스프레드시트 범위 보호 — 주간 업무 보고 시트(입력 칸 + 수식 칸)
SLUG, TOOL, CATEGORY = "gsheet_protect_range", "gsheet", "구글 시트"
KEYWORD = "구글 스프레드시트 공유"
TITLE = "구글 스프레드시트 공유하면서 일부 칸만 못 고치게: 범위 보호 설정"
P = [("김가온", [8, 8, 7.5, 8, 6]), ("이나비", [8, 9, 8, 8, 7]), ("박다온", [7, 8, 8, 6, 8]),
     ("최하람", [9, 8, 8, 8, 8]), ("정서윤", [8, 7, 8, 8, 8])]
rows = [["이름", "월", "화", "수", "목", "금", "주간 합계", "목표 대비"]]
for i, (n, h) in enumerate(P):
    r = i + 2
    rows.append([n] + h + [f"=SUM(B{r}:F{r})", f"=G{r}/$B$10"])
rows.append(["일별 합계"] + [f"=SUM({c}2:{c}6)" for c in "BCDEF"] + ["=SUM(G2:G6)", ""])
rows.append(["일별 평균"] + [f"=AVERAGE({c}2:{c}6)" for c in "BCDEF"] + ["=AVERAGE(G2:G6)", ""])
rows.append([""] * 8)
rows.append(["주간 목표(시간)", 40, "", "", "", "", "", ""])
SHEETS = [{"name": "주간보고", "rows": rows, "widths": {"A": 16, "G": 11, "H": 11},
           "formats": {"B7:G8": "0.0", "H2:H6": "0%"}}]
sums = [sum(h) for _, h in P]
CHECKS = [("주간보고", f"G{i+2}", sums[i], f"{P[i][0]} 주간 합계") for i in range(5)]
CHECKS += [("주간보고", f"H{i+2}", sums[i] / 40, f"{P[i][0]} 목표 대비") for i in range(5)]
for j, c in enumerate("BCDEF"):
    CHECKS += [("주간보고", f"{c}7", sum(h[j] for _, h in P), f"{c}열 일별 합계"),
               ("주간보고", f"{c}8", sum(h[j] for _, h in P) / 5, f"{c}열 일별 평균")]
CHECKS += [("주간보고", "G7", sum(sums), "전체 합계"), ("주간보고", "G8", sum(sums) / 5, "합계 평균")]
SHOTS = [
    {"name": "01_sheet", "desc": "입력 칸(월~금 시간)과 수식 칸(주간 합계·목표 대비)이 있는 주간 보고 시트", "sheet": "주간보고", "range": "A1:H10"},
    {"name": "02_formula_cols", "desc": "보호할 수식 칸: 주간 합계와 목표 대비 열", "sheet": "주간보고", "range": "G1:H6"},
    {"name": "03_sum_rows", "desc": "보호할 수식 줄: 일별 합계와 평균", "sheet": "주간보고", "range": "A7:G8"},
    {"name": "04_input", "desc": "팀원이 고쳐도 되는 입력 칸 범위", "sheet": "주간보고", "range": "B2:F6"},
    {"name": "10_share", "desc": "공유 창(이메일은 가림)에서 권한 선택", "needs_ui": True,
     "steps": ["오른쪽 위 공유 버튼 클릭", "사용자 추가 칸과 '편집자' 권한 드롭다운이 보이는 창 캡처(이메일·계정 가리기)"]},
    {"name": "11_protect_menu", "desc": "데이터 > 시트 및 범위 보호 열기", "needs_ui": True,
     "steps": ["G2:H8 범위 선택", "데이터 메뉴 > '시트 및 범위 보호' 클릭", "오른쪽 패널이 열린 화면 캡처"]},
    {"name": "12_permission", "desc": "'경고 표시' 대 '이 범위를 수정할 수 있는 사용자 제한' 선택 창", "needs_ui": True,
     "steps": ["범위 보호 패널에서 '권한 설정' 클릭", "'이 범위를 수정할 때 경고 표시'와 '이 범위를 수정할 수 있는 사용자 제한' 두 선택지가 보이는 창 캡처"]},
    {"name": "13_protected", "desc": "보호된 범위가 패널 목록과 시트에 표시된 화면", "needs_ui": True,
     "steps": ["완료를 눌러 저장", "보호된 범위 목록이 보이는 패널 캡처"]},
]
