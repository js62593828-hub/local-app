"""N살림노트 표지 사진 밝고 따뜻하게(12/19) 시험 — API·앱 데이터를 쓰지 않음. 실행: python tests/test_salim_cover_warm.py"""
import os, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from PIL import Image
import image_gen as G

SCENE = "비 오는 밤, 어두운 창가에 젖은 수건이 매달려 있고 창밖은 노을."


def cover_prompt(channel, **kw):
    rec = []
    old = (G.USE_MOCK, G._call_gpt_image, getattr(G._output_dir_local, "path", None))
    G.USE_MOCK = False
    G._call_gpt_image = lambda p, q=None: (rec.append(p), Image.new("RGB", (64, 36)))[1]
    G._output_dir_local.path = tempfile.mkdtemp()
    try:
        G.generate_cover_backgrounds("결로", 1, "t", channel=channel, **kw)
    finally:
        G.USE_MOCK, G._call_gpt_image, G._output_dir_local.path = old
    return rec[0]


class T(unittest.TestCase):
    def test_salim_cover_is_warm(self):
        p = cover_prompt("naver_tips", scene_from_alt=True, scene_alt=SCENE)
        self.assertIn(G.SALIM_WARM_COVER_STYLE, p)
        self.assertIn("bright daytime even if the description mentions night or rain", p)
        self.assertIn("Avoid: night, dusk, sunset", p)
        self.assertNotIn("directional light", p)
        self.assertNotIn("slightly darker", p)
        self.assertIn(SCENE, p)  # 메모 장면 문장은 그대로

    def test_other_channels_unchanged(self):
        for ch, kw in [
            ("wp_tips", dict(scene_from_alt=True, scene_alt=SCENE, cover_layout="A_BAND")),
            ("wp_garage", dict(scene_from_alt=True, scene_alt=SCENE, cover_layout="A_BAND")),
            ("longterm_wp", dict(memo_cover_scene=SCENE, lt_cover=True)),
            ("shop_naver", dict(situational_only=True, memo_cover_scene=SCENE)),
        ]:
            p = cover_prompt(ch, **kw)
            self.assertEqual(p, cover_prompt("", **kw), ch)  # channel 을 안 줬을 때(예전 호출)와 같음
            self.assertNotIn("Bright, warm and cozy", p, ch)

    def test_compact_defaults_unchanged(self):
        a = G._compact_prompt(SCENE, "결로", "cover", layout_en="L")
        self.assertIn(G._CP_COVER_STYLE, a)
        self.assertFalse(a.endswith("\n"))
        b = G._compact_prompt(SCENE, "결로", "body")
        self.assertIn(G._CP_BODY_STYLE, b)
        self.assertNotIn("Avoid:", a + b)

    def test_generate_assets_passes_channel(self):
        seen = {}
        orig = G.generate_cover_backgrounds
        G.generate_cover_backgrounds = lambda *a, **k: (seen.update(k), [])[1]
        try:
            try:
                G.generate_assets(keyword="결로", headings=[], platform_titles={"naver": "제목"}, article_id="t",
                                  body_image_count=0, channel="naver_tips", scene_from_alt=True, cover_scene=SCENE)
            except Exception:  # noqa: BLE001 — 배경 없이 합성하다 실패해도 넘긴 값만 봄
                pass
        finally:
            G.generate_cover_backgrounds = orig
        self.assertEqual(seen.get("channel"), "naver_tips")


if __name__ == "__main__":
    unittest.main()
