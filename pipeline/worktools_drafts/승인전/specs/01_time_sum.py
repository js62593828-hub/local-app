# 시험 1 (엑셀·문제 해결형)
SLUG, TOOL, CATEGORY = "01_time_sum", "excel", "엑셀"
KEYWORD = "엑셀 시간 더하기"
TITLE = "엑셀 시간 더하기 합계가 0으로 나올 때: 문자 시간 바꾸고 24시간 넘게 표시하기"
TIMES = ["8:30", "9:00", "8:00", "7:45", "9:15"]
rows = [["직원", "날짜", "근무시간(문자)", "근무시간(숫자)"]]
for i, t in enumerate(TIMES):
    rows.append([f"직원{'ABCDE'[i]}", f"12월 {7 + i}일", t, f"=TIMEVALUE(C{i + 2})"])
rows.append(["합계", "", "=SUM(C2:C6)", "=SUM(D2:D6)"])
rows.append(["합계(h:mm 서식)", "", "", "=SUM(D2:D6)"])
SHEETS = [{"name": "근무표", "rows": rows, "widths": {"A": 18, "B": 12, "C": 18, "D": 18},
           "formats": {"C2:C6": "@", "D2:D6": "h:mm", "D7": "[h]:mm", "D8": "h:mm"}}]
minutes = [int(h) * 60 + int(m) for h, m in (t.split(":") for t in TIMES)]
CHECKS = [("근무표", f"D{i + 2}", m / 1440, f"{TIMES[i]} 를 숫자 시간으로") for i, m in enumerate(minutes)]
CHECKS += [("근무표", "C7", 0, "문자 시간을 SUM 하면 0"),
           ("근무표", "D7", sum(minutes) / 1440, "숫자 시간 합계(42:30)"),
           ("근무표", "D8", sum(minutes) / 1440, "값은 같고 h:mm 서식이라 18:30 으로 보임")]
SHOTS = [{"name": "01_sum_zero", "desc": "문자로 입력된 시간을 SUM 해서 합계가 0으로 나온 화면", "sheet": "근무표", "range": "C7"},
         {"name": "02_timevalue", "desc": "TIMEVALUE 로 문자 시간을 숫자 시간으로 바꾼 화면", "sheet": "근무표", "range": "D2"},
         {"name": "03_total", "desc": "[h]:mm 서식으로 24시간 넘는 합계가 제대로 나온 화면", "sheet": "근무표", "range": "D7"},
         {"name": "04_wrap", "desc": "h:mm 서식이면 24시간을 넘긴 몫이 사라져 보이는 화면", "sheet": "근무표", "range": "D8"}]
