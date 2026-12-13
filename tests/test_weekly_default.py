"""주간 승인 기본 주차(naver_tips·radar_naver = 다음 주)와 최종본 [🏠 대시보드] 버튼.
데이터 파일은 읽지도 쓰지도 않게 대기열·글을 가짜로 바꿔 끼우고, 저장 함수·네트워크는 막는다."""
import os
import re
import socket
import sys
import tempfile
import unittest
from datetime import datetime
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

import app  # noqa: E402

NEXT = ["naver_tips", "radar_naver"]
OTHERS = [c for c, v in app.CHANNELS.items() if not v.get("hidden") and c not in NEXT]
SUNDAY, MONDAY, NEXT_SUNDAY = "2026-12-13", "2026-12-14", "2026-12-20"


def _no(*a, **k):
    raise AssertionError("시험 중 저장·네트워크 호출")


class Base(unittest.TestCase):
    def setUp(self):
        app.app.testing = True
        for target, name in ((app, "save_queue"), (app, "save_articles"), (app, "_save_data_guarded"), (socket.socket, "connect")):
            self.patch(target, name, _no)

    def patch(self, target, name, value):
        p = mock.patch.object(target, name, value)
        p.start()
        self.addCleanup(p.stop)

    def today(self, day):
        fixed = datetime.strptime(day, "%Y-%m-%d").replace(hour=12)

        class Fixed(datetime):
            @classmethod
            def now(cls, tz=None):
                return fixed

        self.patch(app.engine, "datetime", Fixed)

    def client(self, channel):
        c = app.app.test_client()
        c.get("/switch-channel/" + channel)
        return c


class DefaultWeek(Base):
    def setUp(self):
        super().setUp()
        self.patch(app, "load_queue", lambda *a, **k: [])

    def shown(self, channel, url="/"):
        html = self.client(channel).get(url).get_data(as_text=True)
        return re.search(r'<span class="week-label">(\S+) 주차</span>', html).group(1)

    def test_next_week_channels(self):
        for day, want in ((SUNDAY, "2026-12-14"), (MONDAY, "2026-12-21"), (NEXT_SUNDAY, "2026-12-21")):
            self.today(day)
            for ch in NEXT:
                self.assertEqual(self.shown(ch), want, (ch, day))

    def test_other_channels_this_week(self):
        for day, want in ((SUNDAY, "2026-12-07"), (MONDAY, "2026-12-14")):
            self.today(day)
            for ch in OTHERS:
                self.assertEqual(self.shown(ch), want, (ch, day))

    def test_given_week_wins(self):
        self.today(SUNDAY)
        for ch in NEXT + OTHERS:
            self.assertEqual(self.shown(ch, "/?week=2026-11-30"), "2026-11-30", ch)


class BoardButton(Base):
    def final(self, channel, week):
        platform = "wordpress" if channel in ("longterm_wp", "wp_tips", "wp_garage", "shop_wp", "worktools_wp") else "naver"
        item = {"id": "t_1", "week": week, "keyword": "시험", "approved": True, "cluster_seed": "시험", "cluster_role": "대표"}
        self.patch(app, "load_queue", lambda *a, **k: [item])
        self.patch(app, "load_articles", lambda *a, **k: {"t_1": {"platform_final": {platform: "<p>본문</p>"}}})
        self.patch(app, "_radar_desk_context", lambda *a, **k: None)
        r = self.client(channel).get(f"/article/t_1/final/{platform}")
        self.assertEqual(r.status_code, 200, channel)
        return r.get_data(as_text=True)

    def test_link_is_article_week(self):
        for ch in NEXT:
            html = self.final(ch, "2026-11-23")
            m = re.search(r'</span> <a class="pub-save-btn" id="board-link" href="([^"]*)"[^>]*>🏠 대시보드</a>', html)
            self.assertEqual(m.group(1), "/?week=2026-11-23", ch)
            self.assertNotIn("🏠 대시보드", html[html.index('<div id="copy-source">'):html.index("<script", html.index('<div id="copy-source">'))])

    def test_unknown_week_goes_to_root(self):
        for ch in NEXT:
            self.assertIn('id="board-link" href="/"', self.final(ch, ""), ch)

    def test_no_button_elsewhere(self):
        for ch in OTHERS:
            self.assertNotIn("🏠 대시보드", self.final(ch, "2026-11-23"), ch)


