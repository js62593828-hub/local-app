# -*- coding: utf-8 -*-
"""데스크피커 주간 배정안의 ★ 칸(새 칸)에 키워드·제품 후보를 채우는 읽기 전용 도구.

하는 일(전부 읽기만): 검색광고 키워드 도구(월간 검색량) · 블로그 검색(문서 수) · 쇼핑커넥트 검색 목록·상품 페이지(에고라이트).
안 하는 일: push_plan · plan.json 덮어쓰기 · 앱 대기열·장부 수정 · 링크 발급 · 블로그 쓰기.
칸 정의는 tools/assign_cells_<주>.json. 결과는 <plan_dir>/assign_run_<날짜시각>/ 에만 저장(같은 명령으로 이어 받기).

순서:
  python tools/assign_candidates.py init  [--cells tools/assign_cells_20261207.json]
  python tools/assign_candidates.py akw        틀 A 키워드 후보의 검색량·블로그 문서 수
  python tools/assign_candidates.py search     틀 B·E 쇼핑커넥트 검색 목록 읽기(에고라이트, 검색어마다 1페이지)
  python tools/assign_candidates.py pick       모델 후보 고르기(평점·리뷰·브랜드·장부) → picks.json
  python tools/assign_candidates.py cat        상위 후보의 스토어 페이지 카테고리·사양 글자 읽기(1상품 = 2페이지)
  python tools/assign_candidates.py mvol       고른 모델의 '브랜드 모델명' 검색량
  python tools/assign_candidates.py report     report.md + plan_28.json (titles.json 이 있으면 합침)
  python tools/assign_candidates.py status     사용량 보기
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

import product_candidates as pc  # noqa: E402
import radar_used_products as ru  # noqa: E402

pc.BRANDCONNECT = pc.BRANDCONNECT_RADAR  # 지금 로그인된 데스크피커 쇼핑커넥트 채널 주소(읽기만)
OVERSEAS = r"해외\s?직구|직구|110\s?V|해외\s?전용|해외용|미국형|일본형|유럽형|영국형|UK\s?플러그|US\s?플러그|EU\s?플러그|\bUS\b|\bUK\b|일본\s?정품|미국\s?정품|돼지코\s?필요"
DEFAULT_CELLS = ROOT / "tools" / "assign_cells_20261207.json"


# ───────────── 공통 ─────────────

def jload(p: Path, default=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return default


def jsave(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def nospace(s: str) -> str:
    return re.sub(r"\s", "", s or "").lower()


class Run:
    def __init__(self, run_dir: Path):
        self.dir = run_dir
        self.cfg = jload(run_dir / "cells.json")
        self.usage = jload(run_dir / "usage.json", {}) or {}
        for k in ("searchad", "blog", "ego_pages", "subagent"):
            self.usage.setdefault(k, 0)

    def save_usage(self) -> None:
        jsave(self.dir / "usage.json", self.usage)

    @property
    def ego_left(self) -> int:
        return self.cfg["ego_page_limit"] - self.usage["ego_pages"]


def find_run(arg: str | None) -> Run:
    if arg:
        return Run(Path(arg))
    base = ROOT / "pipeline" / "keyword_run"
    cands = sorted(base.glob("*_radar_naver/assign_run_*"))
    if not cands:
        sys.exit("실행 폴더가 없습니다. 먼저 init 을 하세요.")
    return Run(cands[-1])


def cmd_init(a) -> None:
    cfg = json.loads(Path(a.cells).read_text(encoding="utf-8"))
    d = ROOT / cfg["plan_dir"] / f"assign_run_{datetime.now():%Y%m%d_%H%M%S}"
    d.mkdir(parents=True)
    jsave(d / "cells.json", cfg)
    jsave(d / "usage.json", {"searchad": a.prior_searchad, "blog": 0, "ego_pages": 0, "subagent": 0,
                              "note": f"searchad 시작값 {a.prior_searchad} = init 전에 한 탐색 조회"})
    print("실행 폴더:", d)


def cmd_status(a) -> None:
    r = find_run(a.run)
    print(r.dir)
    print(json.dumps(r.usage, ensure_ascii=False))


# ───────────── 검색량·블로그 문서 수 ─────────────

def searchad_volumes(r: Run, words: list[str], cache_name: str) -> dict:
    """words 의 월간 검색량(PC+모바일). 5개씩 1회 호출. 캐시에 있으면 건너뜀. 호출 수 한도를 넘기면 멈춤."""
    import config
    import naver_api
    assert not config.USE_MOCK, "목업 모드 — 실제 검색량이 아님"
    cache = jload(r.dir / cache_name, {}) or {}
    todo = [w for w in dict.fromkeys(words) if w not in cache]
    for i in range(0, len(todo), 5):
        if r.usage["searchad"] >= r.cfg["searchad_limit"]:
            print("검색광고 호출 한도에 닿음 — 멈춤")
            break
        part = todo[i:i + 5]
        rows = naver_api.get_keyword_stats(part, expand=False)
        r.usage["searchad"] += 1
        by = {nospace(x["keyword"]): x for x in rows}
        for w in part:
            x = by.get(nospace(w))
            if x:
                t = x["pc_count"] + x["mobile_count"]
                cache[w] = {"pc": x["pc_count"], "mobile": x["mobile_count"], "total": t, "note": "10 미만" if t <= 10 else ""}
            else:
                cache[w] = {"pc": 0, "mobile": 0, "total": 0, "note": "조회 결과에 없음(10 미만으로 봄)"}
        jsave(r.dir / cache_name, cache)
        r.save_usage()
    return cache


def blog_docs(r: Run, words: list[str]) -> dict:
    import collect_metrics as cm
    cache = jload(r.dir / "blog_docs.json", {}) or {}
    api = cm.OpenApi()
    for w in dict.fromkeys(words):
        if w in cache:
            continue
        j = api.call("blog", params={"query": w, "display": 1})
        r.usage["blog"] += 1
        cache[w] = (j or {}).get("total") if j else None
        jsave(r.dir / "blog_docs.json", cache)
        r.save_usage()
    return cache


def cmd_akw(a) -> None:
    r = find_run(a.run)
    words = [w for c in r.cfg["a_cells"] for w in c["kw_pool"]]
    vols = searchad_volumes(r, words, "akw_volume.json")
    big = [w for w in words if vols.get(w, {}).get("total", 0) >= 100]
    docs = blog_docs(r, big)
    for c in r.cfg["a_cells"]:
        print("==", c["cell"])
        for w in c["kw_pool"]:
            v = vols.get(w, {})
            print(f"  {w}: 검색량 {v.get('total')} · 블로그 문서 {docs.get(w)}")
    print(json.dumps(r.usage, ensure_ascii=False))


# ───────────── 쇼핑커넥트 검색(에고라이트) ─────────────

def _ego_guard(r: Run, need: int) -> bool:
    if r.usage["ego_pages"] + need > r.cfg["ego_page_limit"]:
        print(f"에고라이트 페이지 한도({r.cfg['ego_page_limit']}) 초과 예정 — 멈춤 (사용 {r.usage['ego_pages']}, 필요 {need})")
        return False
    return True


def search_queries(r: Run) -> list[str]:
    qs = [q for c in r.cfg["b_cells"] for q in c["queries"]]
    ec = r.cfg.get("e_cell")
    if ec:
        qs.extend(ec.get("queries") or [ec["query"]])
    return list(dict.fromkeys(qs))


def cmd_search(a) -> None:
    r = find_run(a.run)
    raw = r.dir / "raw_search"
    todo = [q for q in search_queries(r) if not pc._cache_path(raw, q).exists()]
    if not _ego_guard(r, len(todo)):
        return
    try:
        st = pc.collect_in_batches(todo, lambda k: k, raw, pc.BATCH_KW,
                                   lambda part, tmp: pc._js_naver(part, tmp, 40), "naver", "쇼핑커넥트 검색")
    finally:
        done = len([q for q in todo if pc._cache_path(raw, q).exists()])
        r.usage["ego_pages"] += done
        r.save_usage()
        try:
            pc._finish_space()
        except Exception:  # noqa: BLE001
            pass
    print("상태:", st, "· 에고라이트 페이지 누적", r.usage["ego_pages"])
    if st == "lost":
        print("로그인이 풀렸습니다. 아이디·비밀번호를 넣지 않고 멈춥니다 — 사용자가 에고라이트에서 로그인한 뒤 다시 실행.")


def load_search(r: Run, q: str) -> list[dict]:
    f = pc._cache_path(r.dir / "raw_search", q)
    d = jload(f)
    if not d:
        return []
    its = [pc.parse_naver_item(x, i, d["kw"]) for i, x in enumerate(d["items"], 1)]
    for x in its:
        x["pid"] = pc._pid(x)
        x["brand_label"] = _brand_label(x["name"], x["store"], q)
        x["canon"] = pc.canon_brand(x["name"], x["store"], q) or pc._norm(x["brand_label"])
        x["mkey"] = ru.model_key(x["name"])
        x["model"] = _model_label(x["name"])
        x["query"] = q
        x["list_total"] = d.get("total")
    return its


def _brand_label(name: str, store: str, kw: str) -> str:
    b = pc.canon_brand(name, store, kw)
    if b:
        for w in re.split(r"[\s\[\]()]+", name):
            if w and pc._norm(w) == b:
                return w
        return b
    return re.sub(r"(공식\s?(몰|스토어|샵|판매처)?|스토어|샵|몰|코리아)\s*$", "", store or "").strip() or pc.UNKNOWN_BRAND


_NOT_MODEL = re.compile(r"^(gu\d{2}|e\d{2}|mr16|[48]k|uhd|fhd|qhd|led|usb|wifi|\d+(ml|mm|cm|w|v|hz|k|mah|l|kg|g)(x\d+)?|\d+x\d+)$", re.I)


def _model_label(name: str) -> str:
    cands = [m for m in pc._MODEL_RE.findall(name or "") if re.search(r"\d", m) and not _NOT_MODEL.match(m)]
    if cands:
        return cands[0]
    k = ru.model_key(name)
    tail = k.split("|", 1)[1] if "|" in k else ""
    return tail or "(모델명 미상)"


def dedup_models(items: list[dict]) -> list[dict]:
    seen, out = set(), []
    for x in items:
        k = x["mkey"] if ru.strong_key(x["mkey"]) else (x["mkey"] + "|" + x["pid"])
        if k in seen:
            continue
        seen.add(k)
        out.append(x)
    return out


def cmd_pick(a) -> None:
    r = find_run(a.run)
    blocked = pc.radar_blocked(ru.load_ledger())
    cats = jload(r.dir / "category_spec.json", {}) or {}
    out = {"cells": {}, "made_at": datetime.now().isoformat(timespec="seconds")}
    for c in r.cfg["b_cells"]:
        items, why = [], {"이름 조건 아님": 0, "해외 전용": 0, "평점 4.5 미만/없음": 0, "장부": 0, "카테고리 불일치": 0}
        seen = set()
        for q in c["queries"]:
            for x in load_search(r, q):
                if x["pid"] in seen:
                    continue
                seen.add(x["pid"])
                n = x["name"]
                if not re.search(c["include"], n) or re.search(c["exclude"], n):
                    why["이름 조건 아님"] += 1
                elif re.search(OVERSEAS, n, re.I):
                    why["해외 전용"] += 1
                elif x["rating"] is None or x["rating"] < 4.5:
                    why["평점 4.5 미만/없음"] += 1
                else:
                    items.append(x)
        items.sort(key=lambda x: -(x["reviews"] or 0))
        ok, ex = pc.split_blocked(items, blocked)
        why["장부"] = len(ex)
        ok = dedup_models(ok)
        # 카테고리를 읽은 것은 불일치면 빼고, 브랜드 서로 다르게 위에서부터
        ranked, brands = [], set()
        for x in ok:
            cat = (cats.get(x["pid"]) or {}).get("category")
            if cat and not re.search(c["cat_ok"], cat):
                why["카테고리 불일치"] += 1
                continue
            if x["canon"] in brands:
                continue
            brands.add(x["canon"])
            x["category"] = cat or ""
            ranked.append(x)
        out["cells"][c["cell"]] = {"ending": c["ending"], "why": why, "list_total": items[0]["list_total"] if items else None,
                                    "ranked": [slim(x) for x in ranked[:8]], "pool_size": len(ok), "excluded_by_ledger": [slim(x) for x in ex[:5]]}
        print(f"== {c['cell']} · 통과 {len(ok)} · 브랜드 다른 순위 {len(ranked)} · 제외 {why}")
        for x in ranked[:6]:
            print(f"   {x['pid']} {x['brand_label']} | {x['model']} | {x['name'][:40]} | ★{x['rating']} 리뷰 {x['reviews']} | {x.get('category','')[-30:]}")
    e = r.cfg.get("e_cell") or {"queries": [], "query": ""}
    seen_e, ex = set(), []
    for q in e.get("queries") or ([e["query"]] if e["query"] else []):
        for x in load_search(r, q):
            if x["pid"] not in seen_e and re.search(e["name_must"], x["name"], re.I):
                seen_e.add(x["pid"])
                ex.append(x)
    out["e_cell"] = [slim(x) for x in ex[:8]]
    print("== 틀 E 검색 결과 중 이름 일치:", len(ex))
    for x in ex[:6]:
        print(f"   {x['pid']} {x['name'][:50]} ★{x['rating']} 리뷰 {x['reviews']} 가격 {x['price']}")
    jsave(r.dir / "picks.json", out)


def slim(x: dict) -> dict:
    keys = ("pid", "name", "store", "brand_label", "canon", "model", "mkey", "price", "rating", "reviews", "url", "site_issued", "category", "query", "commission")
    return {k: x.get(k) for k in keys}


# ───────────── 카테고리·사양 글자(상품 1개 = 페이지 2개) ─────────────

def _js_cat_spec(products: list[dict], out_json: Path) -> str:
    """pc._js_category 와 같은 순서(상품 페이지 → 스토어 페이지)로 읽되, 스토어 페이지 글자 앞부분(사양 표)도 같이 저장."""
    js = pc._js_category(products, out_json)
    a = 'const rec = { id: p.id, category: "", error: "" };'
    b = 'rec.category = await page.evaluate(() => {'
    assert a in js and b in js, "pc._js_category 모양이 바뀜 — 고쳐야 함"
    js = js.replace(a, 'const rec = { id: p.id, category: "", error: "", text: "" };')
    return js.replace(b, 'rec.text = await page.evaluate(() => (document.body.innerText || "").slice(0, 6000));\n      ' + b)


def cmd_cat(a) -> None:
    r = find_run(a.run)
    picks = jload(r.dir / "picks.json")
    if not picks:
        sys.exit("먼저 pick 을 하세요.")
    ids = a.ids.split(",") if a.ids else []
    if not ids:
        sys.exit("--ids 상품id,상품id,… 로 읽을 상품을 지정하세요(1상품 = 에고라이트 페이지 2개).")
    path = r.dir / "category_spec.json"
    got = jload(path, {}) or {}
    byid = {x["pid"]: x for v in picks["cells"].values() for x in v["ranked"]}
    byid.update({x["pid"]: x for x in picks.get("e_cell", [])})
    todo = [i for i in ids if i not in got and i in byid]
    if not todo:
        print("읽을 것이 없습니다(이미 읽음).")
        return
    if not _ego_guard(r, 2 * len(todo)):
        return
    prods = [{"id": i, "url": byid[i]["url"]} for i in todo]
    cdir = r.dir / "raw_cat"
    try:
        st = pc.collect_in_batches(prods, lambda p: p["id"], cdir, pc.BATCH_CAT,
                                   lambda part, tmp: _js_cat_spec(part, tmp), "category", "카테고리·사양 읽기")
    finally:
        n = 0
        for p in prods:
            f = pc._cache_path(cdir, p["id"])
            if f.exists():
                d = jload(f)
                got[p["id"]] = {"category": d.get("category", ""), "error": d.get("error", ""), "text": d.get("text", "")}
                n += 1
        jsave(path, got)
        r.usage["ego_pages"] += 2 * n
        r.save_usage()
        try:
            pc._finish_space()
        except Exception:  # noqa: BLE001
            pass
    print("상태:", st, "· 에고라이트 페이지 누적", r.usage["ego_pages"])
    for i in todo:
        g = got.get(i)
        print(" ", i, (g or {}).get("category") or (g or {}).get("error") or "못 읽음")


# ───────────── 모델 검색량 ─────────────

def model_query(x: dict) -> str:
    """'브랜드 모델명' 검색어. 모델 코드가 없으면 브랜드 + 상품 종류 첫 낱말들."""
    m = x.get("model") or ""
    b = x.get("brand_label") or ""
    if m and not m.startswith("(") and re.search(r"\d", m):
        return f"{b} {m}".strip()
    return f"{b} {m}".strip() if m and not m.startswith("(") else b


def cmd_mvol(a) -> None:
    r = find_run(a.run)
    picks = jload(r.dir / "picks.json")
    sel = jload(r.dir / "selection.json")
    if not sel:
        sys.exit("selection.json(칸별 고른 상품id)이 없습니다. report 전에 만들어 둔 것을 쓰세요.")
    qs = []
    for cell, ids in sel.get("models", {}).items():
        byid = {x["pid"]: x for x in picks["cells"][cell]["ranked"]}
        for i in ids:
            q = sel.get("queries", {}).get(i) or model_query(byid[i])
            qs.append(q)
    if sel.get("e_query"):
        qs.append(sel["e_query"])
    qs.extend(sel.get("extra_queries", []))
    v = searchad_volumes(r, qs, "model_volume.json")
    for q in qs:
        print(" ", q, v.get(q, {}).get("total"), v.get(q, {}).get("note", ""))
    print(json.dumps(r.usage, ensure_ascii=False))


# ───────────── 보고서 · plan_28.json ─────────────

def cmd_report(a) -> None:
    from report_assign import build  # 같은 폴더의 보고서 만들기(길어서 분리)
    build(find_run(a.run))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["init", "akw", "search", "pick", "cat", "mvol", "report", "status"])
    ap.add_argument("--run", help="실행 폴더(없으면 가장 최근)")
    ap.add_argument("--cells", default=str(DEFAULT_CELLS))
    ap.add_argument("--ids", default="")
    ap.add_argument("--prior-searchad", type=int, default=0, dest="prior_searchad")
    a = ap.parse_args()
    {"init": cmd_init, "akw": cmd_akw, "search": cmd_search, "pick": cmd_pick, "cat": cmd_cat,
     "mvol": cmd_mvol, "report": cmd_report, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
