# -*- coding: utf-8 -*-
"""자동 캡처(Playwright, 설치된 크롬 사용). 1280×800, 확대 100%.

  python tools/wt_capture.py --login            # 캡처 전용 크롬 창을 연다. 사람이 구글·마이크로소프트에 로그인하고 창을 닫는다.
  python tools/wt_capture.py --check            # 로그인돼 있는지만 확인
  python tools/wt_capture.py --job <capture_job.json>   # 캡처 목록대로 찍기 → 같은 폴더 captures/ 와 captures.json
  python tools/wt_capture.py --upload <capture_job.json> # 예제 파일(xlsx/pdf/csv)을 로그인한 계정에 올리고 doc_url 에 주소 기록
      tool: excel(OneDrive) / gsheet(구글 드라이브→구글 시트로 저장) / gdrive(드라이브 파일 주소만) — 폴더 "업무도구_예제" 에 올린다.
      파일은 job 의 "file"(없으면 "xlsx") 키, capture_job.json 과 같은 폴더 기준. 다른 파일은 지우거나 바꾸지 않는다.
  (캡처 목록의 shot 에 "needs_ui": true, "actions": [...] 를 두면 찍기 전에 화면 조작을 한다. 아래 run_actions 참고)

- 프로필 폴더는 드라이브 밖(%LOCALAPPDATA%\\local-app-wt-capture). 이 도구는 비밀번호를 입력하지 않는다.
- 계정 이름·이메일·프로필 사진 자리를 찾아 검게 가린다. 계정 자리를 못 찾으면 그 캡처는 ✖(저장 안 함).
- doc_url 이 비어 있으면 --upload 를 먼저 한다. (업로드 화면 조작은 실제 화면에서 계속 다듬는 중)"""
import argparse
import io
import os
import re
import subprocess
import sys
from urllib.parse import urlsplit

from PIL import Image, ImageDraw

import wt_common as C

PROFILE = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "local-app-wt-capture")
VIEWPORT = {"width": 1280, "height": 800}
CHROMES = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
           r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]
SITES = {"gsheet": "https://docs.google.com/spreadsheets/u/0/", "excel": "https://excel.cloud.microsoft/",
         "gdrive": "https://drive.google.com/drive/my-drive", "gdoc": "https://docs.google.com/document/u/0/",
         "gform": "https://docs.google.com/forms/u/0/", "gcal": "https://calendar.google.com/calendar/u/0/r",
         "word": "https://word.cloud.microsoft/", "notion": "https://www.notion.so/",
         "claude": "https://claude.ai/new", "chatgpt": "https://chatgpt.com/"}
LABEL = {"gsheet": "구글 시트", "excel": "Microsoft 365 웹 엑셀", "gdrive": "구글 드라이브", "gdoc": "구글 문서",
         "gform": "구글 설문지", "gcal": "구글 캘린더", "word": "Microsoft 365 웹 워드", "notion": "노션",
         "claude": "Claude", "chatgpt": "ChatGPT"}
FOLDER = "업무도구_예제"
MIME = {".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", ".csv": "text/csv",
        ".pdf": "application/pdf", ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}
_GACC = 'a[aria-label^="Google 계정:"], a[aria-label^="Google Account:"], a[href*="SignOutOptions"]'

