# -*- coding: utf-8 -*-
"""N경제캐기 원고 검사. 사용: python tools/econ_check.py <원고.md 또는 폴더>
원고 형식은 tools/econ_rules.md, 예시는 tools/econ_sample_draft.md. 위반이 없으면 '위반 0'.
폴더를 주면 파일 이름 순서대로 앞뒤 글의 [타깃] 이 같은지도 봅니다(같은 타깃 연속 금지)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import content_parser  # noqa: E402
import econ_screen  # noqa: E402


def target_of(path: str) -> str:
    raw = open(path, encoding="utf-8").read()
    body = content_parser.parse_pasted_content(raw)["platform_raw"]["naver"]
    return econ_screen.parse_draft(body)["meta"]["타깃"].strip()


def check_file(path: str) -> int:
    raw = open(path, encoding="utf-8").read()
    parsed = content_parser.parse_pasted_content(raw)
    title, body = parsed["platform_title"]["naver"], parsed["platform_raw"]["naver"]
    if not body:
        print(f"{path}: [플랫폼:네이버] / 제목: 줄을 찾지 못함")
        return 1
    probs = econ_screen.check_draft(title, body)
    n = len(econ_screen.plain_text(body).replace("\n", ""))
    print(f"{os.path.basename(path)} | 제목: {title} | 본문 {n}자 | 그림 {len(econ_screen.parse_draft(body)['images'])}장 | 위반 {len(probs)}")
    for p in probs:
        print("  - " + p)
    return len(probs)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    target = sys.argv[1]
    files = [os.path.join(target, f) for f in sorted(os.listdir(target)) if f.endswith(".md")] if os.path.isdir(target) else [target]
    total = sum(check_file(f) for f in files)
    # 같은 타깃 연속 금지: 폴더를 주면 파일 이름 순서(=발행 순서)로 앞뒤 글 타깃을 비교
    for a, b in zip(files, files[1:]):
        ta, tb = target_of(a), target_of(b)
        if ta and ta == tb:
            print(f"  - 같은 타깃 연속: {os.path.basename(a)} → {os.path.basename(b)} ('{ta}')")
            total += 1
    sys.exit(1 if total else 0)
