# -*- coding: utf-8 -*-
"""N경제캐기(econ_naver, 블로그 '감자쿤의 경제 캐기') 전용: 원고 표시 읽기·검사·썸네일·캐릭터 그림·최종본 HTML.

다른 채널 코드는 건드리지 않는 새 파일입니다. app.py 는 econ_naver 일 때만 이 모듈을 부릅니다.
규칙 원문: tools/econ_rules.md

원고 표시(한 줄 맨 앞):
  [썸네일] 20대 순자산 / 1년새 22%↓ / ㄷㄷ;;     → 썸네일 문구 2~3줄 ('/' 로 나눔). 본문에는 안 나감
  [훅] 20대 가구 순자산이 ...                    → 빨간 굵은 글씨 + 노란 형광펜 (첫 줄)
  [이미지:놀람] 통장을 펼쳐 든 감자쿤 | PROP: holding an open bank passbook
                                                  → 캐릭터 그림 자리 (놀람·자신감·계산기·울음·흐뭇)
  [노랑] 문장 / [하늘] 문장 / [분홍] 문장          → 굵게 + 그 색 형광펜
  [파랑] 문장                                     → 파란 굵은 글씨 (9단계 결론 핵심 문구)
  문장 안 {빨강:8,417만 원} / {파랑:7배}           → 그 부분만 색 굵은 글씨
  빈 줄                                           → 문단 사이 빈 줄
"""
from __future__ import annotations

import html
import json
import os
import re
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHANNEL = "econ_naver"
CHAR_DIR = os.path.join(BASE_DIR, "static", "econ", "character")
OUT_ROOT_REL = "static/generated/경제캐기"  # 글마다 하위 폴더(글 id). 화면 주소는 /static/generated/경제캐기/<id>/…
FONT_BOLD = os.path.join(BASE_DIR, "fonts", "Pretendard-ExtraBold.otf")

# 표정 이름 → 기본 그림 파일 (캐릭터 시트 샘플 6장)
EXPRESSIONS = {
    "기본": "0_기본.png",
    "놀람": "1_놀람.png",
    "자신감": "2_자신감.png",
    "계산기": "3_계산기고민.png",
    "계산기고민": "3_계산기고민.png",
    "울음": "4_울음.png",
    "흐뭇": "5_흐뭇.png",
}
# 캐릭터 시트의 [EXPRESSION] 문장 (AI 그림을 만들 때만 씀)
EXPRESSION_PROMPTS = {
    "놀람": "shocked, eyes wide open as white circles with tiny pupils, mouth open in an O, blue sweat drops, the straw hat popping up off the head, motion lines",
    "자신감": "confident grin with one eye winking, flexing one arm to show a muscle, hat tilted at a cool angle, yellow sparkles",
    "계산기": "wearing round glasses, slight frown, holding a grey calculator and pressing buttons, a thought bubble with three dots, one sweat drop",
    "울음": "crying loudly with eyes squeezed shut, two streams of tears, mouth open wailing, the hat brim drooping down over the eyes, a small grey rain cloud above",
    "흐뭇": "content happy smile with gently closed curved eyes, strong pink blush, small red hearts and sparkles floating around",
}
EXPRESSION_PROMPTS["계산기고민"] = EXPRESSION_PROMPTS["계산기"]
SCENE_PROMPT = (
    "Using the attached Gamja-kun character sheet, draw the exact same character: round ochre potato body, "
    "yellow straw hat with a navy band and a lavender potato flower, thick dark brown outline, flat sticker style.\n"
    "Expression: {expr}\nProp: {prop}\n"
    "Plain pale mint background (#DDF3E8), no text, no other characters, square 1:1, character centered and filling about 70% of the frame."
)

# 서식 색 (벤치마크 '텍스트 서식 규칙')
RED = "#e8261d"
BLUE = "#1f5fd6"
HL = {"노랑": "#fff27a", "하늘": "#bfe9ff", "분홍": "#ffd3e6"}
P_STYLE = "margin:0; line-height:1.9; font-size:16px;"