ACCOUNT = {
    "gsheet": _GACC, "gdrive": _GACC, "gdoc": _GACC,
    "excel": '[aria-label="계정 관리자 단추"], .header-profile, #mectrl_main_trigger, #O365_MainLink_Me',
    "gform": _GACC, "gcal": _GACC,
    "word": '[aria-label="계정 관리자 단추"], .header-profile, #mectrl_main_trigger, #O365_MainLink_Me',
    # 아래 3개는 화면에서 아직 확인 못 한 추정값 — 처음 찍을 때 계정 자리를 못 찾으면 ✖ 로 멈추니 그때 고친다.
    "notion": '.notion-sidebar-switcher, [data-testid="workspace-switcher"], [aria-label*="workspace" i]',
    "claude": '[data-testid="user-menu-button"], [data-testid="user-menu"]',
    "chatgpt": '[data-testid="accounts-profile-button"], [data-testid="profile-button"]',
}
# 로그인한 상태에서 머무는 주소. 로그인 화면(accounts.google.com 등)으로 넘어가면 로그인 안 된 것.
HOSTS = {"gsheet": ("docs.google.com",), "gdoc": ("docs.google.com",), "gdrive": ("drive.google.com", "docs.google.com"), "excel": ("office.com", "microsoft365.com", "cloud.microsoft", "sharepoint.com", "live.com", "officeapps.live.com"),
         "gform": ("docs.google.com",), "gcal": ("calendar.google.com",),
         "word": ("office.com", "microsoft365.com", "cloud.microsoft", "sharepoint.com", "live.com", "officeapps.live.com"),
         "notion": ("notion.so", "notion.com"), "claude": ("claude.ai",), "chatgpt": ("chatgpt.com",)}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def account_boxes(page, tool):
    """(계정 단추 영역 목록, 이메일 글자 영역 목록). 모든 프레임을 본다."""
    account, emails = [], []
    for frame in page.frames:
        for loc, bag in ((frame.locator(ACCOUNT[tool]), account), (frame.get_by_text(EMAIL), emails)):
            try:
                for i in range(loc.count()):
                    box = loc.nth(i).bounding_box()
                    if box and box["width"] > 0 and box["height"] > 0:
                        bag.append(box)
            except Exception:  # noqa: BLE001  (사라진 프레임)
                pass
    return account, emails


def plain_shot(page):
    """가리지 않은 화면 통째(PIL). 마이크로소프트 화면용: capture_job 의 shot 또는 job 에 "mask": false 를 둘 때만 쓴다."""
    return Image.open(io.BytesIO(page.screenshot())).convert("RGB")


def masked_shot(page, tool):
    """가린 PNG 그림(PIL). 계정 영역을 못 찾으면 None."""
    account, emails = account_boxes(page, tool)
    if not account:
        return None
    img = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
    draw = ImageDraw.Draw(img)
    for b in account + emails:
        draw.rectangle([b["x"] - 4, b["y"] - 4, b["x"] + b["width"] + 4, b["y"] + b["height"] + 4], fill=(60, 60, 60))
    return img


def open_context(p):
    try:
        return p.chromium.launch_persistent_context(PROFILE, channel="chrome", headless=False, viewport=VIEWPORT,
                                                    device_scale_factor=1, locale="ko-KR")
    except Exception as e:  # noqa: BLE001
        sys.exit("캡처용 크롬을 열지 못했습니다. 같은 프로필(--login 로 연 창 등)이 이미 열려 있으면 그 창을 모두 닫고 다시 하세요. "
                 f"({type(e).__name__}: {str(e).splitlines()[0][:120]})")


def logged_in(page, tool):
    page.goto(SITES[tool], wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)
    return on_site(page, tool) and bool(account_boxes(page, tool)[0])


def on_site(page, tool):
    host = urlsplit(page.url).hostname or ""
    return not host.startswith("login.") and any(host == h or host.endswith("." + h) for h in HOSTS[tool])


def _name_box(page, tool, sheet):
    if tool == "gsheet":
        if sheet:
            page.get_by_role("tab", name=sheet).or_(page.locator(".docs-sheet-tab-name", has_text=sheet)).first.click(timeout=15000)
        return page.locator("#t-name-box")
    frame = page.frame_locator('iframe[name^="WacFrame"]')
    if sheet:
        frame.get_by_role("tab", name=sheet).click(timeout=20000)
    return frame.locator("#FormulaBar-NameBox-input")


def _type_range(page, box, rng):
    box.click(timeout=15000)
    page.keyboard.press("Control+A")
    page.keyboard.type(rng)
    page.keyboard.press("Enter")
    page.wait_for_timeout(700)


