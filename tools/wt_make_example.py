# -*- coding: utf-8 -*-
"""예제 파일 만들기 + 수식 대조.

사용: python tools/wt_make_example.py --spec <설계.py> --out <폴더>

설계 파일(기획표의 '예제 파일 내용'을 옮긴 파이썬 파일)에 필요한 것:
  SLUG, TOOL("excel"|"gsheet"), TITLE, KEYWORD, CATEGORY
  SHEETS = [{"name", "rows": [[...]], "widths": {"A": 14}, "formats": {"B2:B6": "h:mm"}, "highlight": [("A2:A11", "수식")]}]
  CHECKS = [(시트, 칸, 파이썬으로 따로 계산한 값, 설명)]   # 수식 문자열을 베끼지 말고 원본 데이터로 계산한다
  SHOTS  = [{"name": "01_...", "desc": "무엇을 보여 주는지 한 줄", "sheet": 시트, "range": "B7"}]
결과: <폴더>/<SLUG>.xlsx · 대조.json · 대조.md · capture_job.json
PC 엑셀이 계산한 값과 CHECKS 값이 다르면 ✖ (종료 코드 1). 수식이 있는 칸은 하나 이상 대조해야 한다."""
import argparse
import importlib.util
import os
import subprocess
import sys
import tempfile

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill

import wt_common as C


def load_spec(path):
    sp = importlib.util.spec_from_file_location("wt_spec", path)
    mod = importlib.util.module_from_spec(sp)
    sys.dont_write_bytecode = True
    sp.loader.exec_module(mod)
    return mod


def build(spec, xlsx):
    wb = Workbook()
    wb.remove(wb.active)
    for s in spec.SHEETS:
        ws = wb.create_sheet(s["name"])
        for row in s["rows"]:
            ws.append(row)
        for cell in ws[1]:
            cell.font = Font(bold=True)
            if cell.value is not None:
                cell.fill = PatternFill("solid", fgColor="DDEBF7")
        for col, w in s.get("widths", {}).items():
            ws.column_dimensions[col].width = w
        for rng, fmt in s.get("formats", {}).items():
            cells = ws[rng]
            for row in (cells if isinstance(cells, tuple) else ((cells,),)):
                for c in row:
                    c.number_format = fmt
                    if fmt == "@":
                        c.alignment = Alignment(horizontal="left")
        for rng, formula in s.get("highlight", []):
            ws.conditional_formatting.add(rng, FormulaRule(formula=[formula], fill=PatternFill("solid", bgColor="FFF2CC")))
    wb.save(xlsx)


def formulas_of(spec):
    out = {}
    for s in spec.SHEETS:
        for r, row in enumerate(s["rows"], 1):
            for c, v in enumerate(row):
                if isinstance(v, str) and v.startswith("="):
                    out[(s["name"], f"{chr(65 + c)}{r}")] = v
    return out


def excel_values(xlsx, checks):
    ps1 = os.path.join(C.ROOT, "tools", "wt_excel_read.ps1")
    with tempfile.TemporaryDirectory() as td:
        cj, oj = os.path.join(td, "cells.json"), os.path.join(td, "out.json")
        C.write_json(cj, [{"sheet": c[0], "cell": c[1]} for c in checks])
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps1,
                            "-Xlsx", os.path.abspath(xlsx), "-CellsJson", cj, "-OutJson", oj],
                           capture_output=True, timeout=120)
        data = C.read_json(oj, None)
        if data is None:
            raise RuntimeError("PC 엑셀로 계산하지 못함: " + r.stderr.decode("cp949", "replace")[:300])
        return data


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) < 1e-7
    return ("" if a is None else a) == ("" if b is None else b)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    spec = load_spec(a.spec)
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    xlsx = os.path.join(out, f"{spec.SLUG}.xlsx")
    build(spec, xlsx)
    data = excel_values(xlsx, spec.CHECKS)
    formulas = formulas_of(spec)
    rows = []
    for (sheet, cell, expect, label), got in zip(spec.CHECKS, data["cells"]):
        rows.append({"sheet": sheet, "cell": cell, "label": label, "formula": formulas.get((sheet, cell), ""),
                     "python": expect, "excel": got["value"], "ok": same(expect, got["value"])})
    ok = bool(rows) and all(r["ok"] for r in rows) and any(r["formula"] for r in rows)
    C.write_json(os.path.join(out, "대조.json"), {"ok": ok, "excel_version": data["version"], "tool": spec.TOOL,
                                               "formulas": sorted(set(formulas.values())), "checks": rows})
    md = [f"# 수식 대조 — {spec.TITLE}", f"PC 엑셀 {data['version']} 계산값 ↔ 파이썬 계산값", "",
          "| 칸 | 설명 | 수식 | 파이썬 | 엑셀 | 결과 |", "|-|-|-|-|-|-|"]
    for r in rows:
        f = r["formula"].replace("|", "\\|")
        md.append(f"| {r['sheet']}!{r['cell']} | {r['label']} | `{f}` | {r['python']} | {r['excel']} | {'✔' if r['ok'] else '✖'} |")
    if spec.TOOL == "gsheet":
        md.append("\n※ 구글 시트 글이지만 계산 대조는 PC 엑셀로 했습니다. 캡처 때 구글 시트 화면 값을 한 번 더 봅니다.")
    with open(os.path.join(out, "대조.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    C.write_json(os.path.join(out, "capture_job.json"),
                 {"slug": spec.SLUG, "tool": spec.TOOL, "xlsx": os.path.basename(xlsx), "doc_url": "", "shots": spec.SHOTS})
    print(f"{'✔' if ok else '✖'} {spec.SLUG}: 대조 {sum(r['ok'] for r in rows)}/{len(rows)} · 캡처 목록 {len(spec.SHOTS)}장 · {xlsx}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
