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
from datetime import date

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
    ap.add_argument("--week", required=True, help="월요일 YYYY-MM-DD")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if date.fromisoformat(a.week).weekday() != 0:
        sys.exit("--week 는 월요일이어야 합니다.")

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

        def add():
            queue = appmod.load_queue()
            item = appmod._make_custom_item(keyword, a.week, keyword, "대표",
                                            plan={"final_title": title}, planned_category=category)
            appmod._insert_custom_item(queue, item)
            appmod.save_queue(queue)
            return item["id"]

        aid = in_channel(add)
        client.post(f"/article/{aid}/paste", data={"raw_paste": f"[플랫폼:워드프레스]\n제목: {title}\n\n{body}"})
        client.post(f"/article/{aid}/save-metadata/wordpress", data={"metadata_text": meta})
        client.post(f"/article/{aid}/generate-final")
        art = in_channel(appmod.load_articles).get(aid) or {}
        final = (art.get("platform_final") or {}).get("wordpress") or ""
        want = len(CAPTURE_RX.findall(wt_screen._read(os.path.join(wt_screen.DRAFTS, folder, "원고.md"))))
        got = final.count('class="seo-body-img"')
        page = client.get(f"/article/{aid}/final/wordpress").status_code
        ok = final and got == want and page == 200 and "{{" not in final
        print(f"{no:02d} {'성공' if ok else '확인 필요'} | 사진 {got}/{want} | 최종본 화면 {page} | {aid}")


if __name__ == "__main__":
    main()