# 검사용
SIGNALS = ["와..", "솔직히", "근데", "흠...", "게다가", "그렇다고", "개인적으로는"]
DIALECT_PATTERNS = [r"드래요", r"드래\b", r"(^|\s)마카(\s|$)", r"우째", r"하이소", r"아이가"]
BANNED_PHRASES = ["결론적으로", "정리하자면", "알아보겠습니다", "여러분", "요약하면"]
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿]")

_LINE_TAG = re.compile(r"^\[(썸네일|훅|노랑|하늘|분홍|파랑|이미지\s*[:：]\s*[^\]]+)\]\s*(.*)$")
_INLINE = re.compile(r"\{(빨강|파랑)\s*[:：]\s*([^}]+)\}")


# ---------------------------------------------------------------- 원고 읽기
def parse_draft(raw: str) -> dict:
    """원고(제목 줄은 이미 뺀 본문)를 블록 목록으로 바꿉니다."""
    blocks, thumb, images = [], [], []
    sources = []
    in_memo = False
    for line in (raw or "").replace("\r\n", "\n").split("\n"):
        s = line.strip()
        if s.startswith("[메모]") or s.startswith("[출처]"):
            in_memo = True  # 이 아래는 편집 메모·출처: 본문에 안 나감
            continue
        if in_memo:
            if s:
                sources.append(s)
            continue
        if not s:
            if blocks and blocks[-1]["type"] != "gap":
                blocks.append({"type": "gap"})
            continue
        m = _LINE_TAG.match(s)
        if not m:
            blocks.append({"type": "p", "text": s})
            continue
        tag, rest = m.group(1), m.group(2).strip()
        if tag == "썸네일":
            thumb = [x.strip() for x in rest.split("/") if x.strip()]
        elif tag.startswith("이미지"):
            expr = re.split(r"[:：]", tag, 1)[1].strip().replace(" ", "")
            scene, prop = rest, ""
            if "|" in rest:
                scene, _, prop = rest.partition("|")
                prop = re.sub(r"^\s*PROP\s*[:：]\s*", "", prop.strip(), flags=re.I)
            slot = {"type": "img", "expr": expr, "scene": scene.strip(), "prop": prop.strip(), "n": len(images) + 1}
            images.append(slot)
            blocks.append(slot)
        else:
            blocks.append({"type": "p", "text": rest, "style": tag})
    while blocks and blocks[-1]["type"] == "gap":
        blocks.pop()
    return {"blocks": blocks, "thumbnail": thumb, "images": images, "sources": sources}


def plain_text(raw: str) -> str:
    """검사용: 표시·서식을 뺀 본문 글자만."""
    out = []
    for b in parse_draft(raw)["blocks"]:
        if b["type"] == "p":
            out.append(_INLINE.sub(lambda m: m.group(2), b["text"]))
    return "\n".join(out)


