# -*- coding: utf-8 -*-
"""assign_candidates.py 의 report 단계: 실행 폴더의 자료를 모아 report.md 와 plan_28.json(새 파일)을 만든다.
입력(실행 폴더): cells.json · akw_volume.json · blog_docs.json · picks.json · category_spec.json · model_volume.json
                 selection.json(내가 고른 키워드·모델) · titles.json(제목 후보) · usage.json
plan.json·대기열·장부는 읽기만 한다."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def jl(p: Path, d=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return d


def won(v) -> str:
    return f"{v:,}원" if v else "가격 표시 안 됨"


def fmt(n) -> str:
    return f"{n:,}" if isinstance(n, int) else ("-" if n is None else str(n))


def md_titles(plan_dir: Path, md_name: str) -> dict:
    """배정안 md 의 '임시 제목' 줄: '- 12/9 MSS1H = 제목' → {'12/9 MSS1H': 제목}"""
    out = {}
    t = (plan_dir / md_name).read_text(encoding="utf-8")
    for m in re.finditer(r"^- (\d+/\d+ [^=\n]+?) = (.+)$", t, re.M):
        out[m.group(1).strip()] = m.group(2).strip()
    return out


def build(r) -> None:
    d = r.dir
    cfg = r.cfg
    plan_dir = ROOT / cfg["plan_dir"]
    akw = jl(d / "akw_volume.json", {})
    docs = jl(d / "blog_docs.json", {})
    picks = jl(d / "picks.json", {"cells": {}})
    cats = jl(d / "category_spec.json", {})
    mvol = jl(d / "model_volume.json", {})
    sel = jl(d / "selection.json", {})
    titles = jl(d / "titles.json", {})
    usage = r.usage
    L = ["# 12/7 주 ★ 12칸 + 틀 E 1칸 후보 보고서", "",
         f"- 만든 폴더: `{d.relative_to(ROOT).as_posix()}` · 이번 주: {cfg['week']}",
         f"- 사용량: 검색광고 키워드 조회 {usage['searchad']}회(한도 {cfg['searchad_limit']}) · 블로그 문서 수 조회 {usage['blog']}회 · "
         f"에고라이트 페이지 {usage['ego_pages']}개(한도 {cfg['ego_page_limit']}) · 서브에이전트 {usage['subagent']}회(한도 20)",
         "- 읽기만 했습니다: push_plan·plan.json·앱 대기열·장부·링크 발급·블로그 쓰기·git push 모두 안 함.", ""]
    # ── 틀 A
    L += ["## 1. 틀 A 4칸 (키워드 후보 3개 · 제목 후보 3개)", "",
          "기준: 지난 2주(11/23·11/30 주) 틀 A 키워드와 같은 것 뺌(겹침 없음 확인). 새 4칸은 '고르는 법' 금지, '추천'은 4칸 중 1편까지, 같은 끝맺음은 주 7편 중 2편까지(기존 틀 A: 고르는 법 2편·추천 1편).", ""]
    ta = titles.get("a", {})
    for c in cfg["a_cells"]:
        cell = c["cell"]
        L += [f"### {cell}", "", "| 키워드 후보 | 월간 검색량 | 블로그 문서 수 | 비고 |", "|---|---|---|---|"]
        for w in sel.get("a", {}).get(cell, []):
            v = akw.get(w, {})
            note = sel.get("a_notes", {}).get(w, "")
            L.append(f"| {w} | {fmt(v.get('total'))} | {fmt(docs.get(w))} | {note} |")
        L += ["", "| 제목 후보 | 끝맺음 갈래 | 글자 수 |", "|---|---|---|"]
        for t in ta.get(cell, []):
            L.append(f"| {t['title']} | {t['type']} | {len(t['title'])} |")
        extra = [w for w in c["kw_pool"] if w not in sel.get("a", {}).get(cell, [])]
        if extra:
            L.append("")
            L.append("조회했지만 후보에서 뺀 말: " + ", ".join(f"{w}({fmt(akw.get(w, {}).get('total'))}/{fmt(docs.get(w))})" for w in extra))
        L.append("")
    # ── 틀 B
    L += ["## 2. 틀 B 8칸 (모델 후보 3개 · 제목 후보 2개)", "",
          "기준: 쇼핑커넥트 검색 목록(읽기만) · 평점 4.5 이상 · 리뷰 많은 순 · 브랜드 서로 다르게 · 장부(상품id·같은 모델)에 없음. '카테고리'는 스토어 페이지에서 읽은 값이면 ✔, 못 읽은 것은 '이름만'(실제 종류 미확인).", ""]
    tb = titles.get("b", {})
    for c in cfg["b_cells"]:
        cell = c["cell"]
        pk = picks.get("cells", {}).get(cell, {})
        byid = {x["pid"]: x for x in pk.get("ranked", [])}
        L += [f"### {cell} — 끝맺음 고정: {c['ending']}", ""]
        w = pk.get("why", {})
        L.append(f"검색 목록 {pk.get('list_total') or '-'}개 중 이름·평점·장부 기준 통과 {pk.get('pool_size', 0)}개 (제외: " + ", ".join(f"{k} {v}" for k, v in w.items() if v) + ")")
        L += ["", "| 순위 | 브랜드 모델명 | 상품id | 평점 | 리뷰 수 | 가격 | 카테고리 | 모델명 월간 검색량 |", "|---|---|---|---|---|---|---|---|"]
        ids = sel.get("models", {}).get(cell, [])
        for i, pid in enumerate(ids, 1):
            x = byid.get(pid) or {}
            cg = (cats.get(pid) or {}).get("category")
            cgt = f"✔ {cg.split('>')[-1] if cg else ''}（{cg}）" if cg else "이름만"
            q = sel.get("queries", {}).get(pid) or f"{x.get('brand_label', '')} {x.get('model', '')}".strip()
            v = mvol.get(q, {})
            vt = f"{fmt(v.get('total'))} (검색어: {q})" if v else "-"
            L.append(f"| {i} | {x.get('brand_label', '')} {x.get('model', '')} · {x.get('name', '')[:34]} | {pid} | {x.get('rating')} | {fmt(x.get('reviews'))} | {won(x.get('price'))} | {cgt} | {vt} |")
        if len(ids) < 3:
            L.append("")
            L.append(f"⚠ 모델 후보 {len(ids)}개 — 3개에 못 미친 이유: {sel.get('short_reason', {}).get(cell, '(적어 둘 것)')}")
        L += ["", "| 제목 후보 | 궁금증 근거 | 글자 수 |", "|---|---|---|"]
        for t in tb.get(cell, []):
            L.append(f"| {t['title']} | {t.get('basis', '')} | {len(t['title'])} |")
        notes = sel.get("cell_notes", {}).get(cell)
        if notes:
            L += ["", notes]
        L.append("")
    # ── 틀 E
    e = cfg["e_cell"]
    es = sel.get("e", {})
    L += [f"## 3. 틀 E — {e['cell']}", ""]
    L += ["| 항목 | 값 |", "|---|---|"]
    L.append(f"| 쇼핑커넥트 상품 여부 | {es.get('exists', '(확인 필요)')} |")
    L.append(f"| 상품id | {es.get('pid', '-')} |")
    L.append(f"| 상품명 · 평점 · 리뷰 · 가격 | {es.get('line', '-')} |")
    L.append(f"| 검색어 · 월간 검색량 | {es.get('query', '-')} · {fmt(mvol.get(es.get('query', ''), {}).get('total'))} |")
    exp = ROOT / e["experience_dir"]
    pid = es.get("pid")
    memo = exp / f"{pid}.md" if pid else None
    if exp.exists():
        found = [f.name for f in exp.glob("*.md")]
    else:
        found = []
    L.append(f"| 경험 메모 | {'있음: ' + memo.name if memo and memo.exists() else '없음 — ' + e['experience_dir'] + '/ 폴더' + ('에 ' + ', '.join(found) if found else ' 자체가 없음') + ' → 원고 전에 \"경험 메모 필요: ' + str(pid) + '\"'} |")
    L += ["", "| 제목 후보 | 근거 | 글자 수 |", "|---|---|---|"]
    for t in titles.get("e", []):
        L.append(f"| {t['title']} | {t.get('basis', '')} | {len(t['title'])} |")
    if es.get("notes"):
        L += ["", es["notes"]]
    L.append("")
    # ── 주 분산 점검
    if sel.get("distribution"):
        L += ["## 4. 주 분산 점검", "", sel["distribution"], ""]
    # ── 못 채운 것
    if sel.get("open_issues"):
        L += ["## 5. 확인이 필요한 것", ""] + [f"- {x}" for x in sel["open_issues"]] + [""]
    (d / "report.md").write_text("\n".join(L), encoding="utf-8")
    print("report.md 저장:", d / "report.md")
    # ── plan_28.json
    plan = jl(plan_dir / "plan.json")
    byk = {x["keyword"]: x for x in plan["plans"]}
    mdt = md_titles(plan_dir, cfg["assign_md"])
    out = []
    for x in cfg["existing"]:
        src = dict(byk[x["plan_keyword"]])
        src["publish_date"] = x["date"]
        if x.get("title_from_md"):
            src["final_title"] = mdt[x["title_from_md"]]
            src["title_provisional"] = True
        out.append({"date": x["date"], "slot": x["slot"], "frame": x["frame"], "status": "existing", "entry": src})
    for c in cfg["a_cells"]:
        out.append({"date": c["date"], "slot": c["slot"], "frame": "A", "status": "star", "cell": c["cell"],
                    "candidates": {"keywords": [{"keyword": w, "monthly": akw.get(w, {}).get("total"), "blog_docs": docs.get(w)} for w in sel.get("a", {}).get(c["cell"], [])],
                                   "titles": ta.get(c["cell"], [])},
                    "confirmed": {"keyword": "", "title": "", "products": []}})
    for c in cfg["b_cells"]:
        pk = picks.get("cells", {}).get(c["cell"], {})
        byid = {x["pid"]: x for x in pk.get("ranked", [])}
        cand = []
        for pid in sel.get("models", {}).get(c["cell"], []):
            x = byid.get(pid, {})
            q = sel.get("queries", {}).get(pid) or f"{x.get('brand_label', '')} {x.get('model', '')}".strip()
            cand.append({"pid": pid, "brand": x.get("brand_label"), "model": x.get("model"), "name": x.get("name"), "rating": x.get("rating"),
                         "reviews": x.get("reviews"), "price": x.get("price"), "category": (cats.get(pid) or {}).get("category", ""),
                         "model_query": q, "model_volume": mvol.get(q, {}).get("total")})
        out.append({"date": c["date"], "slot": c["slot"], "frame": "B", "status": "star", "cell": c["cell"], "ending": c["ending"],
                    "candidates": {"models": cand, "titles": tb.get(c["cell"], [])},
                    "confirmed": {"keyword": "", "title": "", "products": []}})
    out.append({"date": e["date"], "slot": e["slot"], "frame": "E", "status": "star", "cell": e["cell"],
                "candidates": {"product": es, "titles": titles.get("e", [])},
                "confirmed": {"keyword": "", "title": "", "products": []}})
    out.sort(key=lambda z: (z["date"], z["slot"]))
    obj = {"week": cfg["week"], "channel": "radar_naver", "source": "assign_candidates.py (읽기 전용, plan.json·대기열 안 건드림)",
           "count": len(out), "plans": out}
    (d / "plan_28.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    print("plan_28.json 저장:", len(out), "칸")
