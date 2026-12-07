"""load/save 안전장치 시험 — 임시 폴더만 사용(실제 데이터 파일은 건드리지 않음). 실행: python tests/test_load_guard.py"""
import glob, json, os, sys, tempfile, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as A


class GuardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.q, self.a = os.path.join(d, "q.json"), os.path.join(d, "a.json")
        cfg = {"queue_file": self.q, "articles_file": self.a}
        for p in (mock.patch.object(A, "get_channel_config", return_value=cfg),
                  mock.patch.object(A, "_FILE_RETRY_DELAYS", (0, 0, 0))):
            p.start(); self.addCleanup(p.stop)

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_missing_raises(self):
        with self.assertRaises(RuntimeError):
            A.load_queue()
        with self.assertRaises(RuntimeError):
            A.load_articles()
        self.assertEqual(A.load_queue(allow_missing=True), [])
        self.assertEqual(A.load_articles(allow_missing=True), {})

    def test_b_empty_raises(self):
        for p in (self.q, self.a):
            open(p, "w").close()
        with self.assertRaises(RuntimeError):
            A.load_queue()
        with self.assertRaises(RuntimeError):
            A.load_articles()

    def test_c_big_shrink_rejected(self):
        A.save_articles({f"k{i}": {} for i in range(137)})
        with self.assertRaises(RuntimeError):
            A.save_articles({"k0": {}})
        self.assertEqual(len(A.load_articles()), 137)  # 디스크 그대로
        A.save_queue([{"id": i} for i in range(20)])
        with self.assertRaises(RuntimeError):
            A.save_queue([{"id": 1}] * 9)
        A.save_queue([{"id": 1}], force=True)  # 일부러 줄이기는 통과
        self.assertEqual(len(A.load_queue()), 1)

    def test_d_normal_save_and_prev(self):
        A.save_queue([{"id": i} for i in range(12)])
        A.save_queue([{"id": i} for i in range(11)])  # 소폭 감소는 허용
        self.assertEqual(len(A.load_queue()), 11)
        prevs = glob.glob(self.q + ".prev_*")
        self.assertEqual(len(prevs), 1)  # 같은 날은 사본 1개
        with open(prevs[0], encoding="utf-8") as f:
            self.assertEqual(len(json.load(f)), 12)
        A.save_articles({"a": {}})  # 작은 파일(10개 미만)은 검사 안 함
        self.assertEqual(A.load_articles(), {"a": {}})

    def test_e_prev_keeps_5(self):
        A.save_queue([{"id": i} for i in range(12)])
        for d in range(1, 9):  # 옛 날짜 사본 8개 만들어 둠
            open(f"{self.q}.prev_2026010{d}", "w").write("[]")
        A.save_queue([{"id": i} for i in range(12)])  # 오늘 사본 생성 → 최근 5개만 남아야 함
        names = sorted(os.path.basename(p) for p in glob.glob(self.q + ".prev_*"))
        self.assertEqual(len(names), 5)
        self.assertTrue(names[-1].endswith(__import__("datetime").datetime.now().strftime("%Y%m%d")))

    def test_f_tools_strict(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
        import lt_common as C
        with self.assertRaises(RuntimeError):
            C.read_json_strict(self.a, {})  # 없음
        open(self.a, "w").close()
        with self.assertRaises(RuntimeError):
            C.read_json_strict(self.a, {})  # 빈 파일
        self.assertIsNone(C.read_json(self.a, None))  # 옛 read_json 은 그대로(다른 파일용)

    def test_g_push_plan_wp_import(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
        import push_plan as P
        with self.assertRaises(RuntimeError):
            P.read_data(self.q, [])  # 없음
        P.write_data(self.q, [{"id": i} for i in range(20)])
        with self.assertRaises(RuntimeError):
            P.write_data(self.q, [{"id": 1}])  # 급감 거부
        P.write_data(self.q, [{"id": 1}], force=True)  # 되돌리기(일부러 뺌)는 통과
        self.assertEqual(len(P.read_data(self.q, [])), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
