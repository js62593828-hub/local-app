# -*- coding: utf-8 -*-
"""W카앤홈(wp_garage) 원고 검사 — tools/garage_rules.md 중 기계로 셀 수 있는 것. (tools/wp_check.py 를 복제·변경)

사용: python -X utf8 tools/garage_check.py <원고 파일 또는 폴더> [--research 폴더] [--photos 폴더] [--final] [--keyword 키워드] [--out 결과.md]
- 파일 이름: [_test_]<MMDD>_<순번>_<H|V|M|X>_<짧은이름>.md . *.facts.md 는 건너뛴다.
- 구조: 본문 → '[메모]' 한 줄 → 메타데이터.
- --research: 있으면 본문의 가격이 research 의 '일반 판매가' 와 같은지 본다.
- --photos: 있으면 '직접 사진:' 줄의 파일이 그 폴더에 있는지 본다.
- --final(넣기 전): '[쿠팡링크' 가 남아 있으면 위반.
- 위반이 1개라도 있으면 종료 코드 1. 파일만 읽는다."""
import argparse
import json
import os
import re
import sys

BANNED_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "garage_banned.json")

NAME_RX = re.compile(r"^(?:_test_)?(\d{4})_(\d+)_([HVMX])_(.+)\.md$")
RANGES = {"H": (2500, 4000, 5, 7), "V": (3000, 4500, 6, 9), "M": (2500, 4000, 5, 7), "X": (2000, 3500, 5, 7)}
LINK_COUNT = {"H": (0, 1), "V": (1, 3), "M": (0, 2), "X": (0, 0)}
CATEGORIES = ("자동차 소모품", "경고등·고장", "전기차", "집 수리·공구")
MAX_BODY_IMAGES = 5
FAQ_RANGE = (3, 5)
META_LABELS = ["메타 디스크립션", "카테고리 제안", "글 유형", "태그 제안", "표지 배지", "표지 1줄", "표지 2줄", "표지 보조",
               "표지 장면", "대표 이미지(표지) alt 텍스트 제안", "본문 이미지 alt 텍스트 제안"]
PHOTO_EXTS = (".jpg", ".jpeg", ".png", ".webp")
MEMO_MARK = "[메모]"
CARD_MARK = " ‖카드‖ "
DATE_RX = re.compile(r"\d{1,2}\s*월\s*\d{1,2}\s*일")
PRICE_RX = re.compile(r"(\d[\d,]*)\s*원")
LINK_LINE_RX = re.compile(r"^[ \t]*링크[ \t]*[:：]")
BASE_LINE_RX = re.compile(r"^\(\d{1,2}월 \d{1,2}일 기준 · .+바탕으로 정리\)$")
SEP_ROW_RX = re.compile(r"^\s*\|?[\s:|-]*-{3,}[\s:|-]*\|?\s*$")
IMAGE_LINE_RX = re.compile(r'^\s*"##\s*(.+?)"\s*(?:→|->)\s*(.*)$')
PHOTO_LINE_RX = re.compile(r'^\s*직접 사진\s*[:：]\s*(.+?)\s*(?:→|->)\s*"##\s*(.+?)"\s*$')
SOURCE_LINE_RX = re.compile(r"^\s*규격 출처\s*[:：]\s*(.*)$")
UNIT_RX = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)\s*(mm|Ah|AH|인치|psi|PSI|CCA)(?![A-Za-z])")


def load_rules():
    with open(BANNED_JSON, encoding="utf-8") as f:
        return json.load(f)


def round_reviews(n):
    """리뷰 수 표기: 앞 두 자리만 남기고 내림."""
    if n < 100:
        return n
    s = str(n)
    return int(s[:2] + "0" * (len(s) - 2))


def load_research_dir(folder):
    out = {}
    if folder and os.path.isdir(folder):
        for fn in sorted(os.listdir(folder)):
            if re.fullmatch(r"[A-Za-z0-9]+\.md", fn):
                text = open(os.path.join(folder, fn), encoding="utf-8").read()
                prices = set()
                for ln in re.findall(r"^-\s*일반 판매가\s*[:：](.*)$", text, re.M):
                    prices.update(int(m.replace(",", "")) for m in PRICE_RX.findall(ln))
                out[fn[:-3]] = {"prices": prices, "text": text}
    return out


