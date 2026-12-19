"""N살림노트(naver_tips)·N데스크피커(radar_naver) 공용 기본 발행 시각 — 화면 표시만(예약을 자동으로 걸지 않음).
2026-12-21 주부터 평일·주말·공휴일 모두 그날 1·2·3·4번째 글 = 07:00·11:00·15:00·19:00.
그 전 날짜는 각 화면의 옛 시간표를 그대로 씁니다(이 함수가 None)."""
NAVER4_FROM = "2026-12-21"
NAVER4_TIMES = ("07:00", "11:00", "15:00", "19:00")


def times_for(date: str):
    """날짜(YYYY-MM-DD…)가 새 시간표 적용일 이후면 NAVER4_TIMES, 아니면 None."""
    d = str(date or "").strip()[:10]
    return NAVER4_TIMES if len(d) == 10 and d >= NAVER4_FROM else None


def time_for(date: str, order: int) -> str:
    """그날 order(1부터)번째 글의 기본 시각. 적용일 전이거나 칸 밖이면 ""."""
    table = times_for(date)
    return table[order - 1] if table and 1 <= order <= len(table) else ""
