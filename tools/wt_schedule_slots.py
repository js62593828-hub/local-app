# -*- coding: utf-8 -*-
"""업무도구 블로그 발행 칸 (07:30~09:30, 분 단위 랜덤). tools/lt_schedule_slots.py 를 바탕으로 새로 만든 것.

--mode start : 첫 2주. 월~일 하루 1칸(7칸)
--mode review: 그 뒤(승인 전) 월~금 5칸
--mode auto  : (기본) --first(첫 발행 주 월요일)로부터 2주 안이면 start, 지나면 review
지난 8주와 이번 주에서 같은 '시:분'이 다시 나오지 않게 고른다. 시드는 주차(다시 돌려도 같음), --reroll 이면 새로.
결과: 주간기획/업무도구_날짜/05_발행칸.json  (앱·워드프레스는 안 건드림)"""
import argparse
import os
import random
import sys
from datetime import date, timedelta

import wt_common as C

START, END = 7 * 60 + 30, 9 * 60 + 30   # 끝 분 포함
DAYS_KO = "월화수목금토일"


def week_file(monday: date) -> str:
    return os.path.join(C.ROOT, "주간기획", f"업무도구_{monday.isoformat()}", "05_발행칸.json")


def recent_times(monday: date) -> set:
    out = set()
    for i in range(1, 9):
        for s in C.read_json(week_file(monday - timedelta(weeks=i)), []) or []:
            out.add(s["time"])
    return out


def make_slots(monday: date, mode: str, taken: set, reroll: bool = False) -> list:
    rng = random.Random(None if reroll else f"worktools-{monday}")
    taken = set(taken)
    slots = []
    for d in range(7 if mode == "start" else 5):
        day = monday + timedelta(days=d)
        pool = [t for t in range(START, END + 1) if f"{t // 60:02d}:{t % 60:02d}" not in taken]
        t = rng.choice(pool)
        hm = f"{t // 60:02d}:{t % 60:02d}"
        taken.add(hm)
        slots.append({"slot_id": f"{day:%m%d}", "date": day.isoformat(), "weekday": DAYS_KO[d], "time": hm})
    return slots


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--week", required=True, help="월요일 YYYY-MM-DD")
    ap.add_argument("--mode", choices=["auto", "start", "review"], default="auto")
    ap.add_argument("--first", help="첫 발행 주 월요일(auto 일 때 필요)")
    ap.add_argument("--reroll", action="store_true")
    ap.add_argument("--dry", action="store_true", help="파일을 안 만들고 화면에만")
    a = ap.parse_args()
    monday = date.fromisoformat(a.week)
    if monday.weekday() != 0:
        sys.exit("--week 는 월요일이어야 합니다.")
    mode = a.mode
    if mode == "auto":
        if not a.first:
            sys.exit("--mode auto 는 --first(첫 발행 주 월요일)가 필요합니다.")
        mode = "start" if (monday - date.fromisoformat(a.first)).days < 14 else "review"
    slots = make_slots(monday, mode, recent_times(monday), a.reroll)
    print(f"모드: {'첫 2주 하루 1칸' if mode == 'start' else '주 5칸'} · {len(slots)}칸")
    for s in slots:
        print(f"{s['date']}({s['weekday']}) {s['time']}")
    if not a.dry:
        C.write_json(week_file(monday), slots)
        print(f"저장: {week_file(monday)}")


if __name__ == "__main__":
    main()
