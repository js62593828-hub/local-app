# -*- coding: utf-8 -*-
"""업무도구 블로그(가칭 worktools_wp) 도구 공통 부분. 혜택주머니(lt_*) 데이터는 읽지도 쓰지도 않는다."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRAFTS = os.path.join(ROOT, "pipeline", "worktools_drafts")
CATEGORIES = ["엑셀", "구글 시트", "문서·PDF", "노션·협업", "AI 업무 활용"]

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass


def read_json(path, default=None):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