def md_strip(s):
    s = re.sub(r"\*\*", "", s)
    s = re.sub(r"^\s*(?:#{1,6}|>|[-*+])\s+", "", s)
    return s.replace("|", "")


def count_chars(body_lines):
    return sum(len(re.sub(r"\s+", "", md_strip(ln))) for ln in body_lines
               if not (SEP_ROW_RX.match(ln) or LINK_LINE_RX.match(ln) or ln.strip().startswith("태그:")))


def sections_of(body_lines):
    """[(## 제목 또는 None(도입), 시작 줄 번호, [(번호, 줄)])]"""
    secs = [[None, 1, []]]
    for i, ln in enumerate(body_lines, 1):
        if re.match(r"^##\s+\S", ln):
            secs.append([re.sub(r"^##\s+", "", ln).strip(), i, [(i, ln)]])
        else:
            secs[-1][2].append((i, ln))
    return secs


def squash(s):
    return re.sub(r"[\s,*]+", "", s).lower()


def check_text(text, name, frame, research=None, final=False, keyword="", photos_dir="", rules=None):
    rules = rules or load_rules()
    research = research or {}
    V, W = [], []

    def v(item, line, msg): V.append((item, line, msg))
    def w(item, line, msg): W.append((item, line, msg))

    lines = text.replace("\r\n", "\n").split("\n")
    idx = [i for i, l in enumerate(lines) if l.strip() == MEMO_MARK]
    if len(idx) != 1:
        v("[메모] 줄", "-", f"'[메모]' 줄이 {len(idx)}개예요(정확히 1개)")
        body, memo, memo_base = lines, [], len(lines)
    else:
        body, memo, memo_base = lines[:idx[0]], lines[idx[0] + 1:], idx[0] + 1
    if not body or body[0].strip() != "[플랫폼:워드프레스]":
        v("맨 위 두 줄", 1, "첫 줄이 '[플랫폼:워드프레스]' 가 아니에요")
    title = ""
    tm = re.match(r"^제목\s*:\s*(\S.*)$", body[1].strip()) if len(body) > 1 else None
    if tm:
        title = tm.group(1).strip()
    else:
        v("맨 위 두 줄", 2, "둘째 줄이 '제목: …' 이 아니에요")
    if frame not in RANGES:
        v("파일 이름", "-", f"파일 이름이 '<MMDD>_<순번>_<H|V|M|X>_<짧은이름>.md' 규칙이 아니에요: {name}")
        return V, W, {"chars": 0, "h2": 0, "frame": frame, "title": title, "images": 0, "photos": 0}

    numbered = list(enumerate(body, 1))
    body_scan = [(no, "" if LINK_LINE_RX.match(l) else l) for no, l in numbered]
    scan = [(no, "" if LINK_LINE_RX.match(l) else l) for no, l in enumerate(lines, 1)]
    body_str = "\n".join(l for _, l in body_scan)

    # 분량·소제목
    lo, hi, hmin, hmax = RANGES[frame]
    nchar = count_chars(body[2:])
    h2 = [(no, l) for no, l in numbered if re.match(r"^##\s+\S", l)]
    if not lo <= nchar <= hi:
        v("글자 수", "-", f"틀 {frame} 는 공백 제외 {lo:,}~{hi:,}자인데 {nchar:,}자예요")
    if not hmin <= len(h2) <= hmax:
        v("## 개수", "-", f"틀 {frame} 는 '##' {hmin}~{hmax}개인데 {len(h2)}개예요")
    for no, l in numbered:
        if re.match(r"^#{4,}\s", l) or re.match(r"^#\s", l):
            v("소제목 종류", no, "소제목은 ## · ### 만 써요")

    # 링크·제품 섹션
    secs = sections_of(body)
    product_heads, nlink = [], 0
    for head, start, ls in secs:
        links = [(no, l) for no, l in ls if LINK_LINE_RX.match(l)]
        has_sum = any(re.match(r"^\s*한 줄 요약\s*[:：]", l) for _, l in ls)
        if head is None or head == "자주 묻는 질문":
            for no, _ in links:
                v("링크 위치", no, "도입부와 '자주 묻는 질문' 에는 '링크:' 줄을 두지 않아요")
            continue
        if not links and not has_sum:
            continue
        product_heads.append(head)
        if len(links) != 1:
            v("링크 줄 수", start, f"제품 섹션 '## {head}' 에 '링크:' 줄이 {len(links)}개예요(1개)")
            continue
        nlink += 1
        if links[0][0] != next((no for no, l in reversed(ls) if l.strip()), None):
            v("링크 위치", links[0][0], f"'## {head}' 의 '링크:' 줄이 섹션 맨 끝이 아니에요")
        if any("확인 필요" in l for _, l in ls):
            v("확인 필요 + 링크", start, f"'## {head}' 에 '확인 필요' 값이 있어 제품 링크를 넣을 수 없어요")
    lo_l, hi_l = LINK_COUNT[frame]
    if not lo_l <= nlink <= hi_l:
        v("링크 줄 수", "-", f"틀 {frame} 는 제품 링크 {lo_l}~{hi_l}개인데 {nlink}개예요")
    for no, ln in enumerate(lines, 1):
        if not LINK_LINE_RX.match(ln):
            if "[쿠팡링크" in ln:
                v("링크 형식", no, "'[쿠팡링크:상품id]' 는 '링크: ' 줄에만 써요")
            continue
        val = re.sub(r"^[ \t]*링크[ \t]*[:：][ \t]*", "", ln).strip()
        if final:
            if "[쿠팡링크" in val:
                v("[쿠팡링크 남음", no, "넣기 전에 [쿠팡링크:…] 가 바뀌지 않았어요")
            elif not (CARD_MARK in val and re.match(r"^https://(?:link\.coupang\.com|coupa\.ng)/\S+", val)) \
                    and not re.match(r"(?i)^<a\b.*</a>$", val):
                v("링크 형식", no, "링크 값이 '일반 링크 ‖카드‖ 카드 HTML' 이어야 해요")
        elif not re.fullmatch(r"\[쿠팡링크:[A-Za-z0-9]+\]", val):
            v("링크 형식", no, f"링크 값은 [쿠팡링크:상품id] 여야 해요: {val[:30]}")

    # 쓰지 않는 것
    for no, ln in scan:
        if re.match(r"^\s*가격\s*[:：]", ln):
            v("가격: 줄", no, "'가격:' 으로 시작하는 줄은 쓰지 않아요")
        if "{{SHOP" in ln:
            v("{{SHOP", no, "{{SHOP:…}} 는 쓰지 않아요")
        for r in rules["forbidden"]:
            for m in re.finditer(r["regex"], ln):
                v(r["name"], no, f"'{m.group(0)}' · {ln.strip()[:30]}")
    for no, ln in body_scan:
        if re.search(r"https?://|www\.", ln):
            v("주소", no, "본문에 주소(http…)를 쓰지 않아요")
    used = rules["used_words"]
    own = any(c in title or c in keyword for c in used["own_cars"])
    for no, ln in scan:
        for m in re.finditer(used["regex"], ln):
            (w if own else v)(used["name"], no, f"'{m.group(0)}' — 직접 해 본 표현은 사용자 차(아이오닉5·카니발)의 실제 과정에만")

    # 안전
    dp = rules["danger_parts"]
    dm = re.search(dp["regex"], body_str)
    if dm:
        if not re.search(dp["need"], body_str):
            v("안전", "-", f"'{dm.group(0)}' 이야기가 있는데 정비소(전기기술자) 안내가 없어요")
        else:
            w("안전", "-", f"'{dm.group(0)}' 은 점검까지만 쓰고 교체 방법이 없는지 읽어 보세요")
    if "배터리" in title and frame in ("M", "V") and not re.search(r"마이너스|[−\-]\s*(?:극|단자)|\([−\-]\)", body_str):
        v("배터리 단자 순서", "-", "배터리 작업 글에는 단자 순서(뗄 때 − 먼저, 붙일 때 + 먼저)를 써요")

    # 제목
    if title:
        if not 25 <= len(title) <= 40:
            v("제목", 2, f"제목은 25~40자인데 {len(title)}자예요")
        for bw in rules["title_banned"]:
            if bw in title:
                v("제목", 2, f"제목에 쓰지 않는 말 '{bw}'")
        for rx in rules["title_banned_regex"]:
            m = re.search(rx, title)
            if m:
                v("제목", 2, f"제목에 쓰지 않는 표현 '{m.group(0)}'")
        if keyword and squash(keyword) not in squash(title[:15 + title[:15].count(" ")]):
            v("제목", 2, f"제목 앞 15자 안에 키워드 '{keyword}' 가 없어요")

    # 기준일 줄·규격 안내 문장
    first_h = h2[0][0] if h2 else len(body) + 1
    if not any(BASE_LINE_RX.match(l.strip()) for l in body[2:first_h - 1]):
        v("기준일 줄", "-", "도입부에 '(○월 ○일 기준 · … 바탕으로 정리)' 줄이 없어요")
    n_notice = len(re.findall(r"연식[·ㆍ・]\s*트림에\s*따라\s*다를\s*수\s*있", body_str))
    if n_notice > 1 or (n_notice == 0 and frame == "V"):
        v("규격 안내 문장", "-", f"'같은 차종도 연식·트림에 따라 다를 수 있어요 …' 문장이 {n_notice}번이에요(글마다 1번)")
    elif n_notice == 0:
        w("규격 안내 문장", "-", "'연식·트림에 따라 다를 수 있어요' 안내 문장이 없어요(차 규격 글이면 1번 필요)")

    # 가격
    okp = set().union(*[r["prices"] for r in research.values()]) if research else set()
    for no, ln in body_scan:
        found = [int(m.replace(",", "")) for m in PRICE_RX.findall(ln)]
        if not found:
            continue
        if not (DATE_RX.search(ln) or any(DATE_RX.search(lines[j]) for j in range(max(0, no - 4), no))):
            v("기준일", no, f"가격에는 '○월 ○일 쿠팡 기준' 을 붙여요: {ln.strip()[:30]}")
        if research:
            for val in found:
                if val >= 100 and val not in okp:
                    v("research 가격", no, f"{val:,}원 은 research 일반 판매가에 없어요")

    # FAQ
    faq = next((s for s in secs if s[0] and s[0].startswith("자주 묻는 질문")), None)
    if not faq or faq[0] != "자주 묻는 질문":
        v("FAQ", "-", "'## 자주 묻는 질문' 소제목이 글자 그대로 있어야 해요")
    else:
        q = [no for no, l in faq[2] if re.match(r"^\s*Q\s*[:：]", l)]
        a = [no for no, l in faq[2] if re.match(r"^\s*A\s*[:：]", l)]
        if len(q) != len(a) or not FAQ_RANGE[0] <= len(q) <= FAQ_RANGE[1] or any(y <= x for x, y in zip(q, a)):
            v("FAQ", faq[1], f"Q {len(q)}개·A {len(a)}개예요(3~5쌍, Q 다음 A)")

    # 강조·인용구
    total = 0
    for head, start, ls in secs:
        n = sum(len(re.findall(r"\*\*[^*\n]+\*\*", l)) for _, l in ls)
        total += n
        if n > 1:
            v("강조", start, f"'{head or '도입부'}' 에 굵게(**)가 {n}개예요(섹션마다 최대 1개)")
    if not 4 <= total <= 6:
        v("강조", "-", f"굵게(**)가 글 전체 {total}개예요(4~6개)")
    if sum(1 for _, l in numbered if l.lstrip().startswith("> ")) > 1:
        v("인용구", "-", "인용구('> ')는 0~1개예요")

    # 태그 줄
    nb = [(no, l) for no, l in numbered if l.strip()]
    if not nb or not nb[-1][1].startswith("태그:"):
        v("태그 줄", "-", "본문 맨 끝 줄이 '태그:' 줄이 아니에요")
    else:
        ntag = len(re.findall(r"#[^\s#]+", nb[-1][1]))
        if ntag != 5:
            v("태그 줄", nb[-1][0], f"태그가 {ntag}개예요(5개)")

    # 메타데이터
    mtxt = {}
    for k, ln in enumerate(memo):
        m = re.match(r"^\s*([^:：\n]+?)\s*[:：]\s*(.*)$", ln)
        if m:
            mtxt.setdefault(m.group(1).strip(), (memo_base + k + 1, m.group(2).strip()))

    def mval(lab): return mtxt.get(lab, (0, ""))[1]
    def mline(lab): return mtxt.get(lab, (0, ""))[0] or "-"
    for lab in META_LABELS:
        if lab not in mtxt or (lab != "본문 이미지 alt 텍스트 제안" and not mval(lab)):
            v("메타 빠짐", mline(lab), f"메타데이터 '{lab}' 항목이 없거나 비었어요")
    desc = mval("메타 디스크립션")
    if desc and not 80 <= len(desc) <= 150:
        v("메타 길이", mline("메타 디스크립션"), f"메타 디스크립션은 80~150자인데 {len(desc)}자예요")
    if mval("카테고리 제안") and mval("카테고리 제안") not in CATEGORIES:
        v("카테고리", mline("카테고리 제안"), f"카테고리는 {' / '.join(CATEGORIES)} 중 하나(글자 그대로)예요")
    if mval("글 유형") and mval("글 유형") != "결정형":
        v("메타 값", mline("글 유형"), "글 유형은 '결정형' 글자 그대로예요")
    tg = [t for t in re.split(r"[,，、]", mval("태그 제안")) if t.strip()]
    if mval("태그 제안") and not 5 <= len(tg) <= 8:
        v("메타 길이", mline("태그 제안"), f"태그 제안은 5~8개인데 {len(tg)}개예요")
    if mval("표지 배지") and not 2 <= len(mval("표지 배지")) <= 6:
        v("메타 길이", mline("표지 배지"), "표지 배지는 2~6자예요")
    for lab in ("표지 1줄", "표지 2줄"):
        val = mval(lab)
        if val:
            plain = re.sub(r"[\[\]]", "", val)
            if len(re.findall(r"\[[^\]]+\]", val)) != 1 or not 8 <= len(plain) <= 12:
                v("메타 형식", mline(lab), f"{lab} 은 8~12자(대괄호 빼고 {len(plain)}자)이고 [대괄호] 1개예요")
    sub = mval("표지 보조")
    if sub and ("·" not in sub or not 15 <= len(sub) <= 22):
        v("메타 길이", mline("표지 보조"), f"표지 보조는 15~22자·가운뎃점 구분이에요(지금 {len(sub)}자)")

    # 직접 사진 · AI 본문 이미지
    heads = {h for h, _, _ in secs if h}
    photo_heads, nphoto, nimg = set(), 0, 0
    for k, ln in enumerate(memo):
        no = memo_base + k + 1
        if re.match(r"^\s*직접 사진\s*[:：]", ln):
            pm = PHOTO_LINE_RX.match(ln)
            if not pm:
                v("직접 사진", no, "'직접 사진: 파일이름 → \"## 소제목\"' 형식이 아니에요")
                continue
            fname, head = pm.group(1), pm.group(2).strip()
            nphoto += 1
            photo_heads.add(head)
            if head not in heads:
                v("직접 사진", no, f"소제목 '{head}' 가 본문에 없어요")
            if os.path.basename(fname) != fname or os.path.splitext(fname)[1].lower() not in PHOTO_EXTS:
                v("직접 사진", no, f"파일 이름은 폴더 없이 jpg·jpeg·png·webp 예요: {fname}")
            elif photos_dir and not os.path.isfile(os.path.join(photos_dir, fname)):
                v("직접 사진", no, f"사진 파일이 없어요: {fname}")
    for k, ln in enumerate(memo):
        no = memo_base + k + 1
        im = IMAGE_LINE_RX.match(ln)
        if not im:
            continue
        nimg += 1
        head = im.group(1).strip()
        if head not in heads:
            v("본문 이미지 줄", no, f"소제목 '{head}' 가 본문에 없어요")
        elif head in product_heads:
            v("본문 이미지 줄", no, "제품 섹션에는 AI 이미지를 두지 않아요")
        elif head in photo_heads:
            v("본문 이미지 줄", no, f"'{head}' 에는 직접 사진이 있어 AI 이미지를 두지 않아요")
        if not im.group(2).strip():
            v("본문 이미지 줄", no, "장면 설명이 비었어요")
    if nimg > MAX_BODY_IMAGES:
        v("본문 이미지 줄", "-", f"AI 본문 이미지는 최대 {MAX_BODY_IMAGES}장인데 {nimg}줄이에요")

    # 규격 출처: 줄마다 3칸, 확인한 값이 본문에 있어야 하고, 본문의 단위 숫자는 출처에 있어야 함
    sources = []
    for k, ln in enumerate(memo):
        sm = SOURCE_LINE_RX.match(ln)
        if not sm:
            continue
        parts = [p.strip() for p in sm.group(1).split("|")]
        if len(parts) != 3 or not all(parts):
            v("규격 출처", memo_base + k + 1, "'규격 출처: 부품 | 출처 종류와 위치 | 확인한 값' 3칸이 모두 있어야 해요")
            continue
        sources.append(parts)
        # 값에 여러 개가 적힐 수 있어 쉼표·/ 로 나눠 하나라도 본문에 있으면 통과
        pieces = [squash(x) for x in re.split(r"[,/·]", parts[2]) if squash(x)]
        if not any(p in squash(body_str) for p in pieces):
            w("규격 출처", memo_base + k + 1, f"확인한 값 '{parts[2]}' 이 본문에 같은 글자로 없어요(숫자가 같은지 확인)")
    if frame == "V" and not sources:
        v("규격 출처", "-", "차종별 글(V)에는 '규격 출처:' 줄이 있어야 해요")
    src_nums = {m for p in sources for m in re.findall(r"\d+(?:\.\d+)?", p[2])}
    for no, ln in body_scan:
        for m in UNIT_RX.finditer(ln):
            if m.group(1) not in src_nums:
                (v if frame == "V" else w)("출처 없는 규격", no, f"'{m.group(0)}' 에 해당하는 '규격 출처:' 값이 없어요")

    return V, W, {"chars": nchar, "h2": len(h2), "frame": frame, "title": title, "images": nimg, "photos": nphoto}


