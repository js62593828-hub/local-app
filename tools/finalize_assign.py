# -*- coding: utf-8 -*-
"""확정값을 반영한 주간 28칸 계획(plan_28_final.json)을 새 파일로 만든다. 읽기 전용(plan.json·대기열·장부는 안 건드림).
  python tools/finalize_assign.py --run <assign_run 폴더> --confirm tools/assign_confirm_20261207.json
입력: <run>/plan_28.json(후보 포함) + 확정값 파일(칸별 키워드·제목·상품id) + (식물등처럼 다시 돌린 칸의 실행 폴더)
출력: <run>/plan_28_final.json(push_plan 이 읽는 모양: week·plans) + <run>/plan_28_final_check.md(검사 표)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WD = "월화수목금토일"
BANNED = ["후기", "내돈내산", "써보니", "사용기", "실사용", "직접 써본", "최고", "무조건", "100%", "완벽", "강력 추천", "1위"]


def jl(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def ns(s: str) -> str:
    return re.sub(r"\s+", "", s or "")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--confirm", required=True)
    a = ap.parse_args()
    run = ROOT / a.run if not Path(a.run).is_absolute() else Path(a.run)
    cf = jl(ROOT / a.confirm)
    base = jl(run / "plan_28.json")
    run_id = cf["run_id"]
    week = base["week"]
    plant_run = ROOT / cf["plant_run"]
    pk = {}
    for rd in (run, plant_run):
        for v in (jl(rd / "picks.json").get("cells") or {}).values():
            for x in v["ranked"]:
                pk[x["pid"]] = x
    cats = {}
    mvol = {}
    for rd in (run, plant_run):
        cats.update(jl(rd / "category_spec.json"))
        mvol.update(jl(rd / "model_volume.json"))
    akw = jl(run / "akw_volume.json")
    docs = jl(run / "blog_docs.json")
    by = {(c["date"], c["slot"]): c for c in cf["cells"] if not c.get("replaces")}
    plans = []
    # 1) 기존 15칸 + 별칸 처리
    for it in base["plans"]:
        key = (it["date"], it["slot"])
        if it["status"] == "existing":
            e = dict(it["entry"])
            e["publish_date"] = it["date"]
            e["weekday"] = WD[date.fromisoformat(it["date"]).weekday()]
            rad = dict(e["radar"])
            rad.update({"date": it["date"], "title": e["final_title"], "run_id": run_id})
            e["radar"] = rad
            e.update({"slot": it["slot"], "frame": it["frame"], "status": "existing",
                      "title_provisional": bool(e.get("title_provisional"))})
            plans.append(e)
        elif key in by:
            c = by[key]
            plans.append(star(c, it, run_id, pk, cats, mvol, akw, docs))
        # 스마트 스피커 칸은 식물등으로 바뀌어 건너뜀
    for c in cf["cells"]:
        if c.get("replaces"):
            base_c = {"candidates": {"models": plant_models(c, pk, cats, mvol), "titles": c.get("title_candidates", [])}}
            plans.append(star(c, base_c, run_id, pk, cats, mvol, akw, docs))
    plans.sort(key=lambda z: (z["publish_date"], z["slot"]))
    start = min(p["publish_date"] for p in plans)
    end = max(p["publish_date"] for p in plans)
    out = {"week": {"start": start, "end": end}, "channel": "radar_naver", "run_id": run_id,
           "made_at": "2026-11-30", "source": "finalize_assign.py (읽기 전용, plan.json·대기열 안 건드림)",
           "count": len(plans), "plans": plans}
    # 2) 검사
    rows, bad = [], []
    endings = cf["endings"]
    for p in plans:
        t = p.get("final_title") or ""
        kw = p["keyword"]
        end = end_of(p, endings)
        if t:
            ln = len(t)
            ok_len = ln <= 40
            head = ns(t[:15])
            kwn = ns(p.get("title_keyword") or kw)
            ok_kw = kwn in head
            ok_ban = not any(b in t for b in BANNED)
        else:
            ln, ok_len, ok_kw, ok_ban = 0, True, True, True
        rows.append((p["publish_date"], p["slot"], p["frame"], kw, t or "(비워 둠)", ln, ok_len, ok_kw, ok_ban, end))
        if not (ok_len and ok_kw and ok_ban):
            bad.append(kw)
    # 같은 날 틀 B 끝맺음 겹침 / 주 끝맺음별 편수
    dup = []
    for d in sorted({p["publish_date"] for p in plans}):
        es = [end_of(p, endings) for p in plans if p["publish_date"] == d and p["frame"] == "B"]
        es = [e for e in es if e]
        if len(es) != len(set(es)):
            dup.append(d)
    cntB, cntA = {}, {}
    for p in plans:
        e = end_of(p, endings)
        if not e:
            continue
        if p["frame"] == "B":
            cntB[e] = cntB.get(e, 0) + 1
        elif p["frame"] == "A":
            cntA[e] = cntA.get(e, 0) + 1
    (run / "plan_28_final.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    L = ["# plan_28_final 검사", "",
         "| 날짜 | 순번 | 틀 | 키워드 | 제목 | 글자 수 | 40자 이내 | 키워드 앞 15자 | 금지어 없음 | 끝맺음 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r[0][5:]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5] or '-'} | {'✔' if r[6] else '✘'} | {'✔' if r[7] else '✘'} | {'✔' if r[8] else '✘'} | {r[9] or '-'} |")
    L += ["", f"- 같은 날 틀 B 끝맺음 겹침: {'없음' if not dup else ', '.join(dup)}",
          "- 틀 B 끝맺음별 주 편수(한도 6): " + " · ".join(f"{k} {v}" for k, v in cntB.items()) + " → " + ("모두 6 이하" if all(v <= 6 for v in cntB.values()) else "초과 있음"),
          "- 틀 A 끝맺음별 주 편수(한도 2, '고르는 법' 2): " + " · ".join(f"{k} {v}" for k, v in cntA.items()) + " → " + ("모두 2 이하" if all(v <= 2 for v in cntA.values()) else "초과 있음"),
          f"- 칸 수 {len(plans)} · 제목 비어 있는 칸 {sum(1 for p in plans if not p.get('final_title'))}",
          "- 끝맺음 갈래는 기존 15칸 중 틀 B·A 제목을 읽고 정한 것(자동 판정 아님)."]
    (run / "plan_28_final_check.md").write_text("\n".join(L), encoding="utf-8")
    print("plan_28_final.json 저장:", len(plans), "칸 · 검사 문제 칸:", bad or "없음", "· 같은 날 끝맺음 겹침:", dup or "없음")
    print("\n".join(L[3:3 + len(rows)]))
    print(cntB, cntA)


def end_of(p, endings):
    return p.get("ending_type") or endings.get(p["keyword"], "")


def plant_models(c, pk, cats, mvol):
    out = []
    for pid in c["model_pids"]:
        x = pk.get(pid, {})
        q = c["model_queries"].get(pid, "")
        out.append({"pid": pid, "brand": x.get("brand_label"), "model": x.get("model"), "name": x.get("name"), "rating": x.get("rating"),
                    "reviews": x.get("reviews"), "price": x.get("price"), "category": (cats.get(pid) or {}).get("category", ""),
                    "model_query": q, "model_volume": mvol.get(q, {}).get("total")})
    return out


def star(c, it, run_id, pk, cats, mvol, akw, docs):
    d = c["date"]
    kw = c["keyword"]
    frame = c["frame"]
    pid = c.get("pid")
    prods = []
    if pid:
        x = pk.get(pid, {})
        prods = [{"pid": pid, "name": c.get("product_name") or x.get("name", ""), "rating": x.get("rating"), "reviews": x.get("reviews"),
                  "category": (cats.get(pid) or {}).get("category", "")}]
    vol = akw.get(kw, {}).get("total") if frame == "A" else mvol.get(c.get("search_query", kw), {}).get("total")
    e = {"platform": "naver", "keyword": kw, "role": "scheduled", "publish_date": d,
         "weekday": WD[date.fromisoformat(d).weekday()], "final_title": c.get("title", ""), "alt_titles": [],
         "track": "info", "seed": c.get("seed") or kw, "monthly_total": vol,
         "product_need": {"need": True, "count": 3 if frame == "A" else 1, "condition": kw, "link_kind": "네이버 쇼핑커넥트"},
         "radar": {"date": d, "title": c.get("title", ""), "type": frame, "search_query": c.get("search_query", kw), "갈래": c["갈래"],
                   "auto_approved": False, "run_id": run_id, "blog_docs": docs.get(kw) if frame == "A" else None, "score": None},
         "slot": c["slot"], "frame": frame, "status": "star-confirmed" if c.get("title") else "star-title-pending",
         "cell": c["cell"], "confirmed_products": prods, "candidates": it.get("candidates"),
         "ending_type": c.get("ending_type"), "title_keyword": c.get("title_keyword")}
    if c.get("backup_pid"):
        e["backup_products"] = [{"pid": c["backup_pid"], "name": pk.get(c["backup_pid"], {}).get("name", "")}]
    if c.get("note"):
        e["note"] = c["note"]
    return e


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
