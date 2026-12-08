import sys, openpyxl
from openpyxl.worksheet.datavalidation import DataValidation
p = sys.argv[1]
wb = openpyxl.load_workbook(p); ws = wb["내역"]
dv = DataValidation(type="list", formula1="=요약!$A$2:$A$8", allow_blank=True, showErrorMessage=True, errorTitle="항목", error="목록에서 고르세요")
ws.add_data_validation(dv); dv.add("B2:B41")
wb.save(p); print("post ok")
