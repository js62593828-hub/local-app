"""대시보드 N살림노트 순서: 발행 날짜 → 그날 발행 시각(최종본 정보 줄과 같은 값) 시험 (12/19) — 가짜 데이터만(앱 데이터·인터넷 안 씀).
실행: python tests/test_salim_dashboard_order.py"""
import os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import app as A  # noqa: E402
import salim_upload  # noqa: E402

# 가짜 원고작업지시 표: 12/21 하루 4편(옛 시각 07:00·12:00·16:00·20:00), 12/14 하루 3편(옛 시각)
BY_KW = {("12/21", "가"): "07:00", ("12/21", "나"): "12:00", ("12/21", "다"): "16:00", ("12/21", "라"): "20:00",
         ("12/14", "x"): "07:00", ("12/14", "y"): "12:00", ("12/14", "z"): "20:00"}
BY_DAY = {"12/21": ["07:00", "12:00", "16:00", "20:00"], "12/14": ["07:00", "12:00", "20:00"]}


def _it(kw, date, seed=None):
    return {"id": kw, "keyword": kw, "cluster_seed": seed, "plan": {"publish_date": date} if date else {}}


class T(unittest.TestCase):
    def setUp(self):
        self._orig = salim_upload.load_time_table
        salim_upload.load_time_table = lambda *a, **k: (BY_KW, BY_DAY)

    def tearDown(self):
        salim_upload.load_time_table = self._orig

    def _order(self, items, arts=None):
        return [e["keyword"] for s in A._salim_sections(A._sort_by_publish_date(items, arts or {}), arts or {}) for e in s["entries"]]

    def test_same_day_four_mixed(self):
        # 같은 날 4편이 섞여 들어와도 07·11·15·19 순(카드 시각과 같은 값)
        items = [_it("라", "2026-12-21"), _it("가", "2026-12-21"), _it("다", "2026-12-21"), _it("나", "2026-12-21")]
        self.assertEqual(self._order(items), ["가", "나", "다", "라"])
        self.assertEqual([salim_upload.publish_slot(i, {}, (BY_KW, BY_DAY))["hm"] for i in items], ["19:00", "07:00", "15:00", "11:00"])

    def test_old_week_and_tail(self):
        # 옛 시각 주도 그 주 시각 순, 시각 없는 글은 그날 맨 뒤, 날짜 없는 글은 맨 뒤, 묶음은 가장 이른 글 자리
        items = [_it("예비", ""), _it("z", "2026-12-14"), _it("시각없음", "2026-12-14"), _it("y", "2026-12-14", seed="S"),
                 _it("x", "2026-12-14"), _it("가", "2026-12-21", seed="S")]
        self.assertEqual(self._order(items), ["x", "y", "가", "z", "시각없음", "예비"])

    def test_undated_leaves_cluster(self):
        # 날짜 없는 글은 같은 묶음이어도 맨 뒤(예비끼리는 다시 묶음)
        items = [_it("x", "2026-12-14", seed="S"), _it("예비1", "", seed="S"), _it("y", "2026-12-14"), _it("예비2", "", seed="S")]
        secs = A._salim_sections(A._sort_by_publish_date(items, {}), {})
        self.assertEqual([[e["keyword"] for e in s["entries"]] for s in secs], [["x"], ["y"], ["예비1", "예비2"]])

    def test_scheduled_time_fallback(self):
        # 표에 없으면 글 데이터 예약 시각("7:00"도 두 자리로 맞춰 비교)
        items = [_it("q", "2026-12-22"), _it("p", "2026-12-22")]
        arts = {"q": {"platform_scheduled_time": {"naver": "13:00"}}, "p": {"platform_scheduled_time": {"naver": "7:00"}}}
        self.assertEqual(self._order(items, arts), ["p", "q"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
