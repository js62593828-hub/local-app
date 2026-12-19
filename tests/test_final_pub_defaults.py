"""최종본 맨 위 날짜·주소 칸 기본값(N살림노트·N데스크피커, 12/19) 시험 — 임시 폴더의 가짜 데이터만 씀(앱 데이터·인터넷 안 씀).
실행: python tests/test_final_pub_defaults.py"""
import os, sys, re, json, hashlib, tempfile, shutil, unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import requests


def _blocked(*a, **k):
    raise RuntimeError("인터넷 호출 금지(시험)")


requests.get = requests.post = requests.request = _blocked
requests.Session.request = _blocked
import app  # noqa: E402

PLAT = {"naver_tips": "naver", "radar_naver": "naver", "wp_tips": "wordpress", "longterm_wp": "wordpress", "econ_naver": "naver"}


def _copy_source(html):
    i = html.find('<div id="copy-source">')
    j = i + len('<div id="copy-source">')
    depth = 1
    for m in re.finditer(r"<div\b|</div>", html[j:]):
        depth += -1 if m.group(0) == "</div>" else 1
        if depth == 0:
            return html[j:j + m.start()]
    return html[j:]


def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _box(html, name):
    m = re.search(r'name="%s"[^>]*?value="([^"]*)"' % name, html)
    return m.group(1) if m else None


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.patches = []
        for ch, plat in PLAT.items():
            q = [
                {"id": "A1", "keyword": "빈글", "week": "2026-12-21", "plan": {"publish_date": "2026-12-21"}},
                {"id": "A2", "keyword": "저장글", "week": "2026-12-21", "plan": {"publish_date": "2026-12-22"}},
                {"id": "A3", "keyword": "날짜모름", "week": "2026-12-21"},
            ]
            fin = {plat: "<p>본문 문단</p>"}
            arts = {
                "A1": {"platform_final": fin},
                "A2": {"platform_final": fin, "platform_published_at": {plat: "2026-12-23"},
                       "platform_published_url": {plat: "https://blog.naver.com/someone/224000000001"}},
                "A3": {"platform_final": fin},
            }
            qf, af = os.path.join(self.tmp, f"q_{ch}.json"), os.path.join(self.tmp, f"a_{ch}.json")
            for path, obj in ((qf, q), (af, arts)):
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(obj, f, ensure_ascii=False)
            p = mock.patch.dict(app.CHANNELS[ch], {"queue_file": qf, "articles_file": af})
            p.start()
            self.patches.append(p)
        self.c = app.app.test_client()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def get(self, ch, aid, no_defaults=False):
        with self.c.session_transaction() as s:
            s["channel"] = ch
        if no_defaults:  # 고치기 전과 같은 화면(기본값 없음)
            with mock.patch.object(app, "_final_pub_defaults", lambda *a, **k: None):
                r = self.c.get(f"/article/{aid}/final/{PLAT[ch]}")
        else:
            r = self.c.get(f"/article/{aid}/final/{PLAT[ch]}")
        self.assertEqual(r.status_code, 200)
        return r.get_data(as_text=True)

    # (가) 저장 안 된 글: 발행 예정일·채널 주소가 칸에 들어감
    def test_naver_tips_unsaved_filled(self):
        h = self.get("naver_tips", "A1")
        self.assertEqual(_box(h, "published_date"), "2026-12-21")
        self.assertEqual(_box(h, "published_url"), "https://blog.naver.com/beafather/")
        self.assertIn('id="pub-url-default"', h)

    def test_radar_unsaved_filled(self):
        h = self.get("radar_naver", "A1")
        self.assertEqual(_box(h, "published_date"), "2026-12-21")
        self.assertEqual(_box(h, "published_url"), "https://blog.naver.com/guardradar/")
        self.assertIn("🕒 발행 12/21(월)", h)  # 카드와 같은 날짜

    # (나) 저장된 글: 저장값 그대로, 고치기 전 화면과 같음
    def test_saved_kept_same_as_before(self):
        for ch in ("naver_tips", "radar_naver"):
            h = self.get(ch, "A2")
            self.assertEqual(_box(h, "published_date"), "2026-12-23")
            self.assertEqual(_box(h, "published_url"), "https://blog.naver.com/someone/224000000001")
            self.assertNotIn("pub-url-default", h)
            self.assertEqual(h, self.get(ch, "A2", no_defaults=True))

    def test_unknown_date_left_empty(self):
        for ch in ("naver_tips", "radar_naver"):
            h = self.get(ch, "A3")
            self.assertEqual(_box(h, "published_date"), "")
            self.assertTrue(_box(h, "published_url").endswith("/"))

    # 다른 채널: HTML 전후 완전히 같음
    def test_other_channels_identical(self):
        for ch in ("wp_tips", "longterm_wp", "econ_naver"):
            self.assertIsNone(app._final_pub_defaults({}, {"plan": {"publish_date": "2026-12-21"}}, ch, PLAT[ch]))
            for aid in ("A1", "A2"):
                h = self.get(ch, aid)
                self.assertNotIn("pub-url-default", h)
                self.assertEqual(h, self.get(ch, aid, no_defaults=True))

    def test_wordpress_platform_of_naver_channel_none(self):
        self.assertIsNone(app._final_pub_defaults({}, {}, "naver_tips", "wordpress"))

    # 복사되는 본문(#copy-source) 전후 같음
    def test_copy_source_unchanged(self):
        for ch in ("naver_tips", "radar_naver"):
            for aid in ("A1", "A2", "A3"):
                a, b = self.get(ch, aid), self.get(ch, aid, no_defaults=True)
                self.assertEqual(_copy_source(a), _copy_source(b))
                self.assertNotIn("blog.naver.com/beafather/", _copy_source(a))
                self.assertNotIn("blog.naver.com/guardradar/", _copy_source(a))

    # 화면을 연 것만으로 데이터 파일이 바뀌지 않음
    def test_view_does_not_write(self):
        files = sorted(os.listdir(self.tmp))
        before = {f: _sha(os.path.join(self.tmp, f)) for f in files}
        for ch in ("naver_tips", "radar_naver"):
            for aid in ("A1", "A2", "A3"):
                self.get(ch, aid)
        after = {f: _sha(os.path.join(self.tmp, f)) for f in sorted(os.listdir(self.tmp))}
        self.assertEqual(before, after)

    # 저장: 저장 동작은 그대로(사용자 결정 — 블로그 첫 화면 주소 + 날짜 = 예약 표시), 글 번호 붙이면 그 주소
    def _save(self, ch, aid, date, url):
        with self.c.session_transaction() as s:
            s["channel"] = ch
        self.c.post(f"/article/{aid}/set-published-date/naver", data={"published_date": date, "published_url": url})
        with open(os.path.join(self.tmp, f"a_{ch}.json"), encoding="utf-8") as f:
            arts = json.load(f)
        return arts[aid]["platform_published_at"]["naver"], arts[aid]["platform_published_url"]["naver"]

    def test_save_blog_home_kept_as_before(self):
        self.assertEqual(self._save("naver_tips", "A1", "2026-12-21", "https://blog.naver.com/beafather/"),
                         ("2026-12-21", "https://blog.naver.com/beafather/"))
        self.assertEqual(self._save("radar_naver", "A1", "2026-12-21", "https://blog.naver.com/guardradar/"),
                         ("2026-12-21", "https://blog.naver.com/guardradar"))

    def test_save_with_post_number(self):
        self.assertEqual(self._save("naver_tips", "A1", "2026-12-21", "https://blog.naver.com/beafather/224111111111"),
                         ("2026-12-21", "https://blog.naver.com/beafather/224111111111"))
        self.assertEqual(self._save("radar_naver", "A1", "2026-12-21", "https://blog.naver.com/guardradar/224222222222"),
                         ("2026-12-21", "https://blog.naver.com/guardradar/224222222222"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
