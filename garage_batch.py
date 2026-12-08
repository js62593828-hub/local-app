# -*- coding: utf-8 -*-
"""W카앤홈(wp_garage) 전용 '주간 원고 일괄 처리'.

계산은 wp_batch.py 를 고치지 않고 '따로 한 벌 더' 불러와 카앤홈 값(원고 폴더·카테고리·기준 시각)만 바꿔 씁니다.
싼세계가 쓰는 wp_batch 모듈과 서로 영향이 없습니다. 아래 화면 연결(register_routes)은 wp_batch 것을 베낀 것입니다.
"""
import importlib.util
import json
import os
import re
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))

_spec = importlib.util.spec_from_file_location("_garage_wp_batch_copy", os.path.join(ROOT, "wp_batch.py"))
_g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_g)

_g.DRAFT_ROOT = os.path.join(ROOT, "pipeline", "garage_drafts")
_g.CATS = {"자동차 소모품": None, "경고등·고장": None, "전기차": None, "집 수리·공구": None}  # 발행은 이름으로 합니다
_g.BASE_TIMES = {f: (7, 40) for f in "HVMX"}

_orig_meta_view = _g.meta_view
_orig_validate = _g.validate_changes
_orig_append = _g.append_result_file


def meta_view(article: dict) -> dict:
    view = _orig_meta_view(article)
    view["warns"] = [w.replace("싼세계 3개(생활용품·주방용품·생활가전)", "카앤홈 4개(" + " / ".join(_g.CATS) + ")") for w in view["warns"]]
    return view


def _validate(*args, **kwargs):
    return {k: v.replace("싼세계", "카앤홈") for k, v in _orig_validate(*args, **kwargs).items()}


def _append(st, root=None):
    path = os.path.join(root or _g.DRAFT_ROOT, st["week"], "_일괄발행_결과.md")
    new_file = not os.path.exists(path)
    _orig_append(st, root)
    if new_file:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text.replace("# 싼세계", "# 카앤홈", 1))
    return path


_g.meta_view = meta_view
_g.validate_changes = _validate
_g.append_result_file = _append


