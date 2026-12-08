# -*- coding: utf-8 -*-
"""W카앤홈(wp_garage) 받은편지함 → research/<상품id>.md · links.json. 후기 세기는 하지 않는다.

사용: python -X utf8 tools/garage_inbox_build.py --week 2026-12-21
      python -X utf8 tools/garage_inbox_build.py --week 2026-12-21 --template   (빈 양식 _양식.txt 만들기)
입력: pipeline/garage_inbox/<주>/ 의
  - *.txt  : 파일 하나 = 상품 하나. '## 상품' / '## 파트너스 링크' / '## 파트너스 HTML' / '## 상품 정보'
  - *.tsv  : 탭 구분, 첫 줄은 머리글(상품명, 일반 링크, 링크카드 HTML, 브랜드, 모델명, 가격, 별점, 리뷰 수, 수집일, 상품 정보)
  '_' 로 시작하는 파일은 읽지 않는다. 직접 찍은 사진은 photos/ 에 둔다(이 도구는 건드리지 않음).
쿠팡에 접속하지 않는다. 붙여 넣은 글을 옮겨 적기만 한다."""
import argparse
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["상품명", "브랜드", "모델명", "가격", "별점", "리뷰 수", "수집일"]
TEMPLATE = """## 상품
상품명:
브랜드:
모델명:
가격:
별점:
리뷰 수:
수집일:

## 파트너스 링크

## 파트너스 HTML

## 상품 정보
(상품 상세의 적용 차종 표·규격을 그대로 붙여 넣기)
"""


def parse_txt(path):
    secs, cur = {}, None
    for ln in open(path, encoding="utf-8-sig").read().splitlines():
        m = re.match(r"^##\s+(상품|파트너스 링크|파트너스 HTML|상품 정보)\s*$", ln)
        if m:
            cur = m.group(1)
            secs[cur] = []
        elif cur:
            secs[cur].append(ln)
    body = {k: "\n".join(v).strip() for k, v in secs.items()}
    d = {}
    for k in FIELDS:
        m = re.search(r"^[ \t]*" + k + r"[ \t]*[:：][ \t]*(.*)$", body.get("상품", ""), re.M)
        d[k] = m.group(1).strip() if m else ""
    d.update({"link": body.get("파트너스 링크", "").strip(), "html": " ".join(body.get("파트너스 HTML", "").split()),
              "info": body.get("상품 정보", "").strip()})
    return d


def parse_tsv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            r = {(k or "").strip(): (v or "").strip() for k, v in row.items()}
            if not any(r.values()):
                continue
            d = {k: r.get(k, "") for k in FIELDS}
            d.update({"link": r.get("일반 링크", ""), "html": " ".join(r.get("링크카드 HTML", "").split()), "info": r.get("상품 정보", "")})
            yield d


def product_id(link):
    m = re.search(r"products/(\d+)", link) or re.search(r"^https://(?:link\.coupang\.com/a|coupa\.ng)/([A-Za-z0-9]+)", link)
    return m.group(1) if m else ""


def problems(d):
    out = []
    if not d["상품명"]:
        out.append("상품명 없음")
    if not re.match(r"^https://(?:link\.coupang\.com|coupa\.ng)/\S+$", d["link"]):
        out.append("일반 파트너스 링크가 link.coupang.com / coupa.ng 주소가 아님")
    if not re.match(r"(?is)^<(?:iframe|a)\b.*</(?:iframe|a)>$", d["html"]) or re.search(r"(?i)<script|javascript:|\son\w+\s*=", d["html"]):
        out.append("파트너스 HTML 이 iframe·a 한 덩어리가 아니거나 허용 안 되는 코드가 있음")
    if not d["info"] or d["info"].startswith("("):
        out.append("상품 정보(적용 차종 표) 없음")
    return out


def render(d, source, collected):
    price = d["가격"]
    if re.search(r"와우|쿠폰|카드|할인가|적립", price):
        price = ""
    elif price and "원" not in price:
        price += "원"
    out = [f"# {d['상품명']}", "", f"- 상품명: {d['상품명']}", f"- 브랜드: {d['브랜드']}", f"- 모델명: {d['모델명']}",
           f"- 일반 판매가: {price}", f"- 별점: {d['별점']}", f"- 리뷰 수: {d['리뷰 수']}", f"- 수집일: {collected}",
           f"- 원본 파일: {source}", "", "## 상품 정보 (사용자가 붙인 그대로)", "", d["info"], ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="W카앤홈 받은편지함 변환")
    ap.add_argument("--week", required=True)
    ap.add_argument("--dir", default="", help="받은편지함 폴더 직접 지정(시험용)")
    ap.add_argument("--template", action="store_true")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    folder = a.dir or os.path.join(ROOT, "pipeline", "garage_inbox", a.week)
    if a.template:
        os.makedirs(os.path.join(folder, "photos"), exist_ok=True)
        path = os.path.join(folder, "_양식.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEMPLATE)
        print("저장:", path)
        return
    if not os.path.isdir(folder):
        sys.exit(f"받은편지함 폴더가 없어요: {folder}")
    items = []
    for p in sorted(glob.glob(os.path.join(glob.escape(folder), "*.*"))):
        fn = os.path.basename(p)
        if fn.startswith("_"):
            continue
        if fn.lower().endswith(".txt"):
            items.append((fn, p, parse_txt(p)))
        elif fn.lower().endswith(".tsv"):
            items += [(fn, p, d) for d in parse_tsv(p)]
    if not items:
        sys.exit("읽을 상품 파일이 없어요(*.txt, *.tsv)")
    rdir = os.path.join(folder, "research")
    os.makedirs(rdir, exist_ok=True)
    links, bad = {}, []
    for fn, path, d in items:
        pid, errs = product_id(d["link"]), problems(d)
        if pid in links:
            errs.append("같은 상품id 가 두 번 들어옴")
        if not pid or errs:
            bad.append(f"- {fn} · {d['상품명'] or '(이름 없음)'}: " + ", ".join(errs or ["상품id 를 못 읽음"]))
            continue
        collected = d["수집일"] or datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")
        with open(os.path.join(rdir, pid + ".md"), "w", encoding="utf-8") as f:
            f.write(render(d, fn, collected))
        links[pid] = {"link": d["link"], "html": d["html"]}
        print(f"만듦: research/{pid}.md · {d['상품명'][:40]}")
    with open(os.path.join(folder, "links.json"), "w", encoding="utf-8") as f:
        json.dump(links, f, ensure_ascii=False, indent=2)
    print(f"\n상품 {len(links)}개 · links.json 저장" + ("\n빠진 것:\n" + "\n".join(bad) if bad else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
