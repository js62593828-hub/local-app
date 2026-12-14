# -*- coding: utf-8 -*-
"""N데스크피커: 메인 사진(대표·캐러셀)이 모자란 상품은 상세페이지 이미지('더보기'를 눌러 받은 s*.jpg)에서
사진처럼 쓸 만한 부분을 잘라 research/_detail/<상품id>/pieces/ 에 JPG 로 저장한다. (2026-12-14 사용자 요청)

사용:
  python tools/radar_detail_pieces.py <실행폴더 이름 또는 경로>            # 미리보기(저장 안 함)
  python tools/radar_detail_pieces.py <실행폴더> --go                     # 저장
  옵션: --min-main 5 (쓸 수 있는 메인 사진이 이 장수 미만인 상품만) --all (장수 상관없이 전부) --max 6 (상품당 최대 조각) --redo (pieces 다시 만들기)

- 입력: <실행>/research/_detail/<상품id>/s*.jpg (상세 이미지 받기가 끝난 '_done' 표시가 있는 상품만), 글자 판단은 같은 폴더 ocr.txt(_seg 조각별 OCR) 사용.
- 고르는 기준: 빈 띠(같은 색 줄)로 나뉜 덩어리 중 가로 500px 이상, 세로/가로 비율 0.55~1.6, 글자가 적고(OCR), 단색이 아닌 것.
  너무 긴 덩어리는 정사각형에 가깝게 나눠서 같은 기준으로 본다.
- 앱 ② '후보 사진 보기'에 '상세 캡처'로 나오고, 자동 채우기는 메인 사진을 다 쓴 뒤(같은 사진 되풀이 전에) 이 조각을 쓴다.
- 원본 s*.jpg·앱 데이터는 고치지 않는다. 비용 없음(브라우저·API 안 씀).
"""
import argparse, glob, json, os, re, sys

from PIL import Image, ImageStat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUNS = os.path.join(ROOT, "pipeline", "candidates_run")

SEG_W, SEG_H, SEG_STEP = 1000, 1400, 1300   # seg_ocr.py 와 같은 값(OCR 조각 위치 계산용)
MIN_W = 500
MIN_H = 300
RATIO = (0.55, 1.6)        # 세로/가로
MAX_CHARS_PER_100PX = 1.5  # 세로 100px 당 글자 수(이보다 많으면 글자 그림으로 봄)
MAX_CHARS = 12          # 조각 하나의 글자 수 한도(광고 문구가 크게 든 사진 빼기)
MIN_STD = 22               # 회색 밝기 표준편차(이보다 작으면 단색·빈 그림)
JPG_Q = 85


def ocr_chars(det):
    """ocr.txt → {'s001': [조각0 글자 수, 조각1 …]}"""
    out, cur, k = {}, None, 0
    p = os.path.join(det, "ocr.txt")
    if not os.path.exists(p):
        return out
    for line in open(p, encoding="utf-8", errors="ignore"):
        m = re.match(r"###\s+(s\d+)_(\d+)\.png", line.strip())
        if m:
            cur, k = m.group(1), int(m.group(2))
            lst = out.setdefault(cur, [])
            while len(lst) <= k:
                lst.append(0)
            continue
        if cur:
            out[cur][k] += len(re.sub(r"\s", "", line))
    return out


def text_in(chars, y0, y1, w):
    """원본 좌표 y0~y1 구간에 들어 있다고 보는 글자 수(겹치는 OCR 조각 글자를 겹친 비율만큼 나눠 더함)."""
    sc = SEG_W / w if w > SEG_W else 1.0
    a, b = y0 * sc, y1 * sc
    tot = 0.0
    for k, n in enumerate(chars or []):
        s0, s1 = k * SEG_STEP, k * SEG_STEP + SEG_H
        ov = max(0.0, min(b, s1) - max(a, s0))
        if ov > 0:
            tot += n * ov / SEG_H
    return tot


def blocks(im):
    """빈 띠로 나뉜 덩어리들의 (y0, y1)."""
    small = im.convert("L").resize((200, max(1, round(im.size[1] * 200 / im.size[0]))))
    w, h = small.size
    px = small.load()
    sc = im.size[1] / h
    rows = []
    for y in range(h):
        vals = [px[x, y] for x in range(w)]
        rows.append(max(vals) - min(vals) <= 12)   # 한 줄이 거의 같은 색 = 빈 줄
    out, y = [], 0
    while y < h:
        if rows[y]:
            y += 1
            continue
        s = y
        while y < h and not rows[y]:
            y += 1
        if (y - s) * sc >= 40:
            out.append((round(s * sc), round(y * sc)))
    return out