def read_keyword(path):
    facts = re.sub(r"\.md$", ".facts.md", path)
    if os.path.isfile(facts):
        m = re.match(r"^\s*키워드\s*[:：]\s*(.+)$", open(facts, encoding="utf-8").readline())
        if m:
            return m.group(1).strip()
    return ""


def check_file(path, research_dir="", final=False, keyword="", photos_dir=""):
    name = os.path.basename(path)
    m = NAME_RX.match(name)
    text = open(path, encoding="utf-8").read()
    research = load_research_dir(research_dir)
    kw = keyword or read_keyword(path)
    V, W, info = check_text(text, name, m.group(3) if m else "", research, final, kw, photos_dir)
    for pid in sorted(set(re.findall(r"\[쿠팡링크:([A-Za-z0-9]+)\]", text))):
        if research_dir and pid not in research:
            V.append(("research 없음", "-", f"상품 {pid} 의 research 파일이 없어요"))
    if not os.path.isfile(re.sub(r"\.md$", ".facts.md", path)):
        W.append(("대조표", "-", f"{name[:-3]}.facts.md 가 없어요"))
    info.update({"name": name, "keyword": kw})
    return V, W, info


def render(V, W, info):
    out = [f"## {info['name']}  (틀 {info['frame'] or '?'} · 공백 제외 {info['chars']:,}자 · ## {info['h2']}개 · "
           f"AI 본문 이미지 {info['images']} · 직접 사진 {info['photos']})", ""]
    if V:
        out += ["| 번호 | 항목 | 줄 | 내용 |", "|---|---|---|---|"]
        out += [f"| {i} | {it} | {ln} | {msg.replace('|', '/')} |" for i, (it, ln, msg) in enumerate(V, 1)]
    out.append(f"\n위반 {len(V)}개")
    if W:
        out += ["", "경고(사람이 판단):"] + [f"- {it} · 줄 {ln} · {msg}" for it, ln, msg in W]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="W카앤홈 원고 검사")
    ap.add_argument("target")
    ap.add_argument("--research", default="")
    ap.add_argument("--photos", default="")
    ap.add_argument("--final", action="store_true")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    t = os.path.abspath(a.target)
    files = [t] if os.path.isfile(t) else sorted(os.path.join(t, f) for f in os.listdir(t)
                                                 if NAME_RX.match(f) and not f.endswith(".facts.md"))
    if not files:
        raise SystemExit("검사할 .md 원고가 없어요")
    parts, total = [], 0
    for p in files:
        V, W, info = check_file(p, a.research, a.final, a.keyword, a.photos)
        total += len(V)
        parts.append(render(V, W, info))
    text = "\n\n".join(parts) + f"\n\n전체 위반 {total}개 · 파일 {len(files)}개"
    print(text)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
