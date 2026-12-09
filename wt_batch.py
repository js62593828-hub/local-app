# -*- coding: utf-8 -*-
"""W 칼툴(worktools_wp) 전용: '주간 원고 일괄 처리' 화면용 계산 + 일괄 예약 발행.

- 혜택주머니 lt_batch.py·싼세계 wp_batch.py 는 한 글자도 고치지 않는다(복제가 먼저). wp_batch 의 실행기 틀(BatchRunner)·검사 함수만 가져다 쓴다.
- 혜택주머니와 다른 점: 대표·세부·묶음 없음(한 질문 = 한 글) / 예약 시각은 앱 데이터의
  platform_published_at['wordpress'](날짜) + platform_scheduled_time['wordpress'](시각) 에 들어 있다 /
  '워드프레스에 글이 있음' 은 글 번호·주소가 있을 때만(날짜만 있는 건 예약 예정일 뿐) /
  같은 시:분이 며칠에 걸쳐 반복돼도 허용(같은 날 60분 간격만 지킴) / 표지 없음은 표시만 하고 막지 않는다.
- 화면을 열 때는 읽기만. 쓰는 곳은 '변경 저장' 뿐: articles_worktools_wp.json 의 그 글 예약 날짜·시각 두 칸(쓰기 전 백업) + 주간기획/칼툴_<주>/08_예약변경.md.
- 일괄 발행은 새 발행 코드를 만들지 않고 기존 단건 라우트(/article/<id>/publish-to-wordpress)를 같은 값으로 부른다.
"""
import json
import os
import re
import time
from datetime import datetime, timedelta

import wp_batch as wb  # 싼세계 쪽 코드: 읽어서 쓰기만 한다(고치지 않음)
import metadata_parser

ROOT = os.path.dirname(os.path.abspath(__file__))
PLAN_ROOT = os.path.join(ROOT, "주간기획")
CHANNEL = "worktools_wp"
WEEKDAY = wb.WEEKDAY
WT_CATS = ["엑셀", "구글 시트", "문서·PDF", "노션·협업", "AI 업무 활용"]
LEAD_MIN = wb.LEAD_MIN
MIN_GAP_MIN = wb.MIN_GAP_MIN


def _dt(date_s, time_s):
    return wb._dt(date_s, time_s)


def has_post(article: dict) -> bool:
    """워드프레스에 글이 실제로 있는지(글 번호 또는 주소). 날짜만 있는 건 예약 예정일이라 세지 않는다."""
    return bool((article.get("platform_post_id") or {}).get("wordpress")
                or (article.get("platform_published_url") or {}).get("wordpress"))


def sched_dt(article: dict):
    """그 글의 예약(예정) 시각 → datetime, 없으면 None."""
    d = (article.get("platform_published_at") or {}).get("wordpress")
    t = (article.get("platform_scheduled_time") or {}).get("wordpress")
    return _dt(str(d)[:10], (t or "00:00")[:5]) if d else None


def list_weeks(queue: list, articles: dict) -> list:
    return sorted({q.get("week") for q in queue if q.get("week") and q["id"] in articles})


def default_week(weeks: list, now: datetime) -> str:
    for w in weeks:
        try:
            if now < datetime.strptime(w, "%Y-%m-%d") + timedelta(days=14):
                return w
        except ValueError:
            continue
    return weeks[-1] if weeks else ""


def _cover_ok(article: dict) -> str:
    return wb._cover_ok(article)


