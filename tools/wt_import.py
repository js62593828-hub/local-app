# -*- coding: utf-8 -*-
"""업무도구(화면 이름 'W 칼툴', worktools_wp) 원고 → 앱 글로 넣기. 발행·이미지 생성은 하지 않는다.

사용: py -3.14 tools/wt_import.py --week 2026-12-07 [--apply]
  기본은 미리보기. 같은 제목의 글이 앱에 있으면 건너뛴다.
캡처는 static/generated/worktools/<글 폴더>/ 로 복사해 원고의 그 자리에 넣고, 예제 파일은 같은 곳에 두고 내려받기 링크를 건다."""
import argparse
import html
import os
import re
import shutil
import sys
from datetime import date, datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import app as appmod  # noqa: E402
import wt_screen  # noqa: E402

CHANNEL = wt_screen.CHANNEL
CAPTURE_RX = re.compile(r"^\{\{CAPTURE:captures/([^|}]+)(?:\|(.*))?\}\}[ \t]*$", re.M)
EXAMPLE_RX = re.compile(r"^\{\{EXAMPLE:([^}]+)\}\}[ \t]*$", re.M)


def convert(folder):
    """(제목, 본문, 메타 글, 키워드, 카테고리, 복사할 파일 목록)"""
    src = os.path.join(wt_screen.DRAFTS, folder)
    body, meta = wt_screen.split_draft(wt_screen._read(os.path.join(src, "원고.md")))
    first, _, body = body.strip().partition("\n")
    title = re.sub(r"^제목\s*[:：]\s*", "", first).strip()
    url = f"/static/generated/worktools/{folder}"
    files = []

    def capture(m):
        files.append(os.path.join(src, "captures", m.group(1)))
        return f'<img class="seo-body-img" src="{url}/{m.group(1)}" alt="{html.escape(m.group(2) or "")}">'

    def example(m):
        files.append(os.path.join(src, m.group(1)))
        return f"[예제 파일 내려받기 ({m.group(1)})]({url}/{m.group(1)})"

    body = EXAMPLE_RX.sub(example, CAPTURE_RX.sub(capture, body)).strip()

    def field(label):
        m = re.search(r"^" + label + r"\s*[:：]\s*(.+)$", meta, re.M)
        return m.group(1).strip() if m else ""

    keyword = field("키워드").split(",")[0].strip()
    return title, body, meta.strip(), keyword, field("카테고리"), files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", help="월요일 YYYY-MM-DD (--first-date 를 주면 글마다 그 날짜의 월요일로 자동)")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", help="넣을 번호 범위 예: 16-29 (없으면 전부)")
    ap.add_argument("--first-date", help="--only 의 첫 글 예약 날짜 YYYY-MM-DD, 이후 하루에 1편")
    ap.add_argument("--time", default="05:30", help="예약 시각 HH:MM")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if not a.week and not a.first_date:
        sys.exit("--week 또는 --first-date 가 필요합니다.")
    if a.week and date.fromisoformat(a.week).weekday() != 0:
        sys.exit("--week 는 월요일이어야 합니다.")
    lo, hi = (map(int, a.only.split("-")) if a.only else (0, 99))

    client = appmod.app.test_client()
    client.get(f"/switch-channel/{CHANNEL}")
    with client.session_transaction() as sess:
        if sess.get("channel") != CHANNEL:
            sys.exit("채널이 바뀌지 않았어요 — 아무것도 넣지 않았어요.")
    cfg = appmod.CHANNELS[CHANNEL]
    if a.apply:
        for p in (cfg["queue_file"], cfg["articles_file"]):
            base, ext = os.path.splitext(p)
            dst = f"{base}.backup_before_wt_import_{date.today():%Y%m%d}{ext}"
            if os.path.exists(p) and not os.path.exists(dst):
                shutil.copy2(p, dst)

    def in_channel(fn):
        with appmod.app.test_request_context():
            appmod.session["channel"] = CHANNEL
            return fn()

    for no, folder in sorted(wt_screen.draft_folders().items()):
        if not lo <= no <= hi:
            continue
        title, body, meta, keyword, category, files = convert(folder)
        missing = [f for f in files if not os.path.isfile(f)]
        left = re.findall(r"\{\{[A-Z]+:", body)
        exists = any((q.get("plan") or {}).get("final_title") == title for q in in_channel(appmod.load_queue))
        problem = ("이미 있음" if exists else "파일 없음 %s" % missing if missing else
                   "모르는 표시 %s" % left if left else "" if title and keyword else "제목·키워드 없음")
        if problem or not a.apply:
            print(f"{no:02d} {problem or '넣을 예정'} | {keyword} | 파일 {len(files)} | {title}")
            continue
        dest = os.path.join(ROOT, "static", "generated", "worktools", folder)
        os.makedirs(dest, exist_ok=True)
        for f in files:
            shutil.copy2(f, dest)

        when = None
        if a.first_date:
            when = date.fromisoformat(a.first_date) + timedelta(days=no - lo)
        week = a.week or (when - timedelta(days=when.weekday())).isoformat()

        def add():
            queue = appmod.load_queue()
            item = appmod._make_custom_item(keyword, week, keyword, "대표",
                                            plan={"final_title": title}, planned_category=category)
            appmod._insert_custom_item(queue, item)
            appmod.save_queue(queue)
            return item["id"]

        aid = in_channel(add)
        client.post(f"/article/{aid}/paste", data={"raw_paste": f"[플랫폼:워드프레스]\n제목: {title}\n\n{body}"})
        client.post(f"/article/{aid}/save-metadata/wordpress", data={"metadata_text": meta})
        client.post(f"/article/{aid}/generate-final")
        cover_html = wt_screen._read(os.path.join(wt_screen.DRAFTS, folder, "표지칸.html")).strip()
        cm = re.search(r'src="([^"]+)"[^>]*alt="([^"]*)"', cover_html)

        def finish():
            arts = appmod.load_articles()
            ar = arts[aid]
            if cover_html and cm:
                ar["platform_final"]["wordpress"] = cover_html + ar["platform_final"]["wordpress"]
                ar["covers"]["wordpress"] = cm.group(1)
                ar["cover_alts"]["wordpress"] = html.unescape(cm.group(2))
            if when:
                ar["platform_published_at"]["wordpress"] = when.isoformat()
                ar["platform_scheduled_time"]["wordpress"] = a.time
            appmod.save_articles(arts)

        in_channel(finish)
        art = in_channel(appmod.load_articles).get(aid) or {}
        final = (art.get("platform_final") or {}).get("wordpress") or ""
        want = len(CAPTURE_RX.findall(wt_screen._read(os.path.join(wt_screen.DRAFTS, folder, "원고.md"))))
        got = final.count('class="seo-body-img"')
        h1 = bool(re.match(r"\s*(<img[^>]*>)?\s*<h1", final))
        page = client.get(f"/article/{aid}/final/wordpress").status_code
        ok = final and got == want and page == 200 and "{{" not in final and not h1 and "<h1" not in final
        print(f"{no:02d} {'성공' if ok else '확인 필요'} | 사진 {got}/{want} | 최종본 화면 {page} | {aid}")


if __name__ == "__main__":
    main()
