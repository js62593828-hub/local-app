# -*- coding: utf-8 -*-
"""업무도구(worktools_wp) 전용 '원고 목록·규칙' 화면. 읽기 전용 — 어떤 파일도 쓰지 않고 발행도 하지 않는다."""
import os
import re

from markupsafe import Markup, escape

CHANNEL = "worktools_wp"
ROOT = os.path.dirname(os.path.abspath(__file__))
DRAFTS = os.path.join(ROOT, "pipeline", "worktools_drafts", "승인전")
DOCS = os.path.join(ROOT, "docs", "업무도구")
RULE_DOCS = {"guide": ("기획지침", "기획지침_업무도구_자동.md"), "plan": ("기획표 (승인 전 30편)", "기획표_승인전_30편.md")}


def _read(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return f.read()
    except OSError:
        return ""


def draft_folders():
    """{번호: 폴더 이름} — 원고.md 가 있는 'NN_이름' 폴더만."""
    if not os.path.isdir(DRAFTS):
        return {}
    return {int(n[:2]): n for n in sorted(os.listdir(DRAFTS))
            if re.match(r"\d\d_", n) and os.path.isfile(os.path.join(DRAFTS, n, "원고.md"))}


def plan_rows():
    """기획표의 '한눈에' 표 + 원고 유무."""
    folders = draft_folders()
    rows = []
    for line in _read(os.path.join(DOCS, RULE_DOCS["plan"][1])).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0].isdigit():
            no = int(cells[0])
            rows.append({"no": no, "category": cells[1], "title": cells[2], "shape": cells[4], "folder": folders.get(no)})
    return rows


def split_draft(md):
    blocks = re.findall(r"^```[^\n]*\n(.*?)^```", md, flags=re.MULTILINE | re.DOTALL)
    return (blocks[0] if blocks else md), (blocks[1] if len(blocks) > 1 else "")


def body_html(body, folder):
    """원고 본문 미리보기(제목·소제목·캡처 그림만 모양을 바꾸고 나머지는 글자 그대로)."""
    out = []
    for line in body.splitlines():
        s = line.strip()
        cap = re.match(r"\{\{CAPTURE:captures/([^|}]+)(?:\|([^}]*))?\}\}", s)
        if cap:
            out.append(Markup('<figure><img src="/wt-drafts/{}/img/{}" alt="{}"><figcaption>{}</figcaption></figure>').format(
                folder, cap.group(1), cap.group(2) or "", cap.group(2) or ""))
        elif s.startswith("제목:"):
            out.append(Markup("<h1>{}</h1>").format(s[3:].strip()))
        elif s.startswith("#"):
            out.append(Markup("<h2>{}</h2>").format(s.lstrip("# ")))
        elif s:
            out.append(Markup("<p>{}</p>").format(s))
    return Markup("\n").join(out) if out else escape("")


def register_routes(flask_app, m):
    from flask import abort, redirect, render_template, send_from_directory, url_for

    def _only():
        return m.get_active_channel_id() == CHANNEL

    @flask_app.route("/wt-drafts")
    def wt_drafts():
        if not _only():
            return redirect(url_for("index"))
        cats = m.CHANNELS[CHANNEL]["categories"]
        rows = plan_rows()
        groups = [(c, [r for r in rows if r["category"] == c]) for c in cats]
        return render_template("wt_drafts.html", view="list", groups=groups, docs=RULE_DOCS, total=len(rows),
                               written=sum(1 for r in rows if r["folder"]))

    @flask_app.route("/wt-drafts/<folder>")
    def wt_draft(folder):
        if not _only():
            return redirect(url_for("index"))
        if folder not in draft_folders().values():
            abort(404)
        body, meta = split_draft(_read(os.path.join(DRAFTS, folder, "원고.md")))
        return render_template("wt_drafts.html", view="draft", folder=folder, html=body_html(body, folder), meta=meta)

    @flask_app.route("/wt-drafts/<folder>/img/<name>")
    def wt_draft_image(folder, name):
        if not _only() or folder not in draft_folders().values():
            abort(404)
        return send_from_directory(os.path.join(DRAFTS, folder, "captures"), name)

    @flask_app.route("/wt-docs/<key>")
    def wt_doc(key):
        if not _only():
            return redirect(url_for("index"))
        if key not in RULE_DOCS:
            abort(404)
        label, name = RULE_DOCS[key]
        return render_template("wt_drafts.html", view="doc", title=label, text=_read(os.path.join(DOCS, name)))