class EditBackLink(Base):
    def edit(self, channel, week):
        item = {"id": "t_1", "week": week, "keyword": "시험", "approved": True, "cluster_seed": "시험", "cluster_role": "대표"}
        self.patch(app, "load_queue", lambda *a, **k: [item])
        self.patch(app, "load_articles", lambda *a, **k: {})
        self.patch(app, "_radar_desk_context", lambda *a, **k: None)
        r = self.client(channel).get("/article/t_1/edit")
        self.assertEqual(r.status_code, 200, channel)
        return re.search(r'<a class="back" href="([^"]*)">← 대시보드로 돌아가기</a>', r.get_data(as_text=True)).group(1)

    def test_next_week_channels_go_to_article_week(self):
        for ch in NEXT:
            self.assertEqual(self.edit(ch, "2026-11-23"), "/?week=2026-11-23", ch)
            self.assertEqual(self.edit(ch, ""), "/", ch)

    def test_other_channels_unchanged(self):
        for ch in OTHERS:
            self.assertEqual(self.edit(ch, "2026-11-23"), "/", ch)


class KeepViewedWeek(Base):
    """버튼을 누른 뒤에도 보고 있던 주로 돌아온다(두 채널만)."""

    def setUp(self):
        super().setUp()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.patch(app, "SHOP_POSTS_EXPORT_PATH", os.path.join(tmp.name, "shop.md"))
        self.patch(app, "_public_posts", lambda *a, **k: [])
        self.patch(app, "_export_tips_posts", lambda *a, **k: 0)
        self.patch(app, "_export_blog_posts", lambda *a, **k: {})

    def export(self, channel, referrer):
        headers = {"Referer": referrer} if referrer else {}
        return self.client(channel).post("/export-shop-posts", headers=headers).headers["Location"]

    def test_export_redirect(self):
        ref = "http://localhost/?week=2026-11-30"
        self.assertIn("week=2026-11-30", self.export("naver_tips", ref))
        self.assertNotIn("week=", self.export("naver_tips", "http://localhost/"))
        self.assertNotIn("week=", self.export("naver_tips", None))
        self.assertNotIn("week=", self.export("wp_tips", ref))

    def test_url_check_screens(self):
        ref = {"Referer": "http://localhost/?week=2026-11-30"}
        self.patch(app.salim_urlfill, "fetch_rss", lambda *a, **k: None)
        self.patch(app, "_fetch_radar_rss", lambda *a, **k: None)
        self.patch(app, "_fetch_naver_rss", lambda *a, **k: None)
        for ch, url in (("naver_tips", "/salim-url-check"), ("radar_naver", "/radar-url-autofill"), ("naver_tips", "/naver-url-autofill")):
            html = self.client(ch).post(url, headers=ref).get_data(as_text=True)
            self.assertIn('href="/?week=2026-11-30"', html, url)
        html = self.client("shop_naver").post("/naver-url-autofill", headers=ref).get_data(as_text=True)
        self.assertNotIn("week=2026-11-30", html)
        # 저장 단계: 폼 주소에 붙여 온 week 를 이어받는다
        for ch, url in (("naver_tips", "/salim-url-save"), ("radar_naver", "/radar-url-autofill/apply")):
            html = self.client(ch).post(url + "?week=2026-11-30").get_data(as_text=True)
            self.assertIn('href="/?week=2026-11-30"', html, url)

    def test_save_form_carries_week(self):
        row = {"result": "채움", "id": "a", "found": "https://blog.naver.com/x/1"}
        with app.app.test_request_context("/"):
            for name, path in (("salim_url_autofill.html", "/salim-url-save"), ("radar_url_autofill.html", "/radar-url-autofill/apply")):
                for back, action in (("/?week=2026-11-30", path + "?week=2026-11-30"), ("/", path), ("/status", path)):
                    html = app.render_template(name, rss_failed=False, rows=[row], saved=None, back_url=back)
                    self.assertIn(f'action="{action}"', html, (name, back))


if __name__ == "__main__":
    unittest.main()