def build_week(week: str, queue: list, articles: dict, now: datetime) -> dict:
    """한 주 화면용 표(읽기만). 반환 {week, rows[], summary{}}. 행 순서는 날짜·시각 순."""
    rows = []
    for q in queue:
        aid = q["id"]
        art = articles.get(aid)
        if q.get("week") != week or not art:
            continue
        dt = sched_dt(art)
        memo = metadata_parser.parse_metadata_memo((art.get("platform_metadata") or {}).get("wordpress") or "")
        cat, tag = (memo.get("category") or "").strip(), (memo.get("tag") or "").strip()
        fin = (art.get("platform_final") or {}).get("wordpress") or ""
        title = ((art.get("platform_title") or {}).get("wordpress") or q.get("keyword") or aid).strip()
        problems = []
        if not fin:
            problems.append("최종본 없음")
        if not dt:
            problems.append("예약 시각 없음")
        if not cat:
            problems.append("카테고리 없음")
        elif cat not in WT_CATS:
            problems.append(f"카테고리 '{cat}' 는 {len(WT_CATS)}개({'·'.join(WT_CATS)}) 밖이에요")
        if "[확인 필요]" in fin:
            problems.append("본문에 [확인 필요]가 남아 있음")
        if not memo.get("slug"):
            problems.append("슬러그 없음")
        state = "발행 전"
        if has_post(art):
            state = "워드프레스 예약됨" if (dt and dt > now) else "발행됨"
        editable = state == "발행 전" and bool(dt)
        if state == "발행 전" and problems:
            state = "문제"
        rows.append({
            "id": aid, "aid": aid, "date": dt.strftime("%Y-%m-%d") if dt else "", "wd": WEEKDAY[dt.weekday()] if dt else "?",
            "time": dt.strftime("%H:%M") if dt else "", "title": title, "keyword": q.get("keyword", ""),
            "cover": _cover_ok(art),  # 없으면 빈 값: 표시만 하고 막지 않는다
            "category": cat, "tag_text": tag, "tag_count": len(wb.split_tags(tag)),
            "state": state, "problems": problems, "editable": editable, "locked": not editable,
        })
    rows.sort(key=lambda r: (r["date"], r["time"]))
    by_date, by_cat, probs, nocover = {}, {}, 0, 0
    for r in rows:
        k = f"{r['date'][5:]}({r['wd']})" if r["date"] else "(없음)"
        by_date[k] = by_date.get(k, 0) + 1
        c = r["category"] or "(없음)"
        by_cat[c] = by_cat.get(c, 0) + 1
        probs += 1 if r["problems"] else 0
        nocover += 0 if r["cover"] else 1
    return {"week": week, "rows": rows, "summary": {"by_date": by_date, "by_cat": by_cat, "problems": probs, "nocover": nocover}}


# ───────────────────────── 날짜·시각 바꾸기 ─────────────────────────

def existing_scheduled(articles: dict, now: datetime) -> list:
    return [(aid, d) for aid, a in articles.items() if has_post(a) for d in [sched_dt(a)] if d]


def validate_changes(rows: list, changes: dict, now: datetime, existing: list) -> dict:
    """지난 시각 금지 · 같은 날 두 글 60분 이상 · 이미 워드프레스에 예약된 시각과 겹침 금지. (같은 시:분이 다른 날 반복되는 건 허용)"""
    errs = {}
    state = {r["id"]: (r["date"], r["time"]) for r in rows}
    state.update(changes)
    row_ids = {r["id"] for r in rows}
    for aid, (d, t) in changes.items():
        dt = _dt(d, t)
        if not dt:
            errs[aid] = "날짜·시각 모양이 틀렸어요"
            continue
        if dt < now:
            errs[aid] = "지난 시각이에요"
            continue
        others = [(oid, v) for oid, v in state.items() if oid != aid]
        if any(od == d and _dt(od, ot) and abs((_dt(od, ot) - dt).total_seconds()) < MIN_GAP_MIN * 60 for _, (od, ot) in others):
            errs[aid] = f"같은 날 다른 글과 {MIN_GAP_MIN}분 안이에요"
            continue
        if any(x != aid and x not in row_ids and edt == dt for x, edt in existing):
            errs[aid] = "이미 워드프레스에 예약된 시각과 겹쳐요"
    return errs


def save_changes(week: str, changes: dict, now: datetime, queue: list, load_fn, save_fn, articles_path: str,
                 plan_root: str = None) -> dict:
    """그 글 예약 날짜·시각 두 칸 '만' 고친다(쓰기 전 백업). 검사에 걸리면 아무것도 저장하지 않는다."""
    articles = load_fn()
    data = build_week(week, queue, articles, now)
    editable = {r["id"]: r for r in data["rows"] if r["editable"]}
    real = {k: v for k, v in changes.items() if k in editable and (editable[k]["date"], editable[k]["time"]) != v}
    if not real:
        return {"ok": True, "errs": {}, "backup": "", "changed": [], "log": ""}
    errs = validate_changes(data["rows"], real, now, existing_scheduled(articles, now))
    if errs:
        return {"ok": False, "errs": errs, "backup": "", "changed": [], "log": ""}
    d = os.path.dirname(articles_path)
    stem = f"articles_worktools_wp.backup_before_wt_batch_{now:%Y%m%d_%H%M%S}"
    backup, n = os.path.join(d, stem + ".json"), 1
    while os.path.exists(backup):
        backup = os.path.join(d, f"{stem}_{n}.json")
        n += 1
    with open(articles_path, "rb") as f:
        raw = f.read()
    with open(backup, "wb") as f:
        f.write(raw)
    fresh = load_fn()  # 백업 직후 다시 읽어서 그 글 두 칸만 바꾼다
    lines = []
    for aid, (dd, tt) in real.items():
        before = f"{fresh[aid]['platform_published_at'].get('wordpress')} {fresh[aid]['platform_scheduled_time'].get('wordpress')}"
        fresh[aid]["platform_published_at"] = {**fresh[aid]["platform_published_at"], "wordpress": dd}
        fresh[aid]["platform_scheduled_time"] = {**fresh[aid]["platform_scheduled_time"], "wordpress": tt}
        lines.append(f"| {now:%Y-%m-%d %H:%M} | {editable[aid]['title'].replace('|', '/')} | {before} | {dd} {tt} |")
    save_fn(fresh)
    return {"ok": True, "errs": {}, "backup": backup, "changed": sorted(real), "log": append_change_log(week, lines, plan_root)}