def split_tall(y0, y1, w):
    h = y1 - y0
    if h / w <= RATIO[1]:
        return [(y0, y1)]
    n = max(2, round(h / w))
    step = h / n
    return [(round(y0 + i * step), round(y0 + (i + 1) * step)) for i in range(n)]


def pick_pieces(det, max_n):
    chars = ocr_chars(det)
    found = []
    for f in sorted(glob.glob(os.path.join(det, "s*.jpg"))):
        key = os.path.basename(f)[:-4]
        try:
            with Image.open(f) as im0:
                im0.seek(0)
                im = im0.convert("RGB")
        except Exception:
            continue
        w, h = im.size
        if w < MIN_W:
            continue
        for b0, b1 in blocks(im):
            for y0, y1 in split_tall(b0, b1, w):
                hh = y1 - y0
                if hh < MIN_H or not (RATIO[0] <= hh / w <= RATIO[1]):
                    continue
                t = text_in(chars.get(key), y0, y1, w)
                if t > MAX_CHARS or t / (hh / 100) > MAX_CHARS_PER_100PX:
                    continue
                crop = im.crop((0, y0, w, y1))
                std = ImageStat.Stat(crop.convert("L")).stddev[0]
                if std < MIN_STD:
                    continue
                found.append({"src": os.path.basename(f), "box": [0, y0, w, y1], "text": round(t, 1), "std": round(std, 1), "_im": crop})
                if len(found) >= max_n:
                    return found
    return found


def main_count(pid, run):
    """앱이 쓰는 메인 사진(대표·캐러셀, 뱃지·글자 많음 제외) 장수."""
    cwd = os.getcwd()
    os.chdir(ROOT)
    try:
        sys.path.insert(0, ROOT)
        import radar_screen
        return sum(1 for it in radar_screen.product_candidates(pid, run)["items"] if it["kind"] != "상세")
    finally:
        os.chdir(cwd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--go", action="store_true")
    ap.add_argument("--min-main", type=int, default=5)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--max", type=int, default=6)
    ap.add_argument("--redo", action="store_true")
    a = ap.parse_args()
    run_dir = a.run if os.path.isdir(a.run) else os.path.join(RUNS, a.run)
    run = os.path.basename(os.path.normpath(run_dir))
    base = os.path.join(run_dir, "research", "_detail")
    if not os.path.isdir(base):
        print("상세 이미지 폴더가 없어요:", base)
        return 1
    made = skipped = 0
    for pid in sorted(os.listdir(base)):
        det = os.path.join(base, pid)
        if not os.path.isdir(det) or not os.path.exists(os.path.join(det, "_done")):
            continue
        out = os.path.join(det, "pieces")
        if os.path.isdir(out) and os.listdir(out) and not a.redo:
            print(f"{pid}: 이미 조각 있음(건너뜀)")
            continue
        n_main = main_count(pid, run)
        if not a.all and n_main >= a.min_main:
            skipped += 1
            continue
        ps = pick_pieces(det, a.max)
        print(f"{pid}: 메인 사진 {n_main}장 → 상세 조각 {len(ps)}개" + ("" if a.go else " (미리보기)"))
        if not a.go or not ps:
            continue
        os.makedirs(out, exist_ok=True)
        for fp in glob.glob(os.path.join(out, "p*.jpg")):
            os.remove(fp)
        meta = []
        for i, p in enumerate(ps, 1):
            im = p.pop("_im")
            if im.size[0] > 1600:
                im = im.resize((1600, round(im.size[1] * 1600 / im.size[0])), Image.LANCZOS)
            name = f"p{i:02d}_{p['src'][:-4]}.jpg"
            im.save(os.path.join(out, name), "JPEG", quality=JPG_Q, optimize=True)
            meta.append({"file": name, **p})
        with open(os.path.join(out, "pieces.json"), "w", encoding="utf-8") as fh:
            json.dump(meta, fh, ensure_ascii=False, indent=1)
        made += 1
    print(f"끝: 조각 만든 상품 {made}개, 메인 사진 충분해서 건너뜀 {skipped}개" + ("" if a.go else " — 저장하려면 --go"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
