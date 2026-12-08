# -*- coding: utf-8 -*-
"""자동 캡처(Playwright, 설치된 크롬 사용). 1280×800, 확대 100%.

  python tools/wt_capture.py --login            # 캡처 전용 크롬 창을 연다. 사람이 구글·마이크로소프트에 로그인하고 창을 닫는다.
  python tools/wt_capture.py --check            # 로그인돼 있는지만 확인
  python tools/wt_capture.py --job <capture_job.json>   # 캡처 목록대로 찍기 → 같은 폴더 captures/ 와 captures.json

- 프로필 폴더는 드라이브 밖(%LOCALAPPDATA%\\local-app-wt-capture). 이 도구는 비밀번호를 입력하지 않는다.
- 계정 이름·이메일·프로필 사진 자리를 찾아 검게 가린다. 계정 자리를 못 찾으면 그 캡처는 ✖(저장 안 함).
- 아직 안 된 것: 예제 파일 자동 올리기. capture_job.json 의 doc_url 에 올린 문서 주소가 있어야 찍는다.
  (로그인 뒤 실제 화면을 보고 완성한다. 문서 안 칸 이동도 실제 화면에서 아직 확인하지 않았다.)"""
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
SITES = {"gsheet": "https://docs.google.com/spreadsheets/u/0/", "excel": "https://www.office.com/?auth=1"}
ACCOUNT = {
    "gsheet": 'a[aria-label^="Google 계정:"], a[aria-label^="Google Account:"], a[href*="SignOutOptions"]',
    "excel": "#mectrl_main_trigger, #O365_MainLink_Me",
}
# 로그인한 상태에서 머무는 주소. 로그인 화면(accounts.google.com 등)으로 넘어가면 로그인 안 된 것.
HOSTS = {"gsheet": ("docs.google.com",), "excel": ("office.com", "microsoft365.com", "cloud.microsoft", "sharepoint.com", "live.com")}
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
    return p.chromium.launch_persistent_context(PROFILE, channel="chrome", headless=False, viewport=VIEWPORT,
                                                device_scale_factor=1, locale="ko-KR")


def logged_in(page, tool):
    page.goto(SITES[tool], wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)
    return on_site(page, tool) and bool(account_boxes(page, tool)[0])


def on_site(page, tool):
    host = urlsplit(page.url).hostname or ""
    return not host.startswith("login.") and any(host == h or host.endswith("." + h) for h in HOSTS[tool])


def goto_range(page, tool, sheet, rng):
    if tool == "gsheet":
        page.get_by_role("tab", name=sheet).or_(page.locator(".docs-sheet-tab-name", has_text=sheet)).first.click(timeout=15000)
        box = page.locator("#t-name-box")
    else:
        frame = page.frame_locator('iframe[name^="WacFrame"]')
        frame.get_by_role("tab", name=sheet).click(timeout=20000)
        box = frame.locator("#FormulaBar-NameBox-input")
    box.click(timeout=15000)
    page.keyboard.press("Control+A")
    page.keyboard.type(rng)
    page.keyboard.press("Enter")
    page.wait_for_timeout(1200)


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
            if not job.get("doc_url"):
                print(f"✖ {job['slug']}: 문서 주소(doc_url)가 비어 있습니다. 예제 파일을 올린 주소를 넣어야 합니다.")
                return 3
            page.goto(job["doc_url"], wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(8000)
            if not on_site(page, tool):
                print(f"✖ {job['slug']}: 문서가 열리지 않고 다른 화면(로그인 등)으로 넘어갔습니다.")
                return 2
            os.makedirs(os.path.join(folder, "captures"), exist_ok=True)
            for s in job["shots"]:
                row = {"file": f"captures/{s['name']}.jpg", "desc": s["desc"], "masked": False, "ok": False, "error": ""}
                try:
                    goto_range(page, tool, s["sheet"], s["range"])
                    img = masked_shot(page, tool)
                    if img is None:
                        row["error"] = "가릴 계정 영역을 찾지 못함"
                    else:
                        img.save(os.path.join(folder, row["file"]), "JPEG", quality=86)
                        row.update(masked=True, ok=True)
                except Exception as e:  # noqa: BLE001
                    row["error"] = f"{type(e).__name__}: {str(e).splitlines()[0][:150]}"
                results.append(row)
                print(f"{'✔' if row['ok'] else '✖'} {s['name']} {row['error']}")
        finally:
            ctx.close()
    C.write_json(os.path.join(folder, "captures.json"),
                 {"tool": "구글 시트" if tool == "gsheet" else "Microsoft 365 웹 엑셀", "shots": results})
    good = sum(r["ok"] for r in results)
    print(f"{good}/{len(results)}장 저장" + ("" if good >= 3 else " — 3장 미만이라 원고로 넘기지 않습니다."))
    return 0 if good >= 3 else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--login", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--job")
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
    if not a.job:
        ap.print_help()
        return
    sys.exit(run_job(a.job))


if __name__ == "__main__":
    main()
