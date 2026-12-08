import sys, openpyxl
from openpyxl.styles import PatternFill
p = sys.argv[1]
wb = openpyxl.load_workbook(p); ws = wb["주간보고"]
inp = PatternFill("solid", fgColor="FFF9C4"); fx = PatternFill("solid", fgColor="E0E0E0")
for row in ws["B2:F6"]:
    for c in row: c.fill = inp
for rng in ("G2:H6", "B7:G8"):
    for row in ws[rng]:
        for c in row: c.fill = fx
ws["B10"].fill = inp
ws["J1"] = "노란 칸 = 입력, 회색 칸 = 수식(보호 대상)"
wb.save(p); print("post ok")
