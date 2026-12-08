# 4번 (엑셀·비교형) 텍스트 합치기
import datetime as dt
SLUG, TOOL, CATEGORY = "04_text_join", "excel", "엑셀"
KEYWORD = "엑셀 텍스트 합치기"
TITLE = "엑셀 텍스트 합치기: &, CONCAT, TEXTJOIN 고르는 법과 날짜가 숫자로 바뀔 때"
PEOPLE = [("김가상", "영업팀", "대리", dt.date(2021, 3, 2)), ("이예시", "총무팀", "", dt.date(2019, 7, 15)),
          ("박샘플", "개발팀", "과장", dt.date(2018, 11, 1)), ("최가나", "영업팀", "사원", dt.date(2024, 1, 22)),
          ("정다라", "인사팀", "", dt.date(2022, 9, 5)), ("한마바", "개발팀", "대리", dt.date(2020, 5, 18)),
          ("오사아", "총무팀", "차장", dt.date(2016, 2, 29)), ("윤자차", "영업팀", "사원", dt.date(2025, 6, 9))]
hdr = ["이름", "부서", "직급", "입사일", "& 로 합침", "CONCAT 으로 합침", "TEXTJOIN(빈칸 무시)", "& + TEXT(날짜 고침)", "TEXTJOIN + TEXT(날짜 고침)"]
rows = [hdr]
for i, (n, d, g, h) in enumerate(PEOPLE):
    r = i + 2
    rows.append([n, d, g if g else None, h,
                 f'=A{r}&", "&B{r}&", "&C{r}&", "&D{r}',
                 f'=_xlfn.CONCAT(A{r},", ",B{r},", ",C{r},", ",D{r})',
                 f'=_xlfn.TEXTJOIN(", ",TRUE,A{r},B{r},C{r},D{r})',
                 f'=A{r}&", "&B{r}&", "&C{r}&", "&TEXT(D{r},"yyyy-mm-dd")',
                 f'=_xlfn.TEXTJOIN(", ",TRUE,A{r},B{r},C{r},TEXT(D{r},"yyyy-mm-dd"))'])
SHEETS = [{"name": "직원", "rows": rows,
           "widths": {"A": 10, "B": 10, "C": 8, "D": 12, "E": 36, "F": 36, "G": 36, "H": 36, "I": 36},
           "formats": {"D2:D9": "yyyy-mm-dd"}}]
def serial(d): return (d - dt.date(1899, 12, 30)).days
CHECKS = []
for i, (n, d, g, h) in enumerate(PEOPLE):
    r = i + 2
    CHECKS += [("직원", f"E{r}", f"{n}, {d}, {g}, {serial(h)}", "& 결과(날짜가 숫자로, 빈 직급은 빈 자리)"),
               ("직원", f"F{r}", f"{n}, {d}, {g}, {serial(h)}", "CONCAT 결과(& 와 같음)"),
               ("직원", f"G{r}", ", ".join(x for x in (n, d, g, str(serial(h))) if x), "TEXTJOIN 빈칸 무시(날짜는 숫자)"),
               ("직원", f"H{r}", f"{n}, {d}, {g}, {h.isoformat()}", "& + TEXT 로 날짜 고침"),
               ("직원", f"I{r}", ", ".join(x for x in (n, d, g, h.isoformat()) if x), "TEXTJOIN + TEXT 날짜 고침")]
SHOTS = [{"name": "01_source", "desc": "이름·부서·직급·입사일이 따로 들어 있는 원본 표", "sheet": "직원", "range": "A1:D9"},
         {"name": "02_amp", "desc": "& 로 합쳤더니 입사일이 45000대 숫자로 바뀌고 빈 직급 자리에 쉼표가 남은 화면", "sheet": "직원", "range": "D2:E4"},
         {"name": "03_concat", "desc": "CONCAT 도 & 와 같은 결과가 나오는 화면", "sheet": "직원", "range": "E3:F3"},
         {"name": "04_textjoin", "desc": "TEXTJOIN 은 빈 직급 칸을 건너뛰어 쉼표가 겹치지 않는 화면", "sheet": "직원", "range": "E3:G3"},
         {"name": "05_text_fix", "desc": "TEXT(날짜,\"yyyy-mm-dd\") 로 날짜가 제 모양으로 합쳐진 화면", "sheet": "직원", "range": "H2:I6"}]
