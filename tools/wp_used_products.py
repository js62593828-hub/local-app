"""W싼세계 '이미 쓴 상품' 목록 만들기 (원고지침 v1.8: 상품 하나 = 글 하나).

python tools/wp_used_products.py --before 2026-11-30
  → pipeline/wp_inbox/_쓴상품.json (--before 주보다 앞선 주에 쓴 상품만)

읽는 곳(모두 읽기만):
- pipeline/wp_inbox/<주>/links.json · research/*.md (상품id·상품명·링크·쓴 글)
- pipeline/wp_drafts/<주>/*.md 의 '링크:' 줄
- 앱 데이터 articles_wp_tips.json 의 [쿠팡링크:…]·쿠팡 링크
wp_inbox_build.py 와 wp_check.py 가 같은 목록과 같은 이름 비교 방법을 쓴다.
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USED_PATH = os.path.join(ROOT, "pipeline", "wp_inbox", "_쓴상품.json")
WEEK_RX = re.compile(r"^(20\d{2}-\d{2}-\d{2})")
ID_RX = re.compile(r"\[쿠팡링크:([A-Za-z0-9]+)\]|link\.coupang\.com/a/([A-Za-z0-9]+)")
IFRAME_RX = re.compile(r"coupa\.ng/([A-Za-z0-9]+)")
LINK_LINE_RX = re.compile(r"^[ \t]*링크[ \t]*[:：]")


def norm_name(s):
    """상품명 비교용: 글자·숫자만 남기고 소문자로."""
    return re.sub(r"[^0-9a-z가-힣]", "", (s or "").lower())


def ids_in(text):
    return [a or b for a, b in ID_RX.findall(text or "")]


def draft_link_ids(text):
    """원고의 '링크:' 줄에 있는 상품id(넣기 전 [쿠팡링크:id] 형식, 바꾼 뒤 일반 링크 형식 둘 다)."""
    out = []
    for ln in (text or "").splitlines():
        if LINK_LINE_RX.match(ln):
            out += [x for x in ids_in(ln) if x not in out]
    return out


def load_used(path=USED_PATH):
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f).get("상품", [])


def used_before(entry, week):
    """week 보다 앞선 주에 쓴 기록(week 가 비면 모든 기록)."""
    return [u for u in entry.get("사용", []) if not week or (u.get("주") or "") < week]


def _research_info(path):
    d = {}
    with open(path, encoding="utf-8") as f:
        for ln in f.read().splitlines():
            if ln.startswith(("## 모은 후기", "## 최신순", "## 낮은 별점")):
                break
            m = re.match(r"^-\s*(상품명|브랜드|모델명|쿠팡 주소|쓸 글)\s*[:：]\s*(.*)$", ln)
            if m:
                d.setdefault(m.group(1), m.group(2).strip())
    return d


def collect(before, root=ROOT, app_file=None):
    items = {}

    def item(pid):
        return items.setdefault(pid, {"id": pid, "상품명": "", "브랜드": "", "모델명": "", "링크": "", "사용": []})

    def use(pid, week, post, where):
        u = {"주": week, "글": post, "근거": where}
        if u not in item(pid)["사용"]:
            item(pid)["사용"].append(u)

    iframe_to_pid = {}
    inbox = os.path.join(root, "pipeline", "wp_inbox")
    for week in sorted(os.listdir(inbox)) if os.path.isdir(inbox) else []:
        wdir = os.path.join(inbox, week)
        if not os.path.isdir(wdir) or not WEEK_RX.fullmatch(week) or week >= before:
            continue
        lp = os.path.join(wdir, "links.json")
        if os.path.isfile(lp):
            with open(lp, encoding="utf-8") as f:
                for pid, v in json.load(f).items():
                    link = v.get("link", "") if isinstance(v, dict) else ""
                    item(pid)["링크"] = item(pid)["링크"] or link
                    use(pid, week, "", "받은편지함 links.json")
                    for code in IFRAME_RX.findall(v.get("html", "") if isinstance(v, dict) else str(v)):
                        iframe_to_pid[code] = pid
        rdir = os.path.join(wdir, "research")
        for fn in sorted(os.listdir(rdir)) if os.path.isdir(rdir) else []:
            if not re.fullmatch(r"[A-Za-z0-9]+\.md", fn):
                continue
            d = _research_info(os.path.join(rdir, fn))
            it = item(fn[:-3])
            for k in ("상품명", "브랜드", "모델명"):
                it[k] = it[k] or d.get(k, "")
            it["링크"] = it["링크"] or d.get("쿠팡 주소", "")
            use(fn[:-3], week, d.get("쓸 글", ""), "research")
    drafts = os.path.join(root, "pipeline", "wp_drafts")
    for week in sorted(os.listdir(drafts)) if os.path.isdir(drafts) else []:
        wdir = os.path.join(drafts, week)
        if not os.path.isdir(wdir) or not WEEK_RX.fullmatch(week) or week >= before:
            continue
        for fn in sorted(os.listdir(wdir)):
            if not fn.endswith(".md") or fn.endswith(".facts.md") or fn.startswith("_"):
                continue
            with open(os.path.join(wdir, fn), encoding="utf-8") as f:
                for pid in draft_link_ids(f.read()):
                    use(pid, week, fn, "원고 링크 줄")
    app_file = app_file or os.path.join(root, "articles_wp_tips.json")
    unmapped = {}
    if os.path.isfile(app_file):
        with open(app_file, encoding="utf-8") as f:  # 읽기만
            arts = json.load(f)
        for aid, art in arts.items():
            m = WEEK_RX.match(aid)
            week = m.group(1) if m else ""
            if week and week >= before:
                continue
            blob = json.dumps(art, ensure_ascii=False)
            found = set(ids_in(blob))
            for code in set(IFRAME_RX.findall(blob)):
                if code in iframe_to_pid:
                    found.add(iframe_to_pid[code])
                else:
                    unmapped.setdefault(code, []).append(aid)
            for pid in sorted(found):
                item(pid)["링크"] = item(pid)["링크"] or "https://link.coupang.com/a/" + pid
                use(pid, week, aid, "앱 글")
    return sorted(items.values(), key=lambda x: x["id"]), unmapped


def main():
    ap = argparse.ArgumentParser(description="W싼세계 이미 쓴 상품 목록")
    ap.add_argument("--before", required=True, help="이 주(월요일)보다 앞선 주만")
    ap.add_argument("--out", default=USED_PATH)
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    items, unmapped = collect(a.before)
    data = {"설명": "W싼세계에서 이미 쓴 상품(%s 주 앞까지). python tools/wp_used_products.py --before <이번 주> 로 다시 만든다." % a.before,
            "상품": items, "상품id를 알 수 없는 카드 주소(coupa.ng)": unmapped}
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("상품 %d개(상품명 있음 %d개) · 상품id 모르는 카드 %d개 → %s"
          % (len(items), sum(1 for x in items if x["상품명"]), len(unmapped), a.out))


if __name__ == "__main__":
    main()