# ---------------------------------------------------------------- 검사
def check_draft(title: str, raw: str) -> list[str]:
    """규칙 위반 목록(없으면 빈 목록). 원고 작가·앱 화면이 같이 씁니다."""
    probs: list[str] = []
    d = parse_draft(raw)
    body = plain_text(raw)
    n = len(body.replace("\n", ""))
    if not (900 <= n <= 1400):
        probs.append(f"본문 글자 수 {n}자 (공백 포함 1,000~1,300자 권장, 900~1,400 밖)")
    if not title:
        probs.append("제목 없음")
    elif not re.search(r"ㄷㄷ", title):
        probs.append("제목 끝 'ㄷㄷ' 꼬리가 없음")
    if title and "," not in title:
        probs.append("제목 맨 앞 '타깃,' 이 없음 (예: '20대 가구, …')")
    if not d["thumbnail"]:
        probs.append("[썸네일] 줄이 없음")
    elif not (2 <= len(d["thumbnail"]) <= 3):
        probs.append(f"썸네일 문구 {len(d['thumbnail'])}줄 (2~3줄)")
    if len(d["images"]) != 4:
        probs.append(f"캐릭터 그림 {len(d['images'])}장 (4장)")
    for im in d["images"]:
        if im["expr"] not in EXPRESSIONS or im["expr"] == "기본":
            probs.append(f"모르는 표정 '{im['expr']}' (놀람·자신감·계산기·울음·흐뭇)")
    first = next((b for b in d["blocks"] if b["type"] == "p"), None)
    if not first or first.get("style") != "훅":
        probs.append("본문 첫 줄이 [훅] 이 아님")
    # 신호어 순서
    pos = []
    for w in SIGNALS:
        i = body.find(w)
        if i < 0:
            probs.append(f"신호어 '{w}' 없음")
        pos.append(i)
    found = [p for p in pos if p >= 0]
    if found != sorted(found):
        probs.append("신호어 순서가 틀림 (와.. → 솔직히 → 근데 → 흠... → 게다가 → 그렇다고 → 개인적으로는)")
    for pat in DIALECT_PATTERNS:
        m = re.search(pat, body, flags=re.M)
        if m:
            probs.append(f"사투리 표현 '{m.group(0).strip()}' (사투리는 쓰지 않음)")
    for w in BANNED_PHRASES:
        if w in body:
            probs.append(f"쓰지 않는 말 '{w}'")
    if EMOJI_RE.search(body + title):
        probs.append("이모지가 있음")
    for line in body.split("\n"):
        if line.startswith(("#", "- ", "* ", "> ")) or re.match(r"^\d+\.\s", line):
            probs.append(f"소제목·목록·인용 표시 '{line[:20]}'")
            break
    return probs


# ---------------------------------------------------------------- 그림
def _out_dir(article_id: str) -> tuple[str, str]:
    rel = f"{OUT_ROOT_REL}/{article_id}"
    return os.path.join(BASE_DIR, *rel.split("/")), "/" + rel


