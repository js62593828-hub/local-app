# -*- coding: utf-8 -*-
"""N살림노트 하단 '같이 보면 좋은 글' 주소만 한 줄씩(12/15) — 다른 채널은 예전 모양 그대로인지."""
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import shop_formatter as sf  # noqa: E402

GAP = sf.NAVER_GAP
C = '<p style="text-align:center;">'


class SalimRelatedUrls(unittest.TestCase):
    def test_url_shapes(self):
        want = "https://blog.naver.com/beafather/224514336478"
        for u in (
            want,
            "http://blog.naver.com/beafather/224514336478",
            "https://m.blog.naver.com/beafather/224514336478?referrerCode=0",
            "https://blog.naver.com/PostView.naver?blogId=beafather&logNo=224514336478",
            "https://m.blog.naver.com/PostView.naver?logNo=224514336478&blogId=beafather",
            "https://blog.naver.com/beafatherhttps://blog.naver.com/beafather/224514336478",
        ):
            self.assertEqual(sf.salim_post_url(u), want, u)
        for u in ("", "https://blog.naver.com/beafather", "https://blog.naver.com/guardradar/224514336478",
                  "https://blog.naver.com/PostView.naver?blogId=other&logNo=1"):
            self.assertEqual(sf.salim_post_url(u), "", u)

    def test_block_shape(self):
        posts = [{"title": "가", "url": "https://m.blog.naver.com/beafather/1"},
                 {"title": "없음", "url": "https://blog.naver.com/beafather"},
                 {"title": "나", "url": "https://blog.naver.com/beafather/2"}]
        out = sf._related_section_urls_html(posts)
        self.assertTrue(out.startswith(sf._naver_heading_html("같이 보면 좋은 글")))
        tail = out[len(sf._naver_heading_html("같이 보면 좋은 글")):]
        self.assertEqual(tail, f"{C}https://blog.naver.com/beafather/1</p>{GAP}{C}https://blog.naver.com/beafather/2</p>{GAP}")
        self.assertNotIn("<a ", out)
        self.assertEqual(sf._related_section_urls_html([{"title": "x", "url": "https://blog.naver.com/beafather"}]), "")
        self.assertEqual(sf._related_section_urls_html([]), "")

    def test_sweep_keeps_gaps(self):
        block = sf._related_section_urls_html([{"title": "a", "url": "https://blog.naver.com/beafather/1"},
                                               {"title": "b", "url": "https://blog.naver.com/beafather/2"}])
        swept = sf._sweep_link_placeholders_naver("<p>본문 링크: x</p>" + block + "<p>끝</p>")
        self.assertIn(f"{C}https://blog.naver.com/beafather/1</p>{GAP}{C}https://blog.naver.com/beafather/2</p>{GAP}", swept)

    def test_only_salim_uses_urls(self):
        raw = "도입 문단입니다.\n\n## 소제목\n본문입니다."
        posts = [{"title": "제목A", "url": "https://blog.naver.com/beafather/9"}]
        old = sf.build_shop_html(title="t", cover_img_tag="", raw=raw, platform="naver", related_posts=posts, disclosure=False)
        new = sf.build_shop_html(title="t", cover_img_tag="", raw=raw, platform="naver", related_posts=posts, disclosure=False,
                                 salim_final=True)
        self.assertIn('👉 <a href="https://blog.naver.com/beafather/9" target="_blank">제목A</a>', old)
        self.assertIn(f"{C}https://blog.naver.com/beafather/9</p>", new)
        self.assertNotIn("제목A", new)


if __name__ == "__main__":
    unittest.main()
