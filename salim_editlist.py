"""N살림노트 '네이버 수정 대기' 계산 도구 (앱 코드에 의존하지 않음 — 읽기·저장 함수는 app.py 가 넘겨 줌).

- 데이터: 옆 파일 salim_editwatch.json (글 id → {base, edited_at, reflected_at, reflect_log}). 기존 장부·대기열에는 아무것도 안 넣는다.
- 판정: 내용 해시(제목 + 원고(줄바꿈·문단 앞뒤 공백 정리) + 메타의 '태그 제안:' 줄). 최종본·이미지·메타 나머지 줄은 비교에서 뺀다.
- 목록 조건: 발행 표시(platform_published_at.naver 날짜 ≤ 오늘) AND 해시 ≠ 기준 사본 해시.
"""
import difflib
import hashlib
import json
import re
from datetime import datetime

WATCH_FILE = "salim_editwatch.json"
PLATFORM = "naver"

# 훅이 지켜보는 경로(고치기 직전에 사본을 남길 길 4개)
_EDIT_PATHS = (
    re.compile(r"^/article/([^/]+)/paste$"),
    re.compile(r"^/article/([^/]+)/save-metadata/naver$"),
    re.compile(r"^/article/([^/]+)/generate-final$"),
    re.compile(r"^/article/([^/]+)/set-published-date/naver$"),
)
_GOOD_URL = re.compile(r"^https?://(?:m\.)?blog\.naver\.com/[^/?#]+/\d+")


# ---------- 내용 정리·해시 ----------

