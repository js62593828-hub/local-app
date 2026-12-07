"""대기열·글 데이터 json 을 안전하게 읽고 쓰는 공용 도구 (Flask 없이 tools/ 에서도 가져다 씀).
- 읽기: 파일 없음·잠김은 0.5→1→2초 재시도, 끝까지 없거나 비었거나 깨졌으면 RuntimeError (빈 값으로 덮어쓰기 사고 방지).
- 쓰기: 기존 파일보다 항목이 크게 줄면 거부, 저장 직전 날짜별 사본(<파일>.prev_YYYYMMDD)을 최근 5개만 남김.
"""
import glob
import json
import os
import re
import shutil
import time
from datetime import datetime

RETRY_DELAYS = (0.5, 1, 2)
LOCK_ERRNOS = {22, 13, 32, 33}
SHRINK_MIN_EXISTING = 10  # 기존이 이 개수 이상일 때만 급감 검사
SHRINK_RATIO = 0.5        # 새 데이터가 기존의 이 비율 미만이면 거부
PREV_KEEP = 5


def _locked(e: OSError) -> bool:
    return isinstance(e, PermissionError) or e.errno in LOCK_ERRNOS


def read_text_retry(path: str, delays=None) -> str:
    """잠김이면 재시도, 끝까지 실패하면 그 오류를 냄. 파일 없음은 재시도하지 않음(load_json_strict 가 따로 재시도)."""
    delays = RETRY_DELAYS if delays is None else delays
    for d in (*delays, None):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except OSError as e:
            if d is None or not _locked(e):
                raise
            time.sleep(d)


def load_json_strict(path: str, empty, allow_missing: bool = False, delays=None):
    delays = RETRY_DELAYS if delays is None else delays
    content = None
    for d in (*delays, None):
        try:
            content = read_text_retry(path, delays)
            break
        except FileNotFoundError:
            if d is None:
                if allow_missing:
                    return empty
                raise RuntimeError(f"{path} 파일을 찾을 수 없습니다. 구글드라이브 동기화를 기다렸다가 새로고침해보세요.")
            time.sleep(d)
    if not content.strip():
        raise RuntimeError(f"{path} 파일이 비어있습니다. 구글드라이브 동기화가 아직 끝나지 않았을 수 있습니다. 몇 초 기다렸다가 새로고침해보세요.")
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        raise RuntimeError(f"{path} 파일을 읽는 중 오류가 발생했습니다. 구글드라이브 동기화가 아직 끝나지 않았을 수 있습니다. 몇 초 기다렸다가 새로고침해보세요.")


def write_json_atomic(path: str, data, delays=None) -> None:
    delays = RETRY_DELAYS if delays is None else delays
    text = json.dumps(data, ensure_ascii=False, indent=2)
    tmp = f"{path}.tmp"
    try:
        for d in (*delays, None):
            try:
                with open(tmp, "w", encoding="utf-8") as f:
                    f.write(text)
                    f.flush()
                    os.fsync(f.fileno())
                os.replace(tmp, path)
                return
            except OSError as e:
                if d is None or not _locked(e):
                    raise
                time.sleep(d)
    except BaseException:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise


def _make_prev(path: str, keep: int = PREV_KEEP) -> None:
    """날짜별 사본 <path>.prev_YYYYMMDD 로 덮어쓰고(같은 날은 1개), 오래된 것은 최근 keep개만 남기고 지움."""
    try:
        shutil.copy2(path, f"{path}.prev_{datetime.now():%Y%m%d}")
        olds = sorted(p for p in glob.glob(glob.escape(path) + ".prev_*") if re.search(r"\.prev_\d{8}$", p))
        for p in olds[:-keep]:
            try:
                os.remove(p)
            except OSError:
                pass
    except OSError:
        pass  # 사본 실패가 저장을 막지는 않음


def save_json_guarded(path: str, data, force: bool = False, delays=None) -> None:
    """기존 10개 이상인데 새 데이터가 절반 미만이면 RuntimeError(force=True 는 일부러 줄일 때만)."""
    if os.path.exists(path):
        old_count = None
        try:
            old = json.loads(read_text_retry(path, delays))
            if isinstance(old, (list, dict)):
                old_count = len(old)
        except (OSError, ValueError):
            old_count = None
        if (not force and old_count is not None and old_count >= SHRINK_MIN_EXISTING
                and len(data) < old_count * SHRINK_RATIO):
            raise RuntimeError(
                f"{path}: 저장하려는 항목이 {len(data)}개로, 기존 {old_count}개보다 크게 줄어 저장을 막았습니다. "
                "구글드라이브 동기화 중 파일이 잠깐 비어 보였을 수 있습니다. 새로고침 후 다시 시도하세요."
            )
        _make_prev(path)
    write_json_atomic(path, data, delays)