def register_routes(flask_app, m):
    """m = app 모듈. 이 채널(wp_garage)에서만 동작하고, 다른 채널에서 열면 첫 화면으로 보낸다."""
    from flask import redirect, render_template, request, url_for

    def _only_garage():
        return m.get_active_channel_id() == "wp_garage"

    def _wp_articles():
        """백그라운드 실행 중(요청 밖)에도 쓸 수 있게 파일에서 직접 읽기."""
        try:
            return json.loads(m._read_text_retry(m.CHANNELS["wp_garage"]["articles_file"]))
        except FileNotFoundError:
            return {}

    def _screen(week, errs=None, form_vals=None, notice=""):
        now = datetime.now().replace(second=0, microsecond=0)
        weeks = _g.list_weeks()
        week = week if week in weeks else _g.default_week(weeks, now)
        data = _g.build_week(week, m.load_queue(), m.load_articles(), now) if week else {"week": "", "rows": [], "summary": {"by_date": {}, "by_cat": {}, "problems": 0}}
        for r in data["rows"]:
            r["pickable"] = r["editable"] and not r["problems"]
            fv = (form_vals or {}).get(r["id"])
            r["in_val"] = f"{fv[0]}T{fv[1]}" if fv else f"{r['date']}T{r['time']}"
            r["err"] = (errs or {}).get(r["id"], "")
        return render_template("garage_batch.html", data=data, weeks=weeks, week=week, notice=notice, running=_g.RUNNER.running(),
                               now=now.strftime("%Y-%m-%d %H:%M"))

    @flask_app.route("/garage-batch")
    def garage_batch_screen():
        if not _only_garage():
            return redirect(url_for("index"))
        return _screen(request.args.get("week", ""), notice=request.args.get("notice", ""))

    @flask_app.route("/garage-batch/save", methods=["POST"])
    def garage_batch_save():
        """'변경 저장': _예약표.md 만 고친다(앱 데이터·워드프레스에는 쓰지 않음)."""
        if not _only_garage():
            return redirect(url_for("index"))
        week = request.form.get("week", "")
        if week not in _g.list_weeks():
            return redirect(url_for("garage_batch_screen"))
        now = datetime.now().replace(second=0, microsecond=0)
        data = _g.build_week(week, m.load_queue(), m.load_articles(), now)
        editable = {r["id"] for r in data["rows"] if r["editable"]}
        changes, form_vals = {}, {}
        for r in data["rows"]:
            v = (request.form.get("dt_" + r["id"]) or "").strip()
            if r["id"] in editable and v:
                d, t = v[:10], v[11:16]
                form_vals[r["id"]] = (d, t)
                changes[r["id"]] = (d, t)
        res = _g.save_schedule(week, changes, now, _g.existing_scheduled(m.load_articles(), now))
        if not res["ok"]:
            return _screen(week, errs=res["errs"], form_vals=form_vals, notice="저장하지 않았어요 — 빨간 줄을 고쳐 주세요.")
        msg = f"저장했어요 ({len(res['changed'])}편 시각 변경)." if res["changed"] else "바뀐 시각이 없어요."
        return redirect(url_for("garage_batch_screen", week=week, notice=msg))

    @flask_app.route("/garage-batch/confirm", methods=["POST"])
    def garage_batch_confirm():
        """'고른 글 일괄 예약 발행' 첫 단계: 아무것도 보내지 않고 대상 목록·제외 이유만 보여 준다."""
        if not _only_garage():
            return redirect(url_for("index"))
        week = request.form.get("week", "")
        if week not in _g.list_weeks():
            return redirect(url_for("garage_batch_screen"))
        now = datetime.now().replace(second=0, microsecond=0)
        data = _g.build_week(week, m.load_queue(), m.load_articles(), now)
        plan = _g.make_plan(week, data["rows"], request.form.getlist("pick"), now)
        token = _g.RUNNER.new_token(plan) if plan["targets"] else ""
        return render_template("garage_batch_confirm.html", plan=plan, token=token, week=week, running=_g.RUNNER.running())

    def _send_one(it):
        """기존 단건 발행 라우트(/article/<id>/publish-to-wordpress)를 최종본 화면 폼과 똑같은 내용으로 부른다."""
        c = flask_app.test_client()
        with c.session_transaction() as s:
            s["channel"] = "wp_garage"
        r = c.post(f"/article/{it['id']}/publish-to-wordpress", data={
            "publish_mode": "future", "scheduled_at": f"{it['date']}T{it['time']}",
            "category": it["category"], "tag": it["tag_text"]})
        loc = r.headers.get("Location", "")
        if r.status_code == 302 and "wp_published=" in loc:
            pid = (((_wp_articles().get(it["id"]) or {}).get("platform_post_id")) or {}).get("wordpress")
            return True, "", pid
        body = re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<style.*?</style>", "", r.get_data(as_text=True)))
        return False, f"HTTP {r.status_code} " + re.sub(r"\s+", " ", body).strip()[:250], ""

    @flask_app.route("/garage-batch/run", methods=["POST"])
    def garage_batch_run():
        """확인 창에서 '예, 예약합니다'를 눌렀을 때만. 토큰은 한 번만 쓸 수 있다."""
        if not _only_garage():
            return redirect(url_for("index"))
        ok, why = _g.RUNNER.start(request.form.get("token", ""), _send_one, lambda i: _wp_articles().get(i))
        if not ok:
            return render_template("error.html", message=why), 409
        return redirect(url_for("garage_batch_progress"))

    @flask_app.route("/garage-batch/progress")
    def garage_batch_progress():
        if not _only_garage():
            return redirect(url_for("index"))
        return render_template("garage_batch_progress.html", st=_g.RUNNER.state)