def append_change_log(week: str, lines: list, plan_root: str = None) -> str:
    wk = os.path.join(plan_root or PLAN_ROOT, f"칼툴_{week}")
    os.makedirs(wk, exist_ok=True)
    path = os.path.join(wk, "08_예약변경.md")
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        if new:
            f.write(f"# 칼툴 예약 변경 기록 (주 {week})\n\n| 바꾼 시각 | 글 | 전 | 후 |\n|---|---|---|---|\n")
        f.write("\n".join(lines) + "\n")
    return path


# ───────────────────────── 일괄 예약 발행 ─────────────────────────

def make_plan(week: str, rows: list, picked_ids: list, now: datetime, wp_cat_names=None) -> dict:
    """고른 글 중 보낼 수 있는 것(targets)과 빠지는 것(excluded+이유). wp_cat_names=None 이면 카테고리 확인 못 함 → 모두 제외."""
    by_id = {r["id"]: r for r in rows}
    cand, excluded = [], []
    for pid in picked_ids:
        r = by_id.get(pid)
        if not r:
            excluded.append({"id": pid, "title": "(표에 없음)", "reason": "표에 없는 글"})
            continue
        why = wb.eligibility(r, now)
        if r["category"] in WT_CATS:
            if wp_cat_names is None:
                why.append("워드프레스 카테고리 목록을 못 읽어서 확인 못 함")
            elif r["category"] not in wp_cat_names:
                why.append(f"워드프레스에 '{r['category']}' 카테고리가 없어요(발행하면 새로 만들어져요)")
        if why:
            excluded.append({"id": pid, "title": r["title"], "reason": " · ".join(dict.fromkeys(why))})
        else:
            cand.append(r)
    targets = sorted(({"id": r["id"], "title": r["title"], "date": r["date"], "time": r["time"], "wd": r["wd"],
                       "category": r["category"], "tag_text": r["tag_text"]} for r in cand),
                     key=lambda t: (t["date"], t["time"]))
    return {"week": week, "targets": targets, "excluded": excluded}


class WtBatchRunner(wb.BatchRunner):
    """싼세계 BatchRunner 와 같은 틀(토큰 한 번만 · 한 번에 하나 · 한 편씩 · 실패 시 멈춤). 글 있음 판정·결과 파일만 칼툴 방식."""

    def _run(self, send_fn, load_article_fn, now_fn, sleep_sec, result_root):
        st = self.state
        try:
            sent_any = False
            for it in st["items"]:
                art = load_article_fn(it["id"])
                if art is None:
                    it["result"] = "건너뜀 — 앱에서 글을 못 찾음"
                    continue
                if has_post(art):
                    it["result"] = "건너뜀 — 이미 워드프레스에 있음"
                    continue
                dt = _dt(it["date"], it["time"])
                if not dt or dt < now_fn() + timedelta(minutes=LEAD_MIN):
                    it["result"] = f"건너뜀 — 예약 시각이 {LEAD_MIN}분 안으로 가까워짐"
                    continue
                if sent_any and sleep_sec:
                    time.sleep(sleep_sec)
                it["result"] = "보내는 중"
                ok, detail, post_id = send_fn(it)
                sent_any = True
                if ok:
                    it["result"] = "예약 완료"
                    it["post_id"] = str(post_id or "")
                else:
                    it["result"] = "실패 — " + (detail or "")[:300]
                    st["status"] = "stopped"
                    for rest in st["items"][st["items"].index(it) + 1:]:
                        rest["result"] = "보내지 않음(앞 글 실패로 멈춤)"
                    break
            if st["status"] == "running":
                st["status"] = "done"
        except Exception as e:  # noqa: BLE001
            st["status"] = "stopped"
            for it in st["items"]:
                if it["result"] in ("대기", "보내는 중"):
                    it["result"] = "보내지 않음/불명 — 오류: " + str(e)[:200]
        finally:
            st["finished"] = now_fn().strftime("%Y-%m-%d %H:%M:%S")
            try:
                append_result_file(st, result_root)
            except OSError:
                pass
            self._run_lock.release()


