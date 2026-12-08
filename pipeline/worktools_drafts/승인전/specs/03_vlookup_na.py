# 시험 2 (엑셀·문제 해결형)
SLUG, TOOL, CATEGORY = "03_vlookup_na", "excel", "엑셀"
KEYWORD = "VLOOKUP"
TITLE = "VLOOKUP #N/A, 값이 분명히 있는데 안 찾아질 때 공백부터 확인"
PRODUCTS = [("P-101", "A4 복사용지", 24000), ("P-102", "검정 볼펜", 8000), ("P-103", "스테이플러", 5500),
            ("P-104", "클리어 파일", 3200), ("P-105", "포스트잇", 4100)]
ORDERS = ["P-102", "P-104 ", "P-101", "P-105 ", "P-103"]
table = [["상품코드", "상품명", "단가"]] + [list(p) for p in PRODUCTS]
orders = [["주문 상품코드", "상품명(그대로 찾기)", "상품명(TRIM)", "글자 수"]]
for i, code in enumerate(ORDERS):
    r = i + 2
    orders.append([code, f"=VLOOKUP(A{r},상품표!$A$2:$C$6,2,FALSE)", f"=VLOOKUP(TRIM(A{r}),상품표!$A$2:$C$6,2,FALSE)", f"=LEN(A{r})"])
SHEETS = [{"name": "주문", "rows": orders, "widths": {"A": 16, "B": 22, "C": 18, "D": 10}},
          {"name": "상품표", "rows": table, "widths": {"A": 12, "B": 18, "C": 10}, "formats": {"C2:C6": "#,##0"}}]
names = {c: n for c, n, _ in PRODUCTS}
CHECKS = []
for i, code in enumerate(ORDERS):
    r = i + 2
    CHECKS += [("주문", f"B{r}", names.get(code, "#N/A"), "그대로 찾기"),
               ("주문", f"C{r}", names[code.strip()], "TRIM 후 찾기"),
               ("주문", f"D{r}", len(code), "글자 수(공백 포함)")]
SHOTS = [{"name": "01_na", "desc": "코드가 상품표에 있는데 #N/A 가 뜬 화면", "sheet": "주문", "range": "B3"},
         {"name": "02_table", "desc": "상품표에 같은 코드가 있는 것을 확인한 화면", "sheet": "상품표", "range": "A5"},
         {"name": "03_len", "desc": "LEN 으로 보면 문제 코드만 글자 수가 1 큰 화면", "sheet": "주문", "range": "D3"},
         {"name": "04_trim", "desc": "TRIM 을 넣어 상품명이 나온 화면", "sheet": "주문", "range": "C3"}]
