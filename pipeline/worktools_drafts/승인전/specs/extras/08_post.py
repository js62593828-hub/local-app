import sys, openpyxl
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill, Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation
p = sys.argv[1]
wb = openpyxl.load_workbook(p); ws = wb["판매"]
ws.merge_cells("M1:O1"); ws["M1"] = "10~12월 지점별 판매 (병합 제목)"; ws["M1"].alignment = Alignment(horizontal="center"); ws["M1"].font = Font(bold=True)
ws.merge_cells("M2:O3"); ws["M2"] = "병합 칸 2줄짜리 메모"; ws["M2"].alignment = Alignment(wrap_text=True, vertical="top")
ws.conditional_formatting.add("D2:D9", CellIsRule(operator="greaterThanOrEqual", formula=["8"], fill=PatternFill("solid", bgColor="C6EFCE")))
dv = DataValidation(type="list", formula1='"서울,부산,대구"', allow_blank=False); ws.add_data_validation(dv); dv.add("B2:B9")
dv2 = DataValidation(type="whole", operator="between", formula1="1", formula2="100", showErrorMessage=True, errorTitle="수량", error="1~100 사이 정수"); ws.add_data_validation(dv2); dv2.add("D2:D9")
wb.save(p)
print("post ok")
