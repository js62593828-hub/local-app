"""N살림노트 최종본 번호 목록·필수 표기 그림(12/13) 시험 — 앱 데이터·인터넷을 쓰지 않음. 실행: python tests/test_salim_final_fix.py"""
import os, sys, tempfile, shutil, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import shop_formatter as S
import salim_upload as U

RAW = """도입 문단이에요.

## 세 숫자

1. 문 두께

두께 설명이에요.

2. 문 위 틈

틈 설명이에요.

3. 무게

무게 설명이에요.

## 상품
링크: https://naver.me/abc

상품 설명이에요.
"""


def build(salim):
    return S.build_shop_html("제목", "", RAW, platform="naver", disclosure=True, strip_link_placeholders=True,
                             double_heading_gap=salim, salim_final=salim)


class T(unittest.TestCase):
    def test_numbers_kept_for_salim(self):
        h = build(True)
        for t in ("1. 문 두께", "2. 문 위 틈", "3. 무게"):
            self.assertIn(t, h)

    def test_other_channels_unchanged(self):
        h = build(False)
        self.assertEqual(h.count("1. "), 3)
        self.assertIn("이 포스팅은 네이버 쇼핑커넥트", h)
        self.assertNotIn("{{SMD", h)

    def test_disclosure_token(self):
        h = build(True)
        self.assertIn(S.SALIM_DISCLOSURE_TOKEN, h)
        self.assertNotIn("이 포스팅은", h)

    def test_screen_shows_half_size(self):
        d = tempfile.mkdtemp(dir=os.path.join(ROOT, "static"))
        try:
            os.makedirs(os.path.join(d, U.UPLOAD_DIR))
            shutil.copyfile(U.DISCLOSURE_IMG_50, os.path.join(d, U.UPLOAD_DIR, "02_대가성표기.png"))
            out = U.screen_html(U._mark("02_대가성표기.png"), os.path.relpath(d, ROOT))
            self.assertIn('width="338" height="56"', out)
            self.assertIn("width:338px", out)
        finally:
            shutil.rmtree(d)


if __name__ == "__main__":
    unittest.main()
