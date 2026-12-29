# -*- coding: utf-8 -*-
"""N경제캐기(econ_naver, 블로그 '감자군의 경제 캐기') 전용: 원고 표시 읽기·검사·썸네일·표 그림·캐릭터 그림·최종본 HTML.

다른 채널 코드는 건드리지 않는 새 파일입니다. app.py 는 econ_naver 일 때만 이 모듈을 부릅니다.
규칙 원문: tools/econ_rules.md (홈판 전략 확정 2026-12-19: 원고·제목/썸네일·소재/발행 규칙)

원고 표시(한 줄 맨 앞):
  [타깃] 사회초년생 20대 가구주                  → 기획 메모(본문에 안 나감). 글마다 타깃 한 명
  [포맷] 충격 통계형                             → 계급표형·충격 통계형·비교·순위형·생활 계산형 중 하나
  [태그] 20대순자산, 가계금융복지조사, …          → 태그 5~10개(쉼표)
  [썸네일] 20대 순자산 ㄷㄷ                       → 썸네일 글자 8~12자 ('/' 로 두 줄 가능)
  [훅] 20대 가구 순자산이 ...                    → 빨간 굵은 글씨 + 노란 형광펜 (첫 줄)
  [이미지:놀람] 장면 설명 | PROP: 영어 소품 문장   → 감자군 그림 자리 (놀람·계산기·울음·흐뭇, 필요하면 자신감)
  [표] 표 제목                                   → 아래 '| 항목 | 값' 줄들을 표 그림 1장으로 (끝은 [/표])
  | 29세 이하 | 8,417만 원                       → 맨 앞에 * 를 붙이면(| *29세 이하 | …) 그 줄을 빨갛게 강조
  [/표]
  [노랑] 문장 / [하늘] 문장 / [분홍] 문장          → 굵게 + 그 색 형광펜
  [파랑] 문장                                     → 파란 굵은 글씨
  문장 안 {빨강:8,417만 원} / {파랑:7배}           → 그 부분만 색 굵은 글씨
  [출처]                                          → 이 아래는 글 끝 출처 목록(최종본 맨 끝에 작은 글씨로 나감)
  [편집메모]                                      → 이 아래는 메모(숫자 확인·다른 제목 안·썸네일 프롬프트). 최종본에 안 나감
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
FONT_MED = os.path.join(BASE_DIR, "fonts", "Pretendard-Medium.otf")
FONT_THUMB = os.path.join(BASE_DIR, "fonts", "GmarketSansBold.otf")  # 2026-12-19 TK: 썸네일 글자는 지마켓산스

# 표정 이름 → 기본 그림 파일 (캐릭터 시트 샘플 6장)
EXPRESSIONS = {
    "기본": "0_기본.jpg",
    "놀람": "1_놀람.jpg",
    "자신감": "2_자신감.jpg",
    "계산기": "3_계산기고민.jpg",
    "계산기고민": "3_계산기고민.jpg",
    "울음": "4_울음.jpg",
    "흐뭇": "5_흐뭇.jpg",
}
# 캐릭터 시트의 [EXPRESSION] 문장 (AI 그림을 만들 때만 씀)
EXPRESSION_PROMPTS = {
    "놀람": "shocked, eyes wide open as white circles with tiny pupils, mouth open in an O, jumping backward off the ground with arms flung up, the straw hat flying off the head, sweat drops and shock lines bursting around",
    "자신감": "confident grin with one eye winking, striding forward mid-step and flexing one arm, hat tilted at a cool angle, speed lines and yellow sparkles",
    "계산기": "wearing round glasses, frantic, pressing a grey calculator so fast the fingers blur, papers flying around, sweat drops spraying, a thought bubble with three dots",
    "울음": "crying loudly, eyes squeezed shut, tears spraying sideways like fountains, slumping or chasing after something flying away, the hat brim drooping, a small grey rain cloud above",
    "흐뭇": "joyful, jumping up with both arms raised or skipping, eyes closed in happy curves, strong pink blush, hearts and sparkles bursting around",
}
EXPRESSION_PROMPTS["계산기고민"] = EXPRESSION_PROMPTS["계산기"]
SCENE_PROMPT = (  # 2026-12-19 확정(B안): 졸라맨 막대 팔다리 + 굵고 매끈한 선. 기준 그림 static/econ/character/0_기본.jpg
    "Draw this exact same character: same round potato body, same straw hat with navy band and lavender flower, "
    "same stick-figure arms and legs, same thick, clean, smooth dark brown outlines with even line weight (no wobble), same flat colors; the potato-eye marks on the body are thin light-brown short lines.\n"
    "Expression: {expr}\nProp: {prop}\n"
    "Plain warm cream background (#F8F3ED), the hat always visible, no text, no other characters, square 1:1, full body centered."
)

# 2026-12-19 TK: 배경색 민트 → 따뜻한 크림색. 원고 프롬프트의 공통 캐릭터 문장(B안)
BG_COLOR = "#F8F3ED"
COMMON_CHAR = (
    "Gamja-gun, a cute Korean blog mascot: a slightly tall oval potato body in warm golden ochre (#E3AF63) with a few thin, "
    "faint potato-eye marks, simple black dot eyes, small mouth, no nose. Thin stick-figure arms and legs like a stickman, "
    "small brown feet. Thick, clean, smooth dark-brown outline (#4A2C14), no wobbly or sketchy lines. Wears a yellow straw hat "
    "(#F3CF5E) with a navy band (#2F5E9E) and a small light-purple potato flower (#CDB6F0) on the band. Flat 2D cartoon, "
    "plain warm cream background (#F8F3ED), no text or letters anywhere, square 1:1. "
    "Scene style: a DYNAMIC comic action moment, not a static pose — the body tilted or mid-motion (running, jumping, falling, "
    "being chased, reaching, slipping), stick limbs bent in exaggerated angles, props flying or in motion, "
    "with manga-style speed lines, motion lines, impact bursts, flying sweat drops or dust puffs. Full body and hat visible. "
    "Keep a clean empty cream margin around all four edges: no lines, props or effects touch the image border."
)
DYNAMIC_RULE = "2026-12-19 TK: 정적인 장면 금지 → 공통 문장에 동작·효과선 규칙"


# 2026-12-20 TK 확정: 표정 4장 틀 대신 '감자군이 그 글 속 장면을 사는' 장면 그림. 글마다 장면 수·순서가 다름.
# 원고: [이미지:장면이름] 위치 | PROP: Scene: (영어 장면 설명). 배경이 생겨도 감자군 선·막대 팔다리는 기준 그림 그대로.
SCENE_CHAR = (
    "Gamja-gun, a cute Korean blog mascot, drawn exactly like the reference image: a slightly tall oval potato body in warm "
    "golden ochre (#E3AF63) with a few thin faint potato-eye marks, simple black dot eyes, small mouth, no nose. His arms and "
    "legs are THIN SINGLE-LINE STICK-FIGURE limbs like a stickman (no chubby or rounded limbs), with small brown feet. "
    "Gamja-gun has a THICK, bold, clean dark-brown outline (#4A2C14), clearly thicker than every other line in the picture. "
    "He wears a yellow straw hat (#F3CF5E) with a navy band (#2F5E9E) and a small light-purple potato flower (#CDB6F0). "
)
SCENE_STYLE = (
    "Draw one small story scene, like a single panel of a cozy comic: a concrete place with a few simple props and furniture "
    "in soft muted colors and thinner, lighter line work on a warm cream base (#F8F3ED), so Gamja-gun stands out. Other "
    "characters, if any, are plain potato people with different small accessories (no straw hat) and also stick-figure limbs. "
    "No text, letters or numbers anywhere (signs, papers and screens stay blank). Flat 2D cartoon, square 1:1. The scene "
    "fades softly into plain cream near all four edges; nothing touches the image border. "
)
# 2026-12-22 TK: 아내·여자친구·신부 등 여자 감자는 확정 조연 '감자양'으로(기준 그림 static/econ/character/yang_base.jpg).
YANG_DESC = (
    "Any wife, bride, girlfriend or female partner in the scene is Gamja-yang, the confirmed supporting character shown on "
    "the RIGHT of the reference image: the same potato body shape and stick-figure limbs as Gamja-gun but slightly smaller "
    "and one shade lighter ochre (#EEC685), two short eyelashes on each eye, strong pink blush, and a big red ribbon bow "
    "hairpin (#EF4F64) on the upper right of her head. No hat, no flower hairpin, no pink bow. "
)
YANG_WORDS = re.compile(r"\b(wife|bride|girlfriend|fiancee|fiancée|female partner|Gamja-yang|newlywed|couple|mom|mother)\b", re.I)
YANG_REF = os.path.join(CHAR_DIR, "_ref_gun_yang.png")


def _yang_ref() -> str:
    """감자군(왼쪽)+감자양(오른쪽) 기준 그림 한 장(편집 API 는 그림 1장만 받음). 없으면 만든다."""
    from PIL import Image
    if not os.path.exists(YANG_REF):
        a = Image.open(os.path.join(CHAR_DIR, "0_기본.jpg")).convert("RGB").resize((512, 512))
        b = Image.open(os.path.join(CHAR_DIR, "yang_base.jpg")).convert("RGB").resize((512, 512))
        c = Image.new("RGB", (1024, 512), BG_COLOR); c.paste(a, (0, 0)); c.paste(b, (512, 0))
        sq = Image.new("RGB", (1024, 1024), BG_COLOR); sq.paste(c, (0, 256)); sq.save(YANG_REF)
    return YANG_REF


SCENE_SCALE = 0.86  # 장면 그림은 배경이 있어 70%보다 덜 줄임


def full_prompt(expr: str, prop: str) -> str:
    if (prop or "").strip().startswith("Scene:"):
        yang = YANG_DESC if YANG_WORDS.search(prop) else ""
        return SCENE_CHAR + SCENE_STYLE + yang + prop.strip()
    """그림 1장의 전체 프롬프트. 원고에 'Expression: … Pose and props: …' 가 있으면 공통 캐릭터 문장 + 그 문장,
    아니면 장면 틀(SCENE_PROMPT)에 표정 문장과 소품을 넣는다."""
    if "Expression:" in (prop or "") or "Pose and props:" in (prop or ""):
        p = prop if "Expression:" in prop else f"Expression: {EXPRESSION_PROMPTS.get(expr, '')} {prop}"
        return COMMON_CHAR + " " + p.strip()
    return SCENE_PROMPT.format(expr=EXPRESSION_PROMPTS.get(expr, ""), prop=prop or "no prop")

# 서식 색 (벤치마크 '텍스트 서식 규칙')
RED = "#e8261d"
BLUE = "#1f5fd6"
HL = {"노랑": "#fff27a", "하늘": "#bfe9ff", "분홍": "#ffd3e6"}
P_STYLE = "margin:0; line-height:1.9; font-size:16px; color:#000000;"  # 2026-12-19 TK: 네이버 붙여넣기 때 회색으로 나와 검정 고정
SPACE_LINE, SPACE_BLOCK = 1, 2  # 네이버 붙여넣기 빈 줄 수: 문장 사이 / 문단·그림 사이

# ---------------------------------------------------------------- 확정 규칙 값 (tools/econ_rules.md 와 같이 고친다)
FORMATS = ["계급표형", "충격 통계형", "비교·순위형", "생활 계산형"]
BODY_MIN, BODY_MAX = 1500, 2500
TITLE_HEAD = 10  # 타깃·돈 키워드가 이 글자 안에서 시작해야 함
TITLE_ENDINGS = ["이정도였나", "이 정도였나", "보니", "계산해보니", "계산해 보니"]
TITLE_TARGET_WORDS = ["대", "사회초년생", "초년생", "직장인", "공무원", "부부", "맞벌이", "신혼", "가구", "가장", "은퇴", "퇴직",
                      "자영업", "사장", "취준생", "신입", "청년", "중년", "노인", "주부", "대기업", "중소기업", "급", "세대",
                      "엄마", "아빠", "부모", "강원도", "서울", "지방", "남자", "여자", "1인"]
TITLE_MONEY_WORDS = ["월급", "연봉", "순자산", "자산", "소득", "실수령", "이자", "적금", "예금", "대출", "빚", "부채", "집값", "전세",
                     "월세", "물가", "연금", "세금", "용돈", "생활비", "금리", "저축", "통장", "성과급", "퇴직금", "임금", "시급",
                     "최저임금", "보험료", "관리비", "축의금", "재산", "국민연금", "퇴직연금", "매출", "연소득", "빚"]
THUMB_MIN, THUMB_MAX = 8, 12  # 썸네일 글자 수(띄어쓰기 포함, '/' 뺌)
TAGS_MIN, TAGS_MAX = 5, 10
SIGNALS = ["와..", "솔직히", "근데", "흠...", "게다가", "그렇다고", "개인적으로는"]
DIALECT_PATTERNS = [r"드래요", r"드래\b", r"(^|\s)마카(\s|$)", r"우째", r"하이소", r"했드래", r"그래유", r"했슈"]
SIGNOFF_PATTERNS = [r"감사합니다", r"고맙습니다", r"다음에\s*또", r"또\s*만나", r"구독", r"이웃\s*추가", r"좋은\s*하루", r"오늘도\s*감자군",
                    r"캐\s*온\s*경제", r"안녕히", r"그럼\s*이만", r"빠이", r"댓글\s*(남겨|부탁)", r"공감\s*부탁"]
SOURCE_ORGS = ["국가데이터처", "통계청", "KOSIS", "한국은행", "ECOS", "금융감독원", "금융위원회", "고용노동부", "국세청", "기획재정부",
               "재정경제부", "국토교통부", "보건복지부", "한국부동산원", "인사혁신처", "국민연금", "건강보험", "중소벤처기업",
               "행정안전부", "산업통상", "농림축산", "KAMIS", "한국노동연구원", "KDI", "한국개발연구원", "공정거래위원회", "정부", "공시"]
SOURCE_WORDS = ["조사", "통계", "자료", "발표", "보고서", "연보", "지표", "공시", "숫자다"]
BANNED_PHRASES = ["결론적으로", "정리하자면", "알아보겠습니다", "여러분", "요약하면"]
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")

_LINE_TAG = re.compile(r"^\[(타깃|포맷|태그|썸네일|표지표정|훅|노랑|하늘|분홍|파랑|표|이미지\s*[:：]\s*[^\]]+)\]\s*(.*)$")
_INLINE = re.compile(r"\{(빨강|파랑)\s*[:：]\s*([^}]+)\}")
_SENT_SPLIT = re.compile(r"(?<=[.?!])\s+")


# ---------------------------------------------------------------- 원고 읽기
def parse_draft(raw: str) -> dict:
    """원고(제목 줄은 이미 뺀 본문)를 블록 목록으로 바꿉니다."""
    blocks, thumb, images, tables, sources = [], [], [], [], []
    meta = {"타깃": "", "포맷": "", "태그": [], "표지표정": ""}
    in_src, table, in_note = False, None, False
    notes = []
    for line in (raw or "").replace("\r\n", "\n").split("\n"):
        s = line.strip()
        if s.startswith("[편집메모]"):
            in_note = True  # 이 아래는 TK·작가용 메모(숫자 확인, 다른 제목 안, 썸네일 프롬프트). 최종본·검사에 안 들어감
            continue
        if in_note:
            if s.startswith("[출처]"):
                in_note = False
                in_src = True
            elif s:
                notes.append(s)
            continue
        if s.startswith("[메모]") or s.startswith("[출처]"):
            in_src = True  # 이 아래는 글 끝 출처 목록
            continue
        if in_src:
            if s:
                sources.append(s)
            continue
        if table is not None:  # [표] … [/표]
            if s.startswith("[/표]"):
                table = None
            elif s.startswith("|"):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if len(cells) >= 2:
                    hi = cells[0].startswith("*")
                    table["rows"].append({"label": cells[0].lstrip("*").strip(), "value": cells[1], "hi": hi})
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
        elif tag == "표지표정":
            meta["표지표정"] = cover_face_name(rest)
        elif tag == "타깃":
            meta["타깃"] = rest
        elif tag == "포맷":
            meta["포맷"] = rest
        elif tag == "태그":
            meta["태그"] = [t.strip().lstrip("#") for t in re.split(r"[,，]", rest) if t.strip()]
        elif tag == "표":
            table = {"type": "table", "title": rest, "rows": [], "n": len(tables) + 1}
            tables.append(table)
            blocks.append(table)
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
    return {"blocks": blocks, "thumbnail": thumb, "images": images, "tables": tables, "sources": sources, "meta": meta, "notes": notes}


def _clean(text: str) -> str:
    return _INLINE.sub(lambda m: m.group(2), text)


def plain_text(raw: str) -> str:
    """검사용: 표시·서식·표·출처를 뺀 본문 글자만."""
    return "\n".join(_clean(b["text"]) for b in parse_draft(raw)["blocks"] if b["type"] == "p")


def _paragraphs(blocks: list[dict]) -> list[list[dict]]:
    """빈 줄·그림·표로 나뉜 본문 문단(글 줄 묶음)."""
    paras, cur = [], []
    for b in blocks:
        if b["type"] == "p":
            cur.append(b)
        elif cur:
            paras.append(cur)
            cur = []
    if cur:
        paras.append(cur)
    return paras


def _has_source(text: str) -> bool:
    return any(o in text for o in SOURCE_ORGS) and any(w in text for w in SOURCE_WORDS)


def _starts_within(title: str, words: list[str], limit: int) -> str:
    for w in words:
        i = title.find(w)
        if 0 <= i < limit:
            return w
    return ""


# ---------------------------------------------------------------- 검사
def check_draft(title: str, raw: str) -> list[str]:
    """확정 규칙 위반 목록(없으면 빈 목록). 원고 작가(tools/econ_check.py)·앱 최종본이 같이 씁니다."""
    probs: list[str] = []
    d = parse_draft(raw)
    blocks = d["blocks"]
    body = plain_text(raw)
    lines = [ln for ln in body.split("\n") if ln.strip()]

    # 기획 메모
    if not d["meta"]["타깃"]:
        probs.append("[타깃] 줄이 없음 (글마다 타깃 한 명을 한 줄로)")
    if d["meta"]["포맷"] not in FORMATS:
        probs.append(f"[포맷] '{d['meta']['포맷']}' (계급표형·충격 통계형·비교·순위형·생활 계산형 중 하나)")
    nt = len(d["meta"]["태그"])
    if not (TAGS_MIN <= nt <= TAGS_MAX):
        probs.append(f"[태그] {nt}개 ({TAGS_MIN}~{TAGS_MAX}개)")

    # 분량
    n = len(body.replace("\n", ""))
    if not (BODY_MIN <= n <= BODY_MAX):
        probs.append(f"본문 글자 수 {n}자 (공백 포함 {BODY_MIN:,}~{BODY_MAX:,}자)")

    # 제목
    if not title:
        probs.append("제목 없음")
    else:
        if not _starts_within(title, TITLE_TARGET_WORDS, TITLE_HEAD):
            probs.append(f"제목 앞 {TITLE_HEAD}자 안에 타깃(20대·공무원·40대 가장 등)이 없음")
        if not _starts_within(title, TITLE_MONEY_WORDS, TITLE_HEAD):
            probs.append(f"제목 앞 {TITLE_HEAD}자 안에 돈 키워드(월급·순자산·대출·집값·연금·생활비 등)가 없음")
        if "," not in title[:TITLE_HEAD + 2]:
            probs.append("제목 공식 '[타깃], [돈 키워드] …' 의 쉼표가 없음")
        if not any(e in title for e in TITLE_ENDINGS):
            probs.append("제목에 '이정도였나 / 보니 / 계산해보니' 가 없음")
        if not re.search(r"ㄷㄷ;;\s*$", title):
            probs.append("제목 끝이 'ㄷㄷ;;' 가 아님")

    # 썸네일
    tlen = len(" ".join(d["thumbnail"]))
    if not d["thumbnail"]:
        probs.append("[썸네일] 줄이 없음")
    elif not (THUMB_MIN <= tlen <= THUMB_MAX):
        probs.append(f"썸네일 글자 {tlen}자 ({THUMB_MIN}~{THUMB_MAX}자, 핵심 숫자나 타깃 한 단어만)")

    # 첫 줄·첫 세 문장
    first = next((b for b in blocks if b["type"] == "p"), None)
    if not first or first.get("style") != "훅":
        probs.append("본문 첫 줄이 [훅] 이 아님")
    first3 = _SENT_SPLIT.split(" ".join(lines[:3]))[:3]
    if not re.search(r"\d", " ".join(first3)):
        probs.append("첫 세 문장 안에 숫자가 없음 (가장 충격적인 숫자를 첫 세 문장 안에)")

    # 출처: 본문 2번째 문단 1회(2026-12-19 TK: 글 끝 출처 목록은 뺌)
    paras = _paragraphs(blocks)
    second = " ".join(_clean(b["text"]) for b in paras[1]) if len(paras) > 1 else ""
    if not _has_source(second):
        probs.append("본문 2번째 문단에 출처(기관 + 자료명)가 없음")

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
    if lines and not re.search(r"까[?.]?\s*$", lines[-1]):
        probs.append("마지막 문장이 '~지 않을까' 여운·질문이 아님")

    # 표정 그림 4장 + 자리
    if not 2 <= len(d["images"]) <= 6:  # 2026-12-24: 12/28 주부터 글마다 2~4장(원고대로), 최대 6장
        probs.append(f"그림 {len(d['images'])}장 (2~6장)")
    for im in d["images"]:
        if (im.get("prop") or "").strip().startswith("Scene:"):
            continue
        if im["expr"] not in EXPRESSIONS or im["expr"] == "기본":
            probs.append(f"모르는 표정 '{im['expr']}' (놀람·계산기·울음·흐뭇, 필요하면 자신감)")
    probs += _check_image_places(blocks)

    # 표 1개
    if len(d["tables"]) != 1:
        probs.append(f"표(계급표·막대 비교) {len(d['tables'])}개 (1개)")
    for t in d["tables"]:
        if len(t["rows"]) < 2:
            probs.append(f"표 '{t['title']}' 줄이 {len(t['rows'])}개 (2줄 이상)")

    # 말투
    for pat in DIALECT_PATTERNS:
        m = re.search(pat, body, flags=re.M)
        if m:
            probs.append(f"사투리 표현 '{m.group(0).strip()}' (사투리 금지)")
    tail = "\n".join(lines[-3:])
    for pat in SIGNOFF_PATTERNS:
        m = re.search(pat, tail)
        if m:
            probs.append(f"맺음 인사 '{m.group(0)}' (고정 맺음 인사 금지)")
            break
    for w in BANNED_PHRASES:
        if w in body:
            probs.append(f"쓰지 않는 말 '{w}'")
    if EMOJI_RE.search(body + title):
        probs.append("이모지가 있음")
    for line in lines:
        if line.startswith(("#", "- ", "* ", "> ")) or re.match(r"^\d+\.\s", line):
            probs.append(f"소제목·목록·인용 표시 '{line[:20]}'")
            break
    return probs


def _check_image_places(blocks: list[dict]) -> list[str]:
    """놀람은 '와..' 직후, 계산기는 '흠...' 옆, 울음은 '게다가'(나쁜 숫자) 뒤, 흐뭇은 '개인적으로는'(조건별 가이드) 옆."""
    probs = []
    seq = []  # (종류, 값) — 글 줄은 신호어 이름, 그림은 표정
    for b in blocks:
        if b["type"] == "p":
            t = _clean(b["text"])
            sig = next((w for w in SIGNALS if t.startswith(w)), "")
            seq.append(("p", sig))
        elif b["type"] == "img":
            seq.append(("img", b["expr"].replace("계산기고민", "계산기")))

    def idx_sig(w):
        return next((i for i, (k, v) in enumerate(seq) if k == "p" and v == w), -1)

    def idx_img(e):
        return next((i for i, (k, v) in enumerate(seq) if k == "img" and v == e), -1)

    def near(i, j, span):  # 그림 i 가 신호어 줄 j 의 앞뒤 span 칸 안
        return i >= 0 and j >= 0 and abs(i - j) <= span

    wa, hm, gd, gr, my = (idx_sig(w) for w in ("와..", "흠...", "게다가", "그렇다고", "개인적으로는"))
    i = idx_img("놀람")
    if i < 0 or wa < 0 or not (wa < i <= wa + 3):
        probs.append("놀람 그림이 '와..' 바로 뒤에 없음")
    i = idx_img("계산기")
    if i >= 0 and not near(i, hm, 3):
        probs.append("계산기 그림이 '흠...' 옆에 없음")
    i = idx_img("울음")
    if i < 0 or gd < 0 or not (gd < i and (gr < 0 or i < gr)):
        probs.append("울음 그림이 '게다가'(나쁜 숫자) 뒤, '그렇다고' 앞에 없음")
    i = idx_img("흐뭇")
    if i < 0 or not near(i, my, 2):
        probs.append("흐뭇 그림이 '개인적으로는'(조건별 가이드) 옆에 없음")
    return probs


# ---------------------------------------------------------------- 그림
def _write_hidden(path: str, text: str) -> None:
    """앱만 쓰는 표시 파일(.ai 표시·images.json)은 숨김 파일로 둔다(2026-12-20 TK: 그림 폴더를 열면 그림만 보이게).
    숨김 파일은 윈도우에서 'w' 로 다시 열 수 없어서 지우고 새로 만든다."""
    if os.path.exists(path):
        os.remove(path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    _hide(path)


def _hide(path: str) -> None:
    try:
        import ctypes
        ctypes.windll.kernel32.SetFileAttributesW(str(path), 0x02)  # FILE_ATTRIBUTE_HIDDEN
    except Exception:
        pass


def _out_dir(article_id: str) -> tuple[str, str]:
    rel = f"{OUT_ROOT_REL}/{article_id}"
    return os.path.join(BASE_DIR, *rel.split("/")), "/" + rel


def _font(path: str, size: int):
    from PIL import ImageFont
    return ImageFont.truetype(path, size)


def _gamja_face(px: int):
    """기본 그림에서 모자 쓴 얼굴 부분만 잘라 정사각형 px 크기로(배경은 투명 아님, 썸네일 구석용)."""
    from PIL import Image, ImageDraw
    im = Image.open(os.path.join(CHAR_DIR, "0_기본.jpg")).convert("RGBA")
    face = im.crop((170, 50, 890, 770)).resize((px, px))  # 2026-12-19 확정 그림(B안) 기준: 모자 + 얼굴
    mask = Image.new("L", (px, px), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, px - 1, px - 1], fill=255)
    return face, mask


# 2026-12-20 TK 확정: 표지 감자군은 박스 안 오른쪽 아래(예전 크기의 80%), 표정은 글 분위기에 맞춰 고름(원고 [표지표정]).
COVER_FACES = {  # 표정 → (그림 파일, 얼굴 부분 자르기 범위 1024 기준)
    "놀람": ("1_놀람.jpg", (100, 0, 930, 640)),
    "계산기": ("3_계산기고민.jpg", (150, 120, 1020, 700)),
    "울음": ("4_울음.jpg", (150, 0, 880, 620)),
}
COVER_FACE_DEFAULT = "놀람"


def cover_face_name(name: str) -> str:
    name = (name or "").strip().replace("고민", "")
    return name if name in COVER_FACES else COVER_FACE_DEFAULT


def make_thumbnail(lines: list[str], out_path: str, size: int = 1080, face: str = "", char_img=None) -> str:
    """썸네일 틀: 크림색 배경 + 두꺼운 검은 테두리 박스 + 박스 안 정중앙 검은 지마켓산스 제목.
    2026-12-20 TK: 웃는 감자군이 놀리는 느낌 → 자리는 오른쪽 아래 그대로, 표정을 글마다 고르고 크기는 80%.
    돈 안 드는 로컬 그림(이미 있는 캐릭터 표정 그림을 잘라 씀)."""
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (size, size), BG_COLOR)
    d = ImageDraw.Draw(img)
    lines = [ln for ln in lines if ln][:2] or ["감자군의 경제"]
    if len(lines) == 1 and len(lines[0]) > 7 and " " in lines[0]:  # 한 줄이 길면 띄어쓰기에서 두 줄로
        words = lines[0].split(" ")
        if re.fullmatch(r"[ㄷㅋㅠ?!;.~]+", words[-1]):
            cut = max(1, len(words) - 1)  # 마지막 낱말이 'ㄷㄷ' 같은 감탄이면 그것만 둘째 줄로
        else:  # 2026-12-20: '1시간에 18만 / 원?'처럼 한 낱말만 떨어지지 않게 두 줄 길이를 비슷하게
            cut = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(" ".join(words[k:]))))
        lines = [" ".join(words[:cut]), " ".join(words[cut:])]
    font_path = FONT_THUMB if os.path.exists(FONT_THUMB) else FONT_BOLD
    inset, line_w = int(size * 0.06), int(size * 0.014)
    box = [inset, inset, size - inset, size - inset]
    d.rectangle(box, outline="#111111", width=line_w)
    # 2026-12-20 TK: 빼꼼은 별로 → 박스 안 오른쪽 아래 전신으로 되돌리고 크기는 예전(24%)의 80%. 표정은 글 분위기대로.
    px = int(size * 0.24 * 0.8)
    mm = inset + line_w + int(size * 0.01)
    if char_img is not None:  # 2026-12-22 시안: 본문 장면 그림에서 딴 감자군(투명 배경 RGBA)을 같은 자리·크기 안에 맞춰 넣음
        c = char_img.convert("RGBA")
        k = min(px * 0.9 / c.width, px * 0.95 / c.height)
        c = c.resize((max(1, int(c.width * k)), max(1, int(c.height * k))), Image.LANCZOS)
        img.paste(c, (size - mm - c.width, size - mm - c.height), c)
    else:
        fname = COVER_FACES[cover_face_name(face)][0]
        pic = Image.open(os.path.join(CHAR_DIR, fname)).convert("RGB").resize((px, px), Image.LANCZOS)
        ref = pic.getpixel((2, 2))
        mask = Image.new("L", pic.size, 0)
        mask.putdata([0 if sum((c[i] - ref[i]) ** 2 for i in range(3)) < 22 ** 2 else 255 for c in pic.getdata()])
        img.paste(pic, (size - px - mm, size - px - mm), mask)
    # 제목: 박스 안 세로·가로 정중앙(실제 글자 잉크 범위 기준)
    bw, bh = box[2] - box[0], box[3] - box[1]
    max_w = bw - int(size * 0.12)
    fsize = int(size * 0.2)
    while fsize > 40:
        font = _font(font_path, fsize)
        if all(d.textlength(ln, font=font) <= max_w for ln in lines) and fsize * 1.25 * len(lines) <= bh * 0.7:
            break
        fsize -= 4
    lh = int(fsize * 1.25)
    boxes = [d.textbbox((0, 0), ln, font=font) for ln in lines]
    top = boxes[0][1]
    bottom = lh * (len(lines) - 1) + boxes[-1][3]
    y = box[1] + (bh - (bottom - top)) / 2 - top
    for ln, bb in zip(lines, boxes):
        tw = bb[2] - bb[0]
        d.text((box[0] + (bw - tw) / 2 - bb[0], y), ln, font=font, fill="#111111")
        y += lh
    img.save(out_path, "JPEG", quality=86)
    return out_path

def make_table_image(table: dict, out_path: str, width: int = 1080) -> str:
    """'숫자는 이미지 표로 한 번 더': 계급표 모양 표 그림. * 줄은 빨갛게 강조. 그림에 숫자가 들어가니 원고 숫자 그대로만.
    2026-12-19 TK: 항목 이름과 숫자가 겹침 → 가장 긴 항목·숫자에 맞춰 글자를 줄이고, 그래도 안 되면 숫자를 아랫줄로."""
    from PIL import Image, ImageDraw

    rows = table["rows"] or [{"label": "-", "value": "-", "hi": False}]
    # ⟦ ⟧(발표 후 바꿀 숫자 표시)는 글꼴에 없어 네모로 나옴 → 그림에서는 뺌(원고에는 그대로 남음)
    rows = [dict(r, label=r["label"].replace("⟦", "").replace("⟧", ""), value=r["value"].replace("⟦", "").replace("⟧", "")) for r in rows]
    pad, th, gap = 48, 132, 40
    inner = width - pad * 2 - 60
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    ls, vs = 42, 46
    while True:
        lf, vf = _font(FONT_MED, ls), _font(FONT_BOLD, vs)
        lw = max(probe.textlength(r["label"], font=lf) for r in rows)
        vw = max(probe.textlength(r["value"], font=vf) for r in rows)
        if lw + vw + gap <= inner or ls <= 32:
            break
        ls, vs = ls - 2, vs - 2
    two_line = lw + vw + gap > inner
    if two_line:  # 한 줄에 안 들어감 → 항목 위, 숫자 아래(오른쪽 정렬). 너무 길면 글자를 더 줄임
        ls, vs = 40, 44
        while True:
            lf, vf = _font(FONT_MED, ls), _font(FONT_BOLD, vs)
            if (max(probe.textlength(r["label"], font=lf) for r in rows) <= inner
                    and max(probe.textlength(r["value"], font=vf) for r in rows) <= inner) or ls <= 24:
                break
            ls, vs = ls - 2, vs - 2
    rh = (ls + vs + 50) if two_line else max(ls, vs) + 58
    h = pad * 2 + th + rh * len(rows)
    img = Image.new("RGB", (width, h), "#ffffff")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width - 1, h - 1], outline="#000000", width=10)
    tf = _font(FONT_BOLD, 50)
    title = table["title"] or "표"
    while d.textlength(title, font=tf) > width - pad * 2 and tf.size > 26:
        tf = _font(FONT_BOLD, tf.size - 2)
    d.text(((width - d.textlength(title, font=tf)) / 2, pad + 30), title, font=tf, fill="#111111")
    y = pad + th
    for i, r in enumerate(rows):
        bg = "#fff0ee" if r["hi"] else ("#f3f3f3" if i % 2 else "#ffffff")
        d.rectangle([pad, y, width - pad, y + rh - 6], fill=bg)
        color = "#e8261d" if r["hi"] else "#222222"
        w = d.textlength(r["value"], font=vf)
        if two_line:
            d.text((pad + 30, y + 16), r["label"], font=lf, fill=color)
            d.text((width - pad - 30 - w, y + 16 + ls + 12), r["value"], font=vf, fill=color)
        else:
            d.text((pad + 30, y + (rh - 6 - ls) / 2 - 4), r["label"], font=lf, fill=color)
            d.text((width - pad - 30 - w, y + (rh - 6 - vs) / 2 - 4), r["value"], font=vf, fill=color)
        y += rh
    img.save(out_path, "PNG", optimize=True)
    return out_path


def _ai_character(expr: str, prop: str, out_path: str) -> bool:
    """캐릭터 시트를 기준 그림으로 넣어 OpenAI 편집 API 로 1장 만듭니다(앱의 다른 채널과 같은 OPENAI_API_KEY).
    키가 없으면(목업) False — 부른 쪽이 기본 표정 그림을 씁니다."""
    import image_gen

    if image_gen.USE_MOCK:
        return False
    ref = os.path.join(CHAR_DIR, "0_기본.jpg")
    prompt = full_prompt(expr, prop)
    if YANG_DESC in prompt:  # 감자양이 나오는 장면은 감자군+감자양 기준 그림을 같이 넣음
        ref = _yang_ref()
        prompt = prompt.replace("drawn exactly like the reference image", "drawn exactly like the LEFT character of the reference image")
    imgs = image_gen._call_gpt_image_edit(ref, prompt, n=1, size="1024x1024", quality="medium")
    if not imgs:
        return False
    scale = SCENE_SCALE if (prop or "").strip().startswith("Scene:") else CHAR_SCALE
    shrink_to_canvas(imgs[0], scale).save(out_path, "JPEG", quality=88)
    return True


CHAR_SCALE = 0.70  # 2026-12-19 TK: 감자군이 화면을 꽉 채움 → 지금의 70% 크기로, 남는 곳은 크림 배경


def shrink_to_canvas(img, scale: float = CHAR_SCALE):
    """AI 그림을 scale 배로 줄여 같은 크기 크림색 판 가운데에 놓는다(프롬프트만으로는 크기가 들쭉날쭉해서 확실히 맞춤)."""
    from PIL import Image
    img = img.convert("RGB")
    w, h = img.size
    small = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    # 그림 자체의 배경색으로 채워 경계가 안 보이게: 테두리 점들 중 크림색에 가까운 것만 평균(효과선이 닿아 있으면 그 점은 뺌)
    ref = tuple(int(BG_COLOR[i:i + 2], 16) for i in (1, 3, 5))
    edge = [img.getpixel((x, y)) for x in range(2, w - 2, 16) for y in (2, h - 3)] + \
           [img.getpixel((x, y)) for y in range(2, h - 2, 16) for x in (2, w - 3)]
    near = [c for c in edge if sum((c[i] - ref[i]) ** 2 for i in range(3)) < 30 ** 2]
    bg = tuple(sum(c[i] for c in near) // len(near) for i in range(3)) if near else ref
    canvas = Image.new("RGB", (w, h), bg)
    canvas.paste(small, ((w - small.width) // 2, (h - small.height) // 2))
    return canvas


def prepare_images(article_id: str, raw: str, use_ai: bool = False, redo: bool = True) -> dict:
    """썸네일 1장 + 표 그림 + 캐릭터 4장을 글 폴더에 글 순서대로 번호 붙여 둡니다.
    썸네일·표는 원고가 바뀌면 같이 바뀌어야 해서 매번 다시 만듭니다(로컬 그림, 돈 안 듦).
    캐릭터는 이미 있으면 그대로(AI 로 만든 그림을 덮지 않음). 기본은 캐릭터 시트 표정 그림 복사, use_ai=True 면 AI 로 새로."""
    d = parse_draft(raw)
    out_dir, url_dir = _out_dir(article_id)
    os.makedirs(out_dir, exist_ok=True)
    info = {"folder": out_dir, "thumbnail": "", "images": [], "tables": [], "ai_used": 0}
    make_thumbnail(d["thumbnail"], os.path.join(out_dir, "00_썸네일.jpg"), face=d["meta"].get("표지표정", ""), char_img=_cover_char(out_dir))
    info["thumbnail"] = f"{url_dir}/00_썸네일.jpg"
    order = 0
    for b in d["blocks"]:
        if b["type"] == "table":
            order += 1
            fname = f"{order:02d}_표.png"
            make_table_image(b, os.path.join(out_dir, fname))
            info["tables"].append({"url": f"{url_dir}/{fname}", "title": b["title"]})
        elif b["type"] == "img":
            order += 1
            fname = f"{order:02d}_{b['expr']}.jpg"
            path = os.path.join(out_dir, fname)
            if not os.path.exists(path):
                done = False
                if use_ai:
                    try:
                        done = _ai_character(b["expr"], b["prop"], path)
                    except Exception as e:  # API 실패 → 기본 그림으로
                        print(f"[econ] AI 그림 실패({b['expr']}): {e}")
                    info["ai_used"] += 1 if done else 0
                if not done:
                    shutil.copyfile(os.path.join(CHAR_DIR, EXPRESSIONS.get(b["expr"], "0_기본.jpg")), path)
            info["images"].append({"url": f"{url_dir}/{fname}", "expr": b["expr"], "scene": b["scene"], "prop": b["prop"]})
    _write_hidden(os.path.join(out_dir, "images.json"), json.dumps(info, ensure_ascii=False, indent=1))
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
        t = f'<b><span style="color:#000000; background-color:{HL[st]};">{t}</span></b>'
    elif st == "파랑":
        t = f'<b><span style="color:{BLUE};">{t}</span></b>'
    else:
        t = f'<span style="color:#000000;">{t}</span>'  # 네이버가 <p> 색을 무시해도 글자는 검정으로
    return f'<p style="{P_STYLE}">{t}</p>'


def build_final_html(raw: str, title: str, article_id: str, use_ai: bool = False, related: list | None = None) -> tuple[str, dict]:
    """네이버 붙여넣기용 통글 HTML. 썸네일 → 본문(표 그림·감자군 4장이 표시 자리에) → 출처 목록 → 태그 메모."""
    d = parse_draft(raw)
    info = prepare_images(article_id, raw, use_ai=use_ai)
    parts = [f'<p style="text-align:center;"><img class="seo-cover-img" src="{info["thumbnail"]}" alt="{html.escape(title)}" style="max-width:100%;"></p>']
    imgs, tabs = iter(info["images"]), iter(info["tables"])
    # 2026-12-19 TK: 네이버에 붙여넣으면 줄이 다닥다닥 → 문장 사이 빈 줄 1개, 문단·그림 사이 빈 줄 2개.
    # 네이버 에디터는 줄간격 스타일을 잘 안 살리므로 빈 문단(<p>&nbsp;</p>)으로 띄운다.
    spacer = f'<p style="{P_STYLE}">&nbsp;</p>'

    def pad(n):  # 끝에 빈 줄이 n개가 되게 맞춤(이미 더 많으면 그대로)
        have = 0
        for x in reversed(parts):
            if x != spacer:
                break
            have += 1
        parts.extend([spacer] * max(0, n - have))

    pad(SPACE_BLOCK)
    for b in d["blocks"]:
        if b["type"] == "gap":
            pad(SPACE_BLOCK)
        elif b["type"] in ("img", "table"):
            src = next(imgs, None) if b["type"] == "img" else next(tabs, None)
            if src:
                pad(SPACE_BLOCK)
                if b["type"] == "img" and src["expr"].startswith(TABLE_SLOTS):
                    # 2026-12-29: 따로 만든 표·계급도 그림을 [이미지:표]/[이미지:계급도] 칸에 그대로 넣은 경우 — 표처럼 꽉 차게
                    parts.append(f'<p style="text-align:center;"><img src="{src["url"]}" alt="{html.escape(src["expr"])}" style="max-width:100%;"></p>')
                elif b["type"] == "img":
                    parts.append(f'<p style="text-align:center;"><img src="{src["url"]}" alt="감자군 {html.escape(src["expr"])}" style="max-width:70%;"></p>')
                else:
                    parts.append(f'<p style="text-align:center;"><img src="{src["url"]}" alt="{html.escape(src["title"])}" style="max-width:100%;"></p>')
                pad(SPACE_BLOCK)
        else:
            parts.append(_para(b))
            pad(SPACE_LINE)
    if related:  # 같이 보면 좋은 글: N살림노트처럼 주소만 한 줄씩, 가운데, 사이 빈 줄
        parts.append(f'<p style="{P_STYLE}">&nbsp;</p>')
        parts.append('<p style="text-align:center; margin:0; line-height:1.9; font-size:16px; color:#000000;"><b>같이 보면 좋은 글</b></p>')
        for i, r in enumerate(related):
            if i:
                parts.append('<p style="text-align:center; margin:0;">&nbsp;</p>')
            u = html.escape(r["url"])  # 2026-12-19 TK: 링크 없이 주소 글자만(네이버에서 Enter 치면 링크카드로)
            parts.append(f'<p style="text-align:center; margin:0; line-height:1.9; font-size:15px; color:#000000;">{u}</p>')
    # 2026-12-19 TK: 글 끝 출처 목록은 최종본에 넣지 않음(본문 2번째 문단의 출처 한 줄만). [출처] 아래 내용은 편집 메모로만 남음
    info["problems"] = check_draft(title, raw)
    info["sources"] = d["sources"]
    info["tags"] = d["meta"]["태그"]
    return "\n".join(parts), info


# ---------------------------------------------------------------- 편집 화면: 그림 칸 목록·1장씩 만들기
TABLE_SLOTS = ("표", "계급도", "티어표")  # 이 이름으로 시작하는 그림 칸 = 받은 표 그림(AI 로 만들지 않음, 최종본에서 폭 100%)


def _image_files(d: dict) -> list[str]:
    """prepare_images 와 같은 규칙의 캐릭터 그림 파일 이름(글 순서 번호)."""
    names, order = [], 0
    for b in d["blocks"]:
        if b["type"] == "table":
            order += 1
        elif b["type"] == "img":
            order += 1
            names.append(f"{order:02d}_{b['expr']}.jpg")
    return names


def slot_list(article_id: str, raw: str, title: str = "") -> dict:
    """편집 화면 ② 칸: 그림마다 표정·장면·전체 프롬프트·지금 파일(있으면)."""
    d = parse_draft(raw)
    out_dir, url_dir = _out_dir(article_id)
    slots = []
    for im, fname in zip(d["images"], _image_files(d)):
        path = os.path.join(out_dir, fname)
        meta_path = path + ".ai"
        slots.append({
            "n": im["n"], "expr": im["expr"], "scene": im["scene"], "prompt": full_prompt(im["expr"], im["prop"]),
            "url": (f"{url_dir}/{fname}?v={int(os.path.getmtime(path))}" if os.path.exists(path) else ""),
            "ai": os.path.exists(meta_path),
        })
    cover = os.path.join(out_dir, "00_썸네일.jpg")
    cover_url = f"{url_dir}/00_썸네일.jpg?v={int(os.path.getmtime(cover))}" if os.path.exists(cover) else ""
    return {"slots": slots, "thumbnail": d["thumbnail"], "cover_face": cover_face_name(d["meta"].get("표지표정", "")), "cover_faces": list(COVER_FACES), "cover_url": cover_url, "meta": d["meta"], "tables": len(d["tables"]),
            "problems": check_draft(title, raw) if raw else []}


def generate_one(article_id: str, raw: str, n: int) -> tuple[bool, str]:
    """그림 칸 n(1부터)을 AI 로 1장 만든다(유료, 앱의 OpenAI 키). 기준 그림 0_기본.jpg 를 같이 넣는다."""
    d = parse_draft(raw)
    files = _image_files(d)
    if not (1 <= n <= len(d["images"])):
        return False, "그림 칸 번호가 없어요"
    im, fname = d["images"][n - 1], files[n - 1]
    if im["expr"].startswith(TABLE_SLOTS):
        return False, f"{n}번은 받은 표 그림 칸이라 새로 만들지 않아요"
    out_dir, _ = _out_dir(article_id)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, fname)
    try:
        ok = _ai_character(im["expr"], im["prop"], path)
    except Exception as e:
        return False, f"그림을 만들지 못했어요: {e}"
    if not ok:
        return False, "OpenAI 키가 없어 그림을 만들지 않았어요(목업 모드)"
    _write_hidden(path + ".ai", "")
    return True, f"{n}번 그림({im['expr']})을 만들었어요"


def generate_missing(article_id: str, raw: str) -> tuple[int, list[str]]:
    """그림 일괄 만들기: 아직 AI 로 안 만든 칸만 차례로 1장씩 만든다(이미 만든 칸은 돈 들지 않게 건너뜀).
    모든 칸이 이미 만들어졌으면 아무것도 안 한다 — 다시 뽑을 칸은 칸별 '다시 만들기'로."""
    info = slot_list(article_id, raw)
    made, errors = 0, []
    for s in info["slots"]:
        if s["ai"]:
            continue
        ok, msg = generate_one(article_id, raw, s["n"])
        if ok:
            made += 1
        else:
            errors.append(f"{s['n']}번: {msg}")
            if "목업" in msg:
                break
    return made, errors


def set_thumbnail_text(raw: str, text: str) -> str:
    """원고의 [썸네일] 줄을 새 문구로 바꾼다(없으면 [태그]/[포맷] 뒤 또는 맨 앞에 넣음). 본문은 그대로."""
    text = " ".join((text or "").split())
    lines = (raw or "").replace("\r\n", "\n").split("\n")
    for i, ln in enumerate(lines):
        if ln.strip().startswith("[썸네일]"):
            lines[i] = f"[썸네일] {text}"
            return "\n".join(lines)
    at = 0
    for i, ln in enumerate(lines):
        if ln.strip().startswith(("[타깃]", "[포맷]", "[태그]")):
            at = i + 1
    lines.insert(at, f"[썸네일] {text}")
    return "\n".join(lines)


def set_cover_face(raw: str, face: str) -> str:
    """원고의 [표지표정] 줄을 바꾼다(없으면 [썸네일] 줄 바로 뒤에 넣음)."""
    face = cover_face_name(face)
    lines = (raw or "").replace("\r\n", "\n").split("\n")
    for i, ln in enumerate(lines):
        if ln.strip().startswith("[표지표정]"):
            lines[i] = f"[표지표정] {face}"
            return "\n".join(lines)
    at = next((i + 1 for i, ln in enumerate(lines) if ln.strip().startswith("[썸네일]")), 0)
    lines.insert(at, f"[표지표정] {face}")
    return "\n".join(lines)


COVER_CHAR_FILE = "_표지감자군.png"  # 2026-12-22 TK 확정: 본문 장면에서 딴 감자군(있으면 표지에 이걸 씀, 없으면 표정 그림)


def _cover_char(out_dir: str):
    from PIL import Image
    p = os.path.join(out_dir, COVER_CHAR_FILE)
    return Image.open(p) if os.path.exists(p) else None


def remake_cover(article_id: str, raw: str) -> str:
    """표지(00_썸네일.jpg)만 지금 원고의 [썸네일] 문구로 다시 그린다(로컬, 0원). 최종본은 같은 파일을 쓰므로 바로 바뀜."""
    d = parse_draft(raw)
    out_dir, _ = _out_dir(article_id)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "00_썸네일.jpg")
    make_thumbnail(d["thumbnail"], path, face=d["meta"].get("표지표정", ""), char_img=_cover_char(out_dir))
    return path

# 2026-12-21 TK: 대시보드에서 글마다 발행 날짜·시간을 바꿈 → 원고 편집메모의 '발행 요일 M/D HH:MM' 줄을 고친다.
_PUB_RE = re.compile(r"발행\s*[월화수목금토일]?\s*\d{1,2}/\d{1,2}(?:\s*\d{1,2}:\d{2})?(?:\s*\([^)]*\))?")
WEEKDAYS = "월화수목금토일"


def publish_label(date_str: str, hhmm: str) -> str:
    """'2026-12-22', '12:10' → '화 12/22 12:10'"""
    from datetime import datetime as _dt
    d = _dt.strptime(date_str, "%Y-%m-%d")
    return f"{WEEKDAYS[d.weekday()]} {d.month}/{d.day} {hhmm}"


def set_publish_note(raw: str, date_str: str, hhmm: str) -> str:
    new = "발행 " + publish_label(date_str, hhmm)
    text = (raw or "").replace("\r\n", "\n")
    head, sep, note = text.partition("[편집메모]")
    if sep and _PUB_RE.search(note):
        return head + sep + _PUB_RE.sub(new, note, count=1)
    if sep:
        return head + sep + "\n" + new + note if not note.startswith("\n") else head + sep + "\n" + new + note
    return text.rstrip("\n") + "\n\n[편집메모]\n" + new + "\n"


def read_publish_note(raw: str):
    """원고 편집메모의 발행 줄 → (M, D, 'HH:MM' 또는 '')"""
    note = (raw or "").partition("[편집메모]")[2]
    m = re.search(r"발행\s*[월화수목금토일]?\s*(\d{1,2})/(\d{1,2})(?:\s*(\d{1,2}:\d{2}))?", note)
    return (int(m.group(1)), int(m.group(2)), m.group(3) or "") if m else None