def goto_range(page, tool, sheet, rng):
    box = _name_box(page, tool, sheet)
    _type_range(page, box, "A1")  # 먼저 맨 위로 돌려 두면 첫 줄·첫 열이 잘리지 않는다
    _type_range(page, box, rng)
    if tool == "excel":
        page.mouse.click(760, 63)  # 이름 상자 말풍선이 표를 가리지 않게 리본 빈 곳을 눌러 초점을 옮긴다
    page.mouse.move(900, 650)
    page.wait_for_timeout(1500)


def excel_zoom100(page):
    """웹 엑셀 확대/축소가 100% 가 아니면 보기 탭에서 100% 로 맞춘다."""
    try:
        page.wait_for_timeout(2000)
        run_actions(page, [{"click_role": ["tab", "보기"]}])
        if _visible_in_frames(page, lambda f: f.locator("#SelectZoomOption-input"), 4000):
            run_actions(page, [{"click": "#SelectZoomOption-input"}, {"js_click": "100%로 확대/축소"}])
        run_actions(page, [{"click_role": ["tab", "홈"]}])
    except Exception as e:  # noqa: BLE001
        print(f"  (확대/축소 100% 맞추기 실패: {str(e).splitlines()[0][:80]})")


# ───────── 화면 조작(actions) ─────────
def _visible_in_frames(page, make, timeout_ms=10000):
    """모든 프레임에서 make(frame) 로 만든 locator 중 보이는 첫 것을 반환. 없으면 None."""
    waited = 0
    while True:
        for frame in page.frames:
            try:
                loc = make(frame)
                for i in range(min(loc.count(), 8)):
                    cand = loc.nth(i)
                    if cand.is_visible():
                        return cand
            except Exception:  # noqa: BLE001
                pass
        if waited >= timeout_ms:
            return None
        page.wait_for_timeout(500)
        waited += 500