def make_thumbnail(lines: list[str], out_path: str, size: int = 1080) -> str:
    """홍삼과 다른 색 조합: 진남색 테두리, 연노랑 배경, 굵은 검정 글자 + 노란 외곽선. 돈 안 드는 로컬 그림."""
    from PIL import Image, ImageDraw, ImageFont

    img = Image.new("RGB", (size, size), "#fff3b0")
    d = ImageDraw.Draw(img)
    bw = int(size * 0.05)
    d.rectangle([0, 0, size - 1, size - 1], outline="#1b2f5e", width=bw)
    lines = [ln for ln in lines if ln][:3] or ["감자쿤의", "경제 캐기"]
    max_w = size - bw * 2 - int(size * 0.1)
    fsize = int(size * 0.2)
    while fsize > 40:
        font = ImageFont.truetype(FONT_BOLD, fsize)
        if all(d.textlength(ln, font=font) <= max_w for ln in lines) and fsize * 1.25 * len(lines) <= size - bw * 2 - 60:
            break
        fsize -= 4
    lh = int(fsize * 1.25)
    y = (size - lh * len(lines)) // 2
    stroke = max(4, fsize // 12)
    for ln in lines:
        w = d.textlength(ln, font=font)
        d.text(((size - w) / 2, y), ln, font=font, fill="#111111", stroke_width=stroke, stroke_fill="#ffd400")
        y += lh
    img.save(out_path, "JPEG", quality=86)
    return out_path


def _ai_character(expr: str, prop: str, out_path: str) -> bool:
    """캐릭터 시트를 기준 그림으로 넣어 OpenAI 편집 API 로 1장 만듭니다(앱의 다른 채널과 같은 OPENAI_API_KEY).
    키가 없으면(목업) False — 부른 쪽이 기본 표정 그림을 씁니다."""
    import image_gen

    if image_gen.USE_MOCK:
        return False
    ref = os.path.join(CHAR_DIR, "0_기본.png")
    prompt = SCENE_PROMPT.format(expr=EXPRESSION_PROMPTS.get(expr, ""), prop=prop or "no prop")
    imgs = image_gen._call_gpt_image_edit(ref, prompt, n=1, size="1024x1024", quality="medium")
    if not imgs:
        return False
    imgs[0].save(out_path, "PNG", optimize=True)
    return True


def prepare_images(article_id: str, raw: str, use_ai: bool = False, redo: bool = False) -> dict:
    """썸네일 1장 + 캐릭터 4장을 글 폴더에 번호 순서로 둡니다. 이미 있으면 그대로(redo=True 면 다시).
    기본은 캐릭터 시트 샘플 표정 그림을 복사(돈 안 듦). use_ai=True 면 소품까지 넣어 AI 로 새로 그림."""
    d = parse_draft(raw)
    out_dir, url_dir = _out_dir(article_id)
    os.makedirs(out_dir, exist_ok=True)
    info = {"folder": out_dir, "thumbnail": "", "images": [], "ai_used": 0}
    tpath = os.path.join(out_dir, "00_썸네일.jpg")
    if redo or not os.path.exists(tpath):
        make_thumbnail(d["thumbnail"], tpath)
    info["thumbnail"] = f"{url_dir}/00_썸네일.jpg"
    for im in d["images"]:
        fname = f"{im['n']:02d}_{im['expr']}.png"
        path = os.path.join(out_dir, fname)
        if redo or not os.path.exists(path):
            done = False
            if use_ai:
                try:
                    done = _ai_character(im["expr"], im["prop"], path)
                except Exception as e:  # API 실패 → 기본 그림으로
                    print(f"[econ] AI 그림 실패({im['expr']}): {e}")
                info["ai_used"] += 1 if done else 0
            if not done:
                src = os.path.join(CHAR_DIR, EXPRESSIONS.get(im["expr"], "0_기본.png"))
                shutil.copyfile(src, path)
        info["images"].append({"url": f"{url_dir}/{fname}", "expr": im["expr"], "scene": im["scene"], "prop": im["prop"]})
    with open(os.path.join(out_dir, "images.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=1)
    return info


# ---------------------------------------------------------------- 최종본
def _inline(text: str) -> str:
    out, last = [], 0
    for m in _INLINE.finditer(text):
        out.append(html.escape(text[last:m.start()]))
        color = RED if m.group(1) == "빨강" else BLUE
        out.append(f'<b><span style="color:{color};">{html.escape(m.group(2).strip())}</span></b>')
        last = m.end()
    out.append(html.escape(text[last:]))
    return "".join(out)


def _para(b: dict) -> str:
    t = _inline(b["text"])
    st = b.get("style")
    if st == "훅":
        t = f'<b><span style="color:{RED}; background-color:{HL["노랑"]};">{t}</span></b>'
    elif st in HL:
        t = f'<b><span style="background-color:{HL[st]};">{t}</span></b>'
    elif st == "파랑":
        t = f'<b><span style="color:{BLUE};">{t}</span></b>'
    return f'<p style="{P_STYLE}">{t}</p>'


def build_final_html(raw: str, title: str, article_id: str, use_ai: bool = False) -> tuple[str, dict]:
    """네이버 붙여넣기용 통글 HTML. 순서: 썸네일 → 본문(그림 4장이 표시 자리에). 소제목·목록·표 없음."""
    d = parse_draft(raw)
    info = prepare_images(article_id, raw, use_ai=use_ai)
    parts = [f'<p style="text-align:center;"><img class="seo-cover-img" src="{info["thumbnail"]}" alt="{html.escape(title)}" style="max-width:100%;"></p>']
    imgs = iter(info["images"])
    for b in d["blocks"]:
        if b["type"] == "gap":
            parts.append(f'<p style="{P_STYLE}">&nbsp;</p>')
        elif b["type"] == "img":
            im = next(imgs, None)
            if im:
                parts.append(f'<p style="text-align:center;"><img src="{im["url"]}" alt="감자쿤 {html.escape(im["expr"])}" style="max-width:70%;"></p>')
        else:
            parts.append(_para(b))
    info["problems"] = check_draft(title, raw)
    info["sources"] = d["sources"]
    return "\n".join(parts), info
