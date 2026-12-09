"""W 칼툴 표지 그림 만들기 (AI 그림 없음). 1200x630, 칼툴 초록 바탕.
사용: python tools/wt_cover.py --preview 3 <저장폴더>   # 3편만 시험 (데이터 안 건드림)
"""
import json, re, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GREEN = (5, 150, 105)
W, H = 1200, 630
BOLD = os.path.join(ROOT, "fonts", "Pretendard-ExtraBold.otf")
MED = os.path.join(ROOT, "fonts", "Pretendard-Medium.otf")
LOGO = os.path.join(ROOT, "assets", "kaltool", "kaltool-logo.png")


def head_title(t):
    # 'A: B' 형태면 A 만 크게 쓴다(2줄 안에 큰 글씨로 넣기 위해)
    return t.split(":")[0].strip() if ":" in t else t.strip()


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def make_cover(title, category, out):
    im = Image.new("RGB", (W, H), GREEN)
    d = ImageDraw.Draw(im)
    # 로고: 초록 바탕에서 묻히지 않게 흰 둥근 판 위에 올림
    logo = Image.open(LOGO).convert("RGBA")
    lh = 64; lw = round(logo.width * lh / logo.height)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    px, py = 40, 36
    d.rounded_rectangle([px, py, px + lw + 36, py + lh + 24], radius=22, fill=(255, 255, 255))
    im.paste(logo, (px + 18, py + 12), logo)
    # 제목: 2줄 이내가 되는 가장 큰 글씨
    text = head_title(title); maxw = W - 160
    for size in range(84, 47, -2):
        f = ImageFont.truetype(BOLD, size)
        lines = wrap(d, text, f, maxw)
        if len(lines) <= 2:
            break
    else:
        raise ValueError("2줄에 안 들어감: " + text)
    lh2 = int(size * 1.3)
    top = (H - lh2 * len(lines)) // 2 + 20
    for i, ln in enumerate(lines):
        d.text((W // 2, top + i * lh2 + lh2 // 2), ln, font=f, fill=(255, 255, 255), anchor="mm")
    # 카테고리
    cf = ImageFont.truetype(MED, 34)
    cw = d.textlength(category, font=cf)
    cx, cy = W // 2, H - 80
    d.rounded_rectangle([cx - cw / 2 - 28, cy - 28, cx + cw / 2 + 28, cy + 28], radius=28, outline=(255, 255, 255), width=3)
    d.text((cx, cy), category, font=cf, fill=(255, 255, 255), anchor="mm")
    im.save(out, optimize=True)
    return text, size, len(lines)


def load():
    d = json.load(open(os.path.join(ROOT, "articles_worktools_wp.json"), encoding="utf-8"))
    for k, x in d.items():
        meta = x["platform_metadata"]["wordpress"]
        cat = re.search(r"카테고리: *(.*)", meta).group(1).strip()
        yield k, x["platform_title"]["wordpress"], cat


if __name__ == "__main__":
    if sys.argv[1] == "--preview":
        outdir = sys.argv[3]; os.makedirs(outdir, exist_ok=True)
        items = list(load())
        pick = [0, 1, 5][: int(sys.argv[2])]  # 엑셀·구글 시트·문서PDF 각 1편
        for i in pick:
            k, t, c = items[i]
            print(k, make_cover(t, c, os.path.join(outdir, f"preview_{i+1:02d}.png")))

    elif sys.argv[1] == "--go":
        # 15편 표지 만들고 articles_worktools_wp.json 의 covers/cover_alts 에 연결 (발행은 안 함)
        base = os.path.join(ROOT, "static", "generated", "worktools")
        folders = sorted(f for f in os.listdir(base) if re.match(r"\d\d_", f))
        path = os.path.join(ROOT, "articles_worktools_wp.json")
        data = json.load(open(path, encoding="utf-8"))
        items = list(load())
        assert len(folders) == len(items) == 15, (len(folders), len(items))
        for folder, (k, t, c) in zip(folders, items):
            out = os.path.join(base, folder, "cover.png")
            print(folder, k, make_cover(t, c, out))
            data[k]["covers"]["wordpress"] = f"/static/generated/worktools/{folder}/cover.png"
            data[k]["cover_alts"]["wordpress"] = f"칼툴 표지: {head_title(t)} ({c})"
        json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