def run_actions(page, actions):
    """actions 형식(한 줄에 한 동작):
      {"click_text": "데이터"}                  글자가 보이는 곳 클릭(정확히 같은 글자 먼저, 없으면 포함)
      {"click_role": ["menuitem", "피벗 테이블"]}  역할+이름으로 클릭
      {"click": "css 선택자"}
      {"press": "Escape"}   {"type": "글자"}   {"wait": 1000}   {"goto": "https://..."}
    하나라도 실패하면 예외(그 캡처만 ✖)."""
    for a in actions:
        if "wait" in a:
            page.wait_for_timeout(int(a["wait"]))
        elif "press" in a:
            page.keyboard.press(a["press"])
            page.wait_for_timeout(300)
        elif "type" in a:
            page.keyboard.type(a["type"], delay=30)
        elif "goto" in a:
            page.goto(a["goto"], wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(5000)
        elif "click_text" in a:
            t = a["click_text"]
            el = (_visible_in_frames(page, lambda f: f.get_by_text(t, exact=True), 6000)
                  or _visible_in_frames(page, lambda f: f.get_by_text(t), 4000))
            if not el:
                raise RuntimeError(f"글자 '{t}' 를 찾지 못함")
            el.click(timeout=8000)
            page.wait_for_timeout(700)
        elif "click_role" in a:
            role, name = a["click_role"][0], a["click_role"][1]
            el = _visible_in_frames(page, lambda f: f.get_by_role(role, name=name), 10000)
            if not el:
                raise RuntimeError(f"{role} '{name}' 를 찾지 못함")
            el.click(timeout=8000)
            page.wait_for_timeout(700)
        elif "js_click" in a:  # aria-label 또는 글자가 같은 요소를 자바스크립트로 누른다(리본 넘침 메뉴 등)
            ok = False
            for frame in page.frames:
                try:
                    ok = frame.evaluate("""(q)=>{const e=[...document.querySelectorAll('button,[role=menuitem],[role=option],[role=tab],div,span')].find(x=>x.offsetParent&&((x.getAttribute('aria-label')||'').trim()==q||(x.innerText||'').trim()==q));if(e){e.click();return true}return false}""", a["js_click"])
                except Exception:  # noqa: BLE001
                    ok = False
                if ok:
                    break
            if not ok:
                raise RuntimeError(f"js_click '{a['js_click']}' 를 찾지 못함")
            page.wait_for_timeout(800)
        elif "drag" in a:  # [x1, y1, x2, y2] 마우스로 끌어 놓기
            x1, y1, x2, y2 = a["drag"]
            page.mouse.move(x1, y1)
            page.mouse.down()
            page.wait_for_timeout(300)
            for i in range(1, 11):
                page.mouse.move(x1 + (x2 - x1) * i / 10, y1 + (y2 - y1) * i / 10)
                page.wait_for_timeout(60)
            page.mouse.up()
            page.wait_for_timeout(1500)
        elif "move" in a:
            page.mouse.move(a["move"][0], a["move"][1])
            page.wait_for_timeout(500)
        elif "click_xy" in a:
            page.mouse.click(a["click_xy"][0], a["click_xy"][1])
            page.wait_for_timeout(700)
        elif "click" in a:
            el = _visible_in_frames(page, lambda f: f.locator(a["click"]), 10000)
            if not el:
                raise RuntimeError(f"선택자 '{a['click']}' 를 찾지 못함")
            el.click(timeout=8000)
            page.wait_for_timeout(700)
        else:
            raise RuntimeError(f"알 수 없는 동작: {a}")


def reset_ui(page):
    """메뉴·대화상자를 닫아 다음 캡처가 깨끗하게 시작되게 한다."""
    for _ in range(2):
        try:
            page.keyboard.press("Escape")
            page.wait_for_timeout(300)
        except Exception:  # noqa: BLE001
            pass


# ───────── 예제 파일 올리기(--upload) ─────────
def _click_first(page, texts, timeout_ms=8000, role=None):
    for t in texts:
        el = _visible_in_frames(page, (lambda f, t=t: f.get_by_role(role, name=t)) if role else (lambda f, t=t: f.get_by_text(t, exact=True)), timeout_ms)
        if el:
            el.click(timeout=8000)
            page.wait_for_timeout(800)
            return t
    return None


def _choose_file(page, trigger_texts, path, role=None):
    """메뉴 글자를 눌러 파일 선택창이 열리면 path 를 고른다."""
    el = None
    for t in trigger_texts:
        el = _visible_in_frames(page, (lambda f, t=t: f.get_by_role(role, name=t)) if role else (lambda f, t=t: f.get_by_text(t, exact=True)), 8000)
        if el:
            break
    if not el:
        raise RuntimeError(f"업로드 메뉴({'/'.join(trigger_texts)})를 찾지 못함")
    with page.expect_file_chooser(timeout=15000) as fc:
        el.click(timeout=8000)
    # 윈도우에 엑셀이 없으면 크롬이 형식을 몰라 드라이브가 일반 파일로 보므로 형식(MIME)을 직접 지정한다.
    ext = os.path.splitext(path)[1].lower()
    mime = MIME.get(ext)
    if mime:
        with open(path, "rb") as f:
            fc.value.set_files([{"name": os.path.basename(path), "mimeType": mime, "buffer": f.read()}])
    else:
        fc.value.set_files(path)


def _drive_enter_folder(page):
    """구글 드라이브: '업무도구_예제' 폴더로 들어간다(없으면 만든다). 실패하면 루트에 둔다."""
    try:
        page.goto(SITES["gdrive"], wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)
        row = page.locator("[data-id]", has_text=FOLDER).first
        if row.count() == 0:
            _click_first(page, ["신규", "새로 만들기", "New"], role="button")
            if not _click_first(page, ["새 폴더", "New folder"], role="menuitem"):
                raise RuntimeError("새 폴더 메뉴 없음")
            page.keyboard.press("Control+A")
            page.keyboard.type(FOLDER)
            page.keyboard.press("Enter")
            page.wait_for_timeout(2500)
            row = page.locator("[data-id]", has_text=FOLDER).first
        row.dblclick(timeout=10000)
        page.wait_for_timeout(3000)
        return True
    except Exception as e:  # noqa: BLE001
        print(f"  (폴더 {FOLDER} 사용 못 함 → 루트에 올림: {str(e).splitlines()[0][:80]})")
        page.goto(SITES["gdrive"], wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        return False


def _drive_file_id(page, name, timeout_ms=60000):
    waited = 0
    while waited <= timeout_ms:
        loc = page.locator("[data-id]", has_text=name)
        for i in range(loc.count()):
            did = loc.nth(i).get_attribute("data-id")
            if did and len(did) > 15:
                return did
        page.wait_for_timeout(2000)
        waited += 2000
    return None


def _native_sheet_id(page, stem):
    """폴더 안에서 확장자 없는 이름(변환된 구글 시트)의 파일 ID. 없으면 None."""
    loc = page.locator("[data-id]", has_text=stem)
    for i in range(loc.count()):
        el = loc.nth(i)
        first = (el.inner_text() or "").strip().splitlines()[:1]
        if first and first[0].strip() == stem and el.get_attribute("data-id"):
            return el.get_attribute("data-id")
    return None


def upload_gdrive(page, path, tool):
    name = os.path.basename(path)
    stem = os.path.splitext(name)[0]
    _drive_enter_folder(page)
    if tool == "gsheet":
        nid = _native_sheet_id(page, stem)  # 이미 변환해 둔 시트가 있으면 그것을 쓴다
        if nid:
            return f"https://docs.google.com/spreadsheets/d/{nid}/edit"
    fid = _drive_file_id(page, name, 4000) if tool == "gdrive" else None  # 같은 이름 파일은 다시 올리지 않는다
    if not fid:
        before = {page.locator("[data-id]").nth(i).get_attribute("data-id") for i in range(page.locator("[data-id]").count())}
        _click_first(page, ["신규", "새로 만들기", "New"], role="button")
        _choose_file(page, ["파일 업로드", "File upload"], path, role="menuitem")
        page.wait_for_timeout(2500)
        dlg = page.get_by_role("button", name="업로드", exact=True)
        if page.get_by_text("업로드 옵션").count() and dlg.count():  # 같은 이름이 이미 있음 → 이 도구가 올렸던 파일을 새 버전으로 대체
            dlg.last.click(timeout=8000)
        waited = 0
        while not fid and waited <= 60000:  # 새로 생긴 항목의 ID(대체한 경우엔 기존 ID)
            page.wait_for_timeout(2000)
            waited += 2000
            if waited >= 12000:
                fid = _drive_file_id(page, name, 1)
                if fid:
                    break
            loc = page.locator("[data-id]", has_text=name)
            for i in range(loc.count()):
                d = loc.nth(i).get_attribute("data-id")
                if d and d not in before and len(d) > 15:
                    fid = d
                    break
    if not fid:
        raise RuntimeError("올린 파일을 드라이브 목록에서 찾지 못함")
    if tool == "gdrive":
        return f"https://drive.google.com/file/d/{fid}/view"
    page.goto(f"https://docs.google.com/spreadsheets/d/{fid}/edit", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(8000)
    if "/spreadsheets/d/" not in page.url:
        raise RuntimeError("구글 시트에서 열리지 않음")
    if not _click_first(page, ["파일", "File"], role="menuitem"):
        raise RuntimeError("파일 메뉴 없음")
    if not _click_first(page, ["Google Sheets로 저장", "Google 스프레드시트로 저장", "Save as Google Sheets"], role="menuitem"):
        raise RuntimeError("'Google 스프레드시트로 저장' 메뉴 없음")
    page.wait_for_timeout(10000)
    for pg in list(page.context.pages)[::-1]:  # 새 탭 또는 같은 탭
        m = re.search(r"/spreadsheets/d/([\w-]{15,})", pg.url)
        if m and m.group(1) != fid:
            return f"https://docs.google.com/spreadsheets/d/{m.group(1)}/edit"
    raise RuntimeError("변환된 시트 주소를 얻지 못함")


def upload_excel(page, path):
    """excel.cloud.microsoft 첫 화면의 '파일 업로드' 로 OneDrive 에 올리고 열린 문서 주소를 얻는다.
    (폴더 '업무도구_예제' 는 이 화면에서 지정할 수 없어 OneDrive 루트에 올라간다.)"""
    name = os.path.basename(path)
    ctx = page.context
    page.goto(SITES["excel"], wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(8000)
    before = list(ctx.pages)
    _choose_file(page, ["파일 업로드", "Upload", "Upload file"], path)
    page.wait_for_timeout(15000)
    for pg in list(ctx.pages)[::-1]:
        u = pg.url
        if re.search(r"/open/onedrive/|(edit|view)\.aspx|/:x:/|sharepoint\.com|onedrive\.live\.com/.*(id|resid)=|officeapps\.live\.com", u) \
                or (pg not in before and "cloud.microsoft" in u):
            return u
    # 올린 직후 홈 화면의 '다음으로 점프백' 카드(파일 이름 확인) → 'Excel에서 열기'
    page.goto(SITES["excel"], wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(8000)
    stem = os.path.splitext(name)[0]
    if not _visible_in_frames(page, lambda f: f.get_by_text(stem, exact=True), 15000):
        raise RuntimeError("업로드한 파일을 홈 화면에서 찾지 못함")
    btn = _visible_in_frames(page, lambda f: f.get_by_role("button", name="Excel에서 열기"), 5000)
    if btn:
        btn.click(timeout=8000)
    else:
        _visible_in_frames(page, lambda f: f.get_by_text(stem, exact=True), 3000).click(timeout=8000)
    page.wait_for_timeout(12000)
    for pg in list(ctx.pages)[::-1]:
        if "/open/onedrive/" in pg.url or "officeapps" in pg.url:
            return pg.url
    raise RuntimeError("엑셀 웹 문서 주소를 얻지 못함")


def run_upload(path):
    from playwright.sync_api import sync_playwright
    job = C.read_json(path, None)
    if not job:
        sys.exit("capture_job.json 을 읽지 못했습니다.")
    tool = job["tool"]
    if tool not in ("excel", "gsheet", "gdrive"):
        sys.exit(f"--upload 는 excel/gsheet/gdrive 만 지원합니다(현재 {tool}).")
    folder = os.path.dirname(os.path.abspath(path))
    fname = job.get("file") or job.get("xlsx")
    fpath = os.path.join(folder, fname) if fname else ""
    if not fname or not os.path.exists(fpath):
        sys.exit(f"올릴 파일이 없습니다: {fpath or '(job 에 file/xlsx 키 없음)'}")
    with sync_playwright() as p:
        ctx = open_context(p)
        try:
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            if not logged_in(page, tool):
                print(f"✖ {job['slug']}: 캡처용 크롬에 로그인돼 있지 않습니다 → python tools/wt_capture.py --login")
                return 2
            try:
                url = upload_excel(page, fpath) if tool == "excel" else upload_gdrive(page, fpath, tool)
            except Exception as e:  # noqa: BLE001
                print(f"✖ {job['slug']}: 업로드 실패 — {type(e).__name__}: {str(e).splitlines()[0][:200]}")
                try:
                    page.screenshot(path=os.path.join(folder, "upload_fail.png"))  # 원인 확인용(계정 가림 없음, 원고에 쓰지 않음)
                except Exception:  # noqa: BLE001
                    pass
                return 4
        finally:
            ctx.close()
    job["doc_url"] = url
    C.write_json(path, job)
    print(f"✔ {job['slug']}: doc_url = {url}")
    return 0


# ───────── 캡처(--job) ─────────
def run_job(path):
    from playwright.sync_api import sync_playwright
    job = C.read_json(path, None)
    if not job:
        sys.exit("capture_job.json 을 읽지 못했습니다.")
    folder = os.path.dirname(os.path.abspath(path))
    tool = job["tool"]
    results = []
    with sync_playwright() as p:
        ctx = open_context(p)
        try:
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            if not logged_in(page, tool):
                print(f"✖ {job['slug']}: 캡처용 크롬에 로그인돼 있지 않습니다 → python tools/wt_capture.py --login")
                return 2
            if not job.get("doc_url") and tool in ("excel", "gsheet", "gdrive", "gdoc"):
                print(f"✖ {job['slug']}: 문서 주소(doc_url)가 비어 있습니다. --upload 로 올리거나 주소를 넣어야 합니다.")
                return 3
            page.goto(job["doc_url"], wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(8000)
            if not on_site(page, tool):
                print(f"✖ {job['slug']}: 문서가 열리지 않고 다른 화면(로그인 등)으로 넘어갔습니다.")
                return 2
            if tool == "excel":
                excel_zoom100(page)
            os.makedirs(os.path.join(folder, "captures"), exist_ok=True)
            for s in job["shots"]:
                row = {"file": f"captures/{s['name']}.jpg", "desc": s["desc"], "masked": False, "ok": False, "error": ""}
                if s.get("needs_ui") and not s.get("actions"):
                    row["error"] = "actions 없음"
                    results.append(row)
                    print(f"✖ {s['name']} {row['error']} (건너뜀)")
                    continue
                try:
                    if s.get("url"):
                        page.goto(s["url"], wait_until="domcontentloaded", timeout=60000)
                        page.wait_for_timeout(6000)
                    if s.get("sheet") and s.get("range"):
                        goto_range(page, tool, s["sheet"], s["range"])
                    if s.get("actions"):
                        run_actions(page, s["actions"])
                    if s.get("mask", job.get("mask", True)) is False:
                        plain_shot(page).save(os.path.join(folder, row["file"]), "JPEG", quality=86)
                        row.update(masked=False, ok=True)
                    else:
                        img = masked_shot(page, tool)
                        if img is None:
                            row["error"] = "가릴 계정 영역을 찾지 못함"
                        else:
                            img.save(os.path.join(folder, row["file"]), "JPEG", quality=86)
                            row.update(masked=True, ok=True)
                except Exception as e:  # noqa: BLE001
                    row["error"] = f"{type(e).__name__}: {str(e).splitlines()[0][:150]}"
                if s.get("after"):  # 찍은 뒤 원래대로 되돌리는 동작(예제 복사본을 깨끗하게 유지)
                    try:
                        run_actions(page, s["after"])
                    except Exception as e:  # noqa: BLE001
                        row["error"] = (row["error"] + " | " if row["error"] else "") + f"되돌리기 실패 {str(e).splitlines()[0][:100]}"
                if s.get("actions"):
                    reset_ui(page)
                results.append(row)
                print(f"{'✔' if row['ok'] else '✖'} {s['name']} {row['error']}")
        finally:
            ctx.close()
    C.write_json(os.path.join(folder, "captures.json"), {"tool": LABEL.get(tool, tool), "shots": results})
    good = sum(r["ok"] for r in results)
    print(f"{good}/{len(results)}장 저장" + ("" if good >= 3 else " — 3장 미만이라 원고로 넘기지 않습니다."))
    return 0 if good >= 3 else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--login", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--job")
    ap.add_argument("--upload", metavar="CAPTURE_JOB_JSON")
    a = ap.parse_args()
    if a.login:
        chrome = next((c for c in CHROMES if os.path.exists(c)), None)
        if not chrome:
            sys.exit("크롬을 찾지 못했습니다.")
        # 자동 조종 없는 보통 크롬 창. 로그인은 사람이 직접 한다.
        subprocess.Popen([chrome, f"--user-data-dir={PROFILE}", "--no-first-run",
                          "https://accounts.google.com/", "https://www.office.com/"])
        print(f"캡처 전용 크롬을 열었습니다. 로그인한 뒤 그 창을 모두 닫아 주세요. (프로필: {PROFILE})")
        return
    if a.check:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            ctx = open_context(p)
            try:
                page = ctx.pages[0] if ctx.pages else ctx.new_page()
                for tool, name in (("gsheet", "구글"), ("excel", "마이크로소프트")):
                    print(f"{name}: {'로그인됨 ✔' if logged_in(page, tool) else '로그인 안 됨 ✖'}")
            finally:
                ctx.close()
        return
    if a.upload:
        sys.exit(run_upload(a.upload))
    if not a.job:
        ap.print_help()
        return
    sys.exit(run_job(a.job))


if __name__ == "__main__":
    main()