def norm_raw(raw: str) -> str:
    """줄바꿈 통일 + 줄 끝 공백 정리 + 문단 사이 빈 줄 1개 + 앞뒤 공백 제거."""
    lines = [ln.rstrip() for ln in (raw or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    text = "\n".join(lines).strip()
    return re.sub(r"\n{3,}", "\n\n", text)


def tags_of(meta: str) -> str:
    """메타 메모의 '태그 제안:' 줄 값(없으면 빈 글자). 쉼표 사이 공백 정리."""
    for ln in (meta or "").replace("\r\n", "\n").split("\n"):
        m = re.match(r"^\s*태그\s*제안\s*[:：]\s*(.*)$", ln)
        if m:
            return ", ".join(t.strip() for t in re.split(r"[,，]", m.group(1)) if t.strip())
    return ""


def snapshot(article: dict) -> dict:
    g = lambda k: ((article.get(k) or {}).get(PLATFORM) or "")
    return {"title": g("platform_title").strip(), "raw": norm_raw(g("platform_raw")), "tags": tags_of(g("platform_metadata"))}


def content_hash(snap: dict) -> str:
    blob = json.dumps([snap.get("title", ""), snap.get("raw", ""), snap.get("tags", "")], ensure_ascii=False)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()


def is_published(article: dict, today: str) -> bool:
    d = ((article or {}).get("platform_published_at") or {}).get(PLATFORM)
    return bool(d) and str(d) <= today


def good_url(url) -> bool:
    return bool(url) and bool(_GOOD_URL.match(str(url)))


# ---------- 데이터 파일 ----------

def load_watch(read_text, path: str = None):
    """파일이 없으면 None(= 첫 기준점 전). 깨졌으면 RuntimeError."""
    path = path or WATCH_FILE
    try:
        text = read_text(path)
    except FileNotFoundError:
        return None
    if not (text or "").strip():
        raise RuntimeError(f"{path} 파일이 비어 있어요. 드라이브 동기화가 끝난 뒤 다시 열어 주세요.")
    try:
        data = json.loads(text)
    except ValueError:
        raise RuntimeError(f"{path} 파일을 읽지 못했어요. 드라이브 동기화가 끝난 뒤 다시 열어 주세요.")
    if not isinstance(data, dict):
        raise RuntimeError(f"{path} 파일 모양이 달라요.")
    return data


def _base(snap: dict, kind: str, now: str) -> dict:
    return {"title": snap["title"], "raw": snap["raw"], "tags": snap["tags"], "saved_at": now, "kind": kind}


def make_initial(articles: dict, today: str, now: str) -> dict:
    """첫 기준점: 발행 표시된 글 전부의 지금 내용을 kind 초기 로 저장한 새 데이터(저장은 호출한 쪽)."""
    out = {}
    for aid, art in articles.items():
        if is_published(art, today):
            out[aid] = {"base": _base(snapshot(art), "초기", now), "edited_at": None, "reflected_at": None, "reflect_log": []}
    return out


def edit_article_id(path: str, method: str):
    """훅용: 고치는 요청이면 글 id, 아니면 None. 첫 줄에서 바로 걸러진다."""
    if method != "POST" or not path.startswith("/article/"):
        return None
    for pat in _EDIT_PATHS:
        m = pat.match(path)
        if m:
            return m.group(1)
    return None


def on_edit(watch: dict, article_id: str, article: dict, today: str, now: str) -> bool:
    """훅용: 발행 표시 글을 고치기 직전 호출. watch 를 바꿨으면 True(저장 필요). 파일이 없으면(watch None) 아무것도 안 함."""
    if watch is None or not article or not is_published(article, today):
        return False
    ent = watch.setdefault(article_id, {"base": None, "edited_at": None, "reflected_at": None, "reflect_log": []})
    if not ent.get("base"):
        ent["base"] = _base(snapshot(article), "첫수정", now)
    ent["edited_at"] = now
    return True


def mark_done(watch: dict, article_id: str, article: dict, now: str) -> None:
    ent = watch.setdefault(article_id, {"base": None, "edited_at": None, "reflected_at": None, "reflect_log": []})
    ent["base"] = _base(snapshot(article), "반영후", now)
    ent["reflected_at"] = now
    ent.setdefault("reflect_log", []).append(now)


# ---------- 문단 비교 ----------

def split_sections(raw: str) -> list:
    """원고를 '## 소제목' 단위 섹션으로. [{'name', 'head', 'paras':[문단,...]}] (소제목 앞 도입부는 name '도입부')."""
    secs, cur = [], {"name": "도입부", "head": "", "paras": []}
    buf = []

    def flush():
        if buf:
            cur["paras"].append("\n".join(buf))
            buf.clear()

    for ln in norm_raw(raw).split("\n"):
        if re.match(r"^##\s+\S", ln):
            flush()
            if cur["head"] or cur["paras"]:
                secs.append(cur)
            cur = {"name": re.sub(r"^##\s+", "", ln).strip(), "head": ln.strip(), "paras": []}
        elif ln.strip() == "":
            flush()
        else:
            buf.append(ln)
    flush()
    if cur["head"] or cur["paras"]:
        secs.append(cur)
    return secs


def plain_text(para: str) -> str:
    """복사용: ## · ** · > 기호를 뺀 보통 글자."""
    out = []
    for ln in para.split("\n"):
        ln = re.sub(r"^\s*#{1,6}\s+", "", ln)
        ln = re.sub(r"^\s*>\s?", "", ln)
        ln = ln.replace("**", "")
        out.append(ln)
    return "\n".join(out)


def is_table(para: str) -> bool:
    lines = [l for l in para.split("\n") if l.strip()]
    return len(lines) >= 2 and all(l.lstrip().startswith("|") for l in lines)


def _line_changes(a: list, b: list) -> int:
    n = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            n += max(i2 - i1, j2 - j1)
    return n


def _sec_lines(sec) -> list:
    return ([sec["head"]] if sec["head"] else []) + [ln for p in sec["paras"] for ln in p.split("\n")]


def _align_sections(bs: list, cs: list) -> list:
    """(기준 섹션 또는 None, 지금 섹션 또는 None) 쌍 목록 — 소제목 글자로 맞추고, 같은 개수로 바뀐 구간은 순서대로 짝."""
    pairs = []
    sm = difflib.SequenceMatcher(None, [s["head"] for s in bs], [s["head"] for s in cs], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            pairs += [(bs[i1 + k], cs[j1 + k]) for k in range(i2 - i1)]
        elif tag == "replace" and (i2 - i1) == (j2 - j1):
            pairs += [(bs[i1 + k], cs[j1 + k]) for k in range(i2 - i1)]
        else:
            pairs += [(bs[i], None) for i in range(i1, i2)]
            pairs += [(None, cs[j]) for j in range(j1, j2)]
    return pairs


def _para_rows(bp: list, cp: list) -> list:
    """문단 비교 행: {'old','new','kind'(same/changed/added/removed)}"""
    rows = []
    sm = difflib.SequenceMatcher(None, bp, cp, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            rows += [{"old": bp[i1 + k], "new": cp[j1 + k], "kind": "same"} for k in range(i2 - i1)]
            continue
        m, n = i2 - i1, j2 - j1
        for k in range(max(m, n)):
            o = bp[i1 + k] if k < m else None
            w = cp[j1 + k] if k < n else None
            rows.append({"old": o, "new": w, "kind": "changed" if (o is not None and w is not None) else ("added" if o is None else "removed")})
    return rows


def compare(base: dict, cur: dict) -> dict:
    """기준 사본(base)과 지금(cur) 비교. 둘 다 snapshot() 모양.
    반환: {'title_changed','tags_changed','sections':[{'name','lines','rows':[...]}], 'changed': bool}
    sections 에는 바뀐 섹션과 같은 섹션이 모두 들어 있고(같은 섹션은 lines 0), 'lines' > 0 이면 바뀐 섹션."""
    bs, cs = split_sections(base.get("raw", "")), split_sections(cur.get("raw", ""))
    out = []
    for b, c in _align_sections(bs, cs):
        if b is not None and c is not None:
            rows = _para_rows(b["paras"], c["paras"])
            lines = _line_changes(_sec_lines(b), _sec_lines(c))
            name = c["name"] if b["name"] == c["name"] else f'{b["name"]} → {c["name"]}'
            head_old, head_new = b["head"], c["head"]
        elif b is not None:
            rows = [{"old": p, "new": None, "kind": "removed"} for p in b["paras"]]
            lines = len(_sec_lines(b))
            name, head_old, head_new = b["name"] + " (삭제된 섹션)", b["head"], ""
        else:
            rows = [{"old": None, "new": p, "kind": "added"} for p in c["paras"]]
            lines = len(_sec_lines(c))
            name, head_old, head_new = c["name"] + " (새 섹션)", "", c["head"]
        for r in rows:
            for key in ("old", "new"):
                r["copy_" + key] = "" if r[key] is None else plain_text(r[key])
            r["table"] = bool((r["new"] and is_table(r["new"])) or (r["old"] and is_table(r["old"])))
        out.append({"name": name, "lines": lines, "rows": rows, "head_old": head_old, "head_new": head_new})
    t_ch = base.get("title", "") != cur.get("title", "")
    g_ch = base.get("tags", "") != cur.get("tags", "")
    changed_secs = [s for s in out if s["lines"] > 0]
    return {"title_changed": t_ch, "tags_changed": g_ch, "sections": out, "changed_sections": changed_secs,
            "changed": bool(t_ch or g_ch or changed_secs)}


# ---------- 목록 ----------

def build_list(watch: dict, articles: dict, queue: list, today: str) -> list:
    """수정 대기 줄들(고친 날짜 최근 순). watch 가 None 이면 빈 목록."""
    if not watch:
        return []
    keyword = {it.get("id"): it.get("keyword", "") for it in (queue or [])}
    rows = []
    for aid, ent in watch.items():
        art = articles.get(aid)
        base = (ent or {}).get("base")
        if not art or not base or not is_published(art, today):
            continue
        cur = snapshot(art)
        if content_hash(base) == content_hash(cur):
            continue
        cmp_ = compare(base, cur)
        if not cmp_["changed"]:  # 해시는 다른데 비교상 차이가 없는 경우(공백 차이 등)는 안 보여 줌
            continue
        places = [{"name": s["name"], "lines": s["lines"]} for s in cmp_["changed_sections"]]
        flags = (["제목 바뀜"] if cmp_["title_changed"] else []) + (["태그 바뀜"] if cmp_["tags_changed"] else [])
        edited = (ent.get("edited_at") or (art.get("platform_generated_at") or {}).get(PLATFORM) or "")
        url = (art.get("platform_published_url") or {}).get(PLATFORM)
        rows.append({
            "id": aid,
            "title": cur["title"] or keyword.get(aid, "") or aid,
            "published_at": (art.get("platform_published_at") or {}).get(PLATFORM) or "",
            "edited_at": edited or "—",
            "edited_sort": edited or "",
            "places": places,
            "flags": flags,
            "url": url if good_url(url) else "",
            "kind": base.get("kind", ""),
        })
    rows.sort(key=lambda r: r["edited_sort"], reverse=True)
    return rows


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def today_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")