def append_result_file(st: dict, plan_root: str = None) -> str:
    wk = os.path.join(plan_root or PLAN_ROOT, f"칼툴_{st['week']}")
    os.makedirs(wk, exist_ok=True)
    path = os.path.join(wk, "09_일괄발행_결과.md")
    lines = [f"\n## 일괄 예약 발행 {st['started']} ~ {st['finished']} — {'끝' if st['status'] == 'done' else '중간에 멈춤'}", "",
             "| 제목 | 결과 | 워드프레스 글 id | 예약 시각 |", "|---|---|---|---|"]
    for it in st["items"]:
        lines.append(f"| {it['title']} | {it['result']} | {it.get('post_id') or ''} | {it['date']} {it['time']} |")
    for ex in st.get("excluded") or []:
        lines.append(f"| {ex['title']} | 제외 — {ex['reason']} | | |")
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        if new:
            f.write(f"# 칼툴 일괄 예약 발행 결과 (주 {st['week']})\n")
        f.write("\n".join(lines) + "\n")
    return path


RUNNER = WtBatchRunner()
CAT_CHECK = None  # 시험에서 바꿔 끼우는 자리. 기본은 wp_category_names


def wp_category_names(wp_publisher) -> "set | None":
    """워드프레스에 지금 있는 카테고리 이름(GET 읽기만). 못 읽으면 None."""
    try:
        names, page = set(), 1
        while page <= 5:
            r = wp_publisher._request("get", wp_publisher._api_url(f"categories?per_page=100&page={page}&_fields=id,name"),
                                      headers=wp_publisher._auth_header(), retries=1, timeout=30)
            if r.status_code != 200:
                return None if page == 1 else names
            batch = r.json()
            names |= {c["name"] for c in batch}
            if len(batch) < 100:
                break
            page += 1
        return names
    except Exception:  # noqa: BLE001
        return None


# ───────────────────────── 화면 라우트 (app.py 에서 register_routes 로 한 번만 연결) ─────────────────────────

