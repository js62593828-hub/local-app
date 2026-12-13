"""소제목 앞 빈 줄 2개(N살림노트·N데스크피커) 시험 — 파일·인터넷을 쓰지 않음. 실행: python tests/test_heading_gap.py"""
import os, re, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import radar_screen as R
import shop_formatter as S

GAP = S.NAVER_GAP
H2 = re.compile(S.NAVER_HEADING_START)
H3 = re.compile(r'<p style="text-align:(?:left|center);"><strong style="color:#22262B; font-size:34px;')

RAW = """첫 문단이에요. 두 번째 문장이에요.

## 첫 소제목

본문이에요. 문장이 하나 더 있어요.

## 상품 소제목
가격: 1만 원
링크: https://naver.me/abc

상품 설명이에요. {{SHOP:키워드|문구}}

## 자주 묻는 질문

Q: 질문인가요?
A: 네, 답이에요.
"""


def gaps_before(html, rx):
    out = []
    for m in rx.finditer(html):
        before, n = html[: m.start()], 0
        while before.endswith(GAP):
            before, n = before[: -len(GAP)], n + 1
        out.append(n)
    return out


def build(double, **kw):
    args = dict(title="제목", cover_img_tag="<img>", raw=RAW, platform="naver", disclosure=False, strip_link_placeholders=True,
                related_posts=[{"title": "글", "url": "https://blog.naver.com/x/1"}])
    args.update(kw)
    return S.build_shop_html(double_heading_gap=double, **args)


def radar_final(mode, align):
    subs = R.radar_sub_html("제품 하나")
    raw = "도입이에요.\n\n## 첫 소제목\n\n{{RDSUB:0}}\n\n설명이에요. 문장이 더 있어요.\n\n{{RDSUB:1}}\n\n설명이에요.\n\n## 다음 소제목\n\n본문이에요. 링크 이야기예요."
    html = build(False, raw=raw, related_posts=None, cover_img_tag="")
    html = re.sub(r"<p[^>]*>\{\{RDSUB:\d\}\}</p>", lambda m: subs, html)
    return R.finish_final(html, mode, align)


class HeadingGapTest(unittest.TestCase):
    def test_salim_two_gaps_after_sweep(self):
        html = build(True)  # strip_link_placeholders=True 라서 빈 줄 정리를 지난 뒤의 결과
        self.assertEqual(gaps_before(html, H2), [2, 2, 2, 2])  # 일반·상품·FAQ·같이 보면 좋은 글
        self.assertNotIn(GAP * 3, html)

    def test_salim_blocks_path(self):
        html = build(True, salim_blocks=["<p>블록</p>" + GAP])
        self.assertEqual(gaps_before(html, H2), [2, 2, 2, 2])

    def test_only_heading_gaps_change(self):
        a, b = build(False), build(True)
        self.assertEqual(gaps_before(a, H2), [1, 1, 1, 1])
        self.assertEqual(a.replace(GAP, ""), b.replace(GAP, ""))
        self.assertEqual(b.count(GAP) - a.count(GAP), 4)

    def test_default_unchanged(self):
        """다른 채널(shop_naver 등)은 인자를 안 주므로 예전 그대로. 워드프레스는 인자를 줘도 그대로."""
        self.assertEqual(gaps_before(S.build_shop_html(title="제목", cover_img_tag="<img>", raw=RAW, platform="naver"), H2), [1, 1, 1])
        self.assertEqual(build(True, platform="wordpress"), build(False, platform="wordpress"))

    def test_no_gap_at_very_start(self):
        html = build(True, raw="## 처음\n\n본문\n\n## 둘째\n\n본문", cover_img_tag="", related_posts=None)
        self.assertEqual(gaps_before(html, H2), [0, 2])

    def test_radar_all_modes(self):
        for mode in ("paragraph", "sentence", "two_sentences", "off"):
            for align in ("justify", "center"):
                with self.subTest(mode=mode, align=align):
                    html = radar_final(mode, align)
                    self.assertEqual(gaps_before(html, H2), [2, 2])
                    self.assertEqual(gaps_before(html, H3), [1, 2])  # ## 바로 다음 ### 는 1개
                    self.assertNotIn(GAP * 3, html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
