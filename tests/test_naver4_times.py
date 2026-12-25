"""N살림노트·N데스크피커 기본 발행 시각 07:00·11:00·15:00·19:00 (2026-12-21 주부터, 12/19) 시험 — 가짜 데이터만(앱 데이터·인터넷 안 씀).
실행: python tests/test_naver4_times.py"""
import os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import naver_publish_times as npt  # noqa: E402
import radar_screen  # noqa: E402
import salim_upload  # noqa: E402
import v4_board  # noqa: E402

NEW = ["07:00", "11:00", "15:00", "19:00"]
WEEKDAY, WEEKEND, OLD_DAY = "2026-12-21", "2026-12-26", "2026-12-14"


def _radar_queue(date):
    return [{"id": f"R{i}", "keyword": f"k{i}", "plan": {"publish_date": date}} for i in range(1, 5)]


class T(unittest.TestCase):
    # 공용 시간표
    def test_shared_table(self):
        for day in (WEEKDAY, WEEKEND, "2026-12-25", "2027-01-03"):
            self.assertEqual([npt.time_for(day, n) for n in range(1, 5)], NEW)
            self.assertEqual(npt.time_for(day, 5), "")
        self.assertIsNone(npt.times_for(OLD_DAY))
        self.assertIsNone(npt.times_for("2026-12-20"))
        self.assertIsNone(npt.times_for(""))

    # N데스크피커 카드: 평일·주말 각 4칸
    def test_radar_weekday_weekend_4(self):
        for day, head in ((WEEKDAY, "12/21(월)"), (WEEKEND, "12/26(토)")):
            q = _radar_queue(day)
            got = [radar_screen.publish_info({}, it, q) for it in q]
            self.assertEqual([g["time"] for g in got], NEW)
            self.assertEqual(got[0]["when"], f"{head} 07:00")
            self.assertIn("그날 3번째 글 · 기본 시간표", got[2]["note"])

    def test_radar_three_per_day_from_1228(self):
        q = _radar_queue("2026-12-28")
        q[1]["approved"] = False            # 승인 해제한 글은 순서에서 빠짐
        q[3]["plan"]["type"] = "A"          # 틀 A 가 1번째
        got = {it["id"]: radar_screen.publish_info({}, it, q)["time"] for it in q}
        self.assertEqual(got, {"R4": "07:00", "R1": "13:00", "R3": "19:00", "R2": ""})

    def test_radar_old_week_unchanged(self):
        q = _radar_queue(OLD_DAY)
        self.assertEqual([radar_screen.publish_info({}, it, q)["time"] for it in q], ["07:00", "12:00", "20:00", ""])
        q = _radar_queue("2026-12-20")
        self.assertEqual([radar_screen.publish_info({}, it, q)["time"] for it in q], ["09:30", "14:00", "20:30", ""])

    def test_radar_saved_time_wins(self):
        q = _radar_queue(WEEKDAY)
        art = {"platform_scheduled_time": {"naver": "08:15"}}
        self.assertEqual(radar_screen.publish_info(art, q[0], q)["time"], "08:15")

    # N살림노트 카드: 문서 표는 순서만, 시각은 새 시간표
    def test_salim_weekday_weekend_4(self):
        by_kw = {("12/21", f"w{i}"): t for i, t in enumerate(["07:00", "12:00", "16:00", "20:00"], 1)}
        by_kw.update({("12/26", f"e{i}"): t for i, t in enumerate(["09:30", "14:00", "17:00", "20:30"], 1)})
        by_day = {"12/21": ["07:00", "12:00", "16:00", "20:00"], "12/26": ["09:30", "14:00", "17:00", "20:30"]}
        for day, head, p in ((WEEKDAY, "12/21(월)", "w"), (WEEKEND, "12/26(토)", "e")):
            got = [salim_upload.info_line({"keyword": f"{p}{i}", "plan": {"publish_date": day}}, {}, (by_kw, by_day))["when"] for i in range(1, 5)]
            self.assertEqual(got, [f"{head} {t} · 그날 {i}번째" for i, t in enumerate(NEW, 1)])

    def test_salim_old_week_unchanged(self):
        table = ({("12/20", "a"): "09:30"}, {"12/20": ["09:30", "14:00"]})
        self.assertEqual(salim_upload.info_line({"keyword": "a", "plan": {"publish_date": "2026-12-20"}}, {}, table)["when"], "12/20(일) 09:30 · 그날 1번째")

    def test_salim_saved_time_kept(self):  # 문서 표에 없는 글의 저장 시각은 그대로
        art = {"platform_scheduled_time": {"naver": "08:15"}}
        self.assertEqual(salim_upload.info_line({"keyword": "x", "plan": {"publish_date": WEEKDAY}}, art, ({}, {}))["when"], "12/21(월) 08:15")

    # 대시보드·주간 확정 목록 내보내기: N살림노트 줄만 12/21 주부터 4칸, 다른 블로그는 그대로
    def test_board_naver_4_from_1221(self):
        for day in (WEEKDAY, WEEKEND, "2026-12-25"):
            self.assertEqual(v4_board.publish_slots_for_day("naver", day), [(t, "") for t in NEW])
        self.assertEqual(v4_board.publish_slots_for_day("naver", OLD_DAY), [("07:00", "A"), ("12:00", "C"), ("20:00", "A")])
        self.assertEqual(v4_board.publish_slots_for_day("naver", "2026-12-20"), [("09:30", "B"), ("14:00", "A"), ("20:30", "A")])

    def test_board_other_blogs_unchanged(self):
        self.assertEqual(v4_board.publish_slots_for_day("ssansegae", WEEKDAY), [("08:00", "결정"), ("19:00", "해결")])
        self.assertEqual(v4_board.publish_slots_for_day("ssansegae", WEEKEND), [("10:00", "해결"), ("15:00", "결정")])
        self.assertEqual(v4_board.publish_slots_for_day("longterm", WEEKDAY), [("07:30", ""), ("17:30", "")])
        self.assertEqual(v4_board.publish_slots_for_day("longterm", WEEKEND), [("07:30", ""), ("17:30", "")])


if __name__ == "__main__":
    unittest.main(verbosity=1)