def register_routes(flask_app, m):
    """m = app 모듈. 이 채널(worktools_wp)에서만 동작하고, 다른 채널에서 열면 첫 화면으로 보낸다."""
    from flask import redirect, render_template, request, url_for

    def _only_wt():
        return m.get_active_channel_id() == CHANNEL

    def _wt_articles():
        try:
            return json.loads(m._read_text_retry(m.CHANNELS[CHANNEL]["articles_file"]))
        except FileNotFoundError:
            return {}

    def _empty():
        return {"week": "", "rows": [], "summary": {"by_date": {}, "by_cat": {}, "problems": 0, "nocover": 0}}

    def _screen(week, errs=None, form_vals=None, notice=""):
        now = datetime.now().replace(second=0, microsecond=0)
        arts, queue = m.load_articles(), m.load_queue()
        weeks = list_weeks(queue, arts)
        week = week if week in weeks else default_week(weeks, now)
        data = build_week(week, queue, arts, now) if week else _empty()
        for r in data["rows"]:
            r["pickable"] = r["editable"] and not r["problems"]
            fv = (form_vals or {}).get(r["id"])
            r["in_val"] = f"{fv[0]}T{fv[1]}" if fv else (f"{r['date']}T{r['time']}" if r["date"] else "")
            r["err"] = (errs or {}).get(r["id"], "")
            r["ampm"] = ("오전" if r["time"] < "12:00" else "오후") if r["time"] else ""
        return render_template("wt_batch.html", data=data, weeks=weeks, week=week, notice=notice, running=RUNNER.running(),
                               now=now.strftime("%Y-%m-%d %H:%M"))

    @flask_app.route("/wt-batch")
    def wt_batch_screen():
        if not _only_wt():
            return redirect(url_for("index"))
        return _screen(request.args.get("week", ""), notice=request.args.get("notice", ""))

    @flask_app.route("/wt-batch/save", methods=["POST"])
    def wt_batch_save():
        """'변경 저장': 그 글 예약 날짜·시각 두 칸만(백업 후). 워드프레스에는 아무것도 보내지 않는다."""
        if not _only_wt():
            return redirect(url_for("index"))
        week = request.form.get("week", "")
        if RUNNER.running():
            return redirect(url_for("wt_batch_screen", week=week, notice="저장하지 않았어요 — 일괄 예약 발행이 진행 중이에요. 끝난 뒤에 저장하세요."))
        now = datetime.now().replace(second=0, microsecond=0)
        arts, queue = m.load_articles(), m.load_queue()
        if week not in list_weeks(queue, arts):
            return redirect(url_for("wt_batch_screen"))
        data = build_week(week, queue, arts, now)
        changes, form_vals = {}, {}
        for r in data["rows"]:
            v = (request.form.get("dt_" + r["id"]) or "").strip()
            if r["editable"] and v:
                form_vals[r["id"]] = (v[:10], v[11:16])
                changes[r["id"]] = (v[:10], v[11:16])
        res = save_changes(week, changes, now, queue, m.load_articles, m.save_articles, m.CHANNELS[CHANNEL]["articles_file"])
        if not res["ok"]:
            return _screen(week, errs=res["errs"], form_vals=form_vals, notice="저장하지 않았어요 — 빨간 줄을 고쳐 주세요.")
        msg = f"저장했어요 ({len(res['changed'])}편 시각 변경)." if res["changed"] else "바뀐 시각이 없어요."
        return redirect(url_for("wt_batch_screen", week=week, notice=msg))

    @flask_app.route("/wt-batch/confirm", methods=["POST"])
    def wt_batch_confirm():
        """'고른 글 일괄 예약 발행' 첫 단계: 아무것도 보내지 않고(워드프레스 카테고리 읽기만) 대상·제외 이유를 보여 준다."""
        if not _only_wt():
            return redirect(url_for("index"))
        week = request.form.get("week", "")
        now = datetime.now().replace(second=0, microsecond=0)
        arts, queue = m.load_articles(), m.load_queue()
        if week not in list_weeks(queue, arts):
            return redirect(url_for("wt_batch_screen"))
        data = build_week(week, queue, arts, now)
        plan = make_plan(week, data["rows"], request.form.getlist("pick"), now, (CAT_CHECK or wp_category_names)(m.wp_publisher))
        token = RUNNER.new_token(plan) if plan["targets"] else ""
        return render_template("wt_batch_confirm.html", plan=plan, token=token, week=week, running=RUNNER.running())

    def _send_one(it):
        """기존 단건 발행 라우트를 최종본 화면 폼과 똑같은 값으로 부른다: 예약 발행 + 그 시각 + 카테고리 + 태그."""
        # 실행 스레드는 요청이 아니라서 사이트가 기본(혜택주머니)으로 돌아가 있다 → 칼툴 사이트로 맞춘다
        m.wp_publisher.set_site_context(m.CHANNELS[CHANNEL].get("wordpress_site"))
        names = (CAT_CHECK or wp_category_names)(m.wp_publisher)
        if names is None or it["category"] not in names:
            return False, f"워드프레스에서 카테고리 '{it['category']}' 를 확인하지 못해 보내지 않음", ""
        c = flask_app.test_client()
        with c.session_transaction() as s:
            s["channel"] = CHANNEL
        r = c.post(f"/article/{it['id']}/publish-to-wordpress", data={
            "publish_mode": "future", "scheduled_at": f"{it['date']}T{it['time']}",
            "category": it["category"], "tag": it["tag_text"]})
        loc = r.headers.get("Location", "")
        if r.status_code == 302 and "wp_published=" in loc:
            pid = (((_wt_articles().get(it["id"]) or {}).get("platform_post_id")) or {}).get("wordpress")
            return True, "", pid
        body = re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<style.*?</style>", "", r.get_data(as_text=True)))
        return False, f"HTTP {r.status_code} " + re.sub(r"\s+", " ", body).strip()[:250], ""

    @flask_app.route("/wt-batch/run", methods=["POST"])
    def wt_batch_run():
        """확인 창에서 '예, 예약합니다'를 눌렀을 때만. 토큰은 한 번만 쓸 수 있다."""
        if not _only_wt():
            return redirect(url_for("index"))
        ok, why = RUNNER.start(request.form.get("token", ""), _send_one, lambda i: _wt_articles().get(i), result_root=PLAN_ROOT)
        if not ok:
            return render_template("error.html", message=why), 409
        return redirect(url_for("wt_batch_progress"))

    @flask_app.route("/wt-batch/progress")
    def wt_batch_progress():
        if not _only_wt():
            return redirect(url_for("index"))
        return render_template("wt_batch_progress.html", st=RUNNER.state)
