import sys, openpyxl
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Font
p = sys.argv[1]
wb = openpyxl.load_workbook(p); ws = wb["할일"]
ws.conditional_formatting.add("B2:B13", FormulaRule(formula=["$A2=TRUE"], font=Font(strike=True, color="808080")))
wb.save(p); print("post ok")
