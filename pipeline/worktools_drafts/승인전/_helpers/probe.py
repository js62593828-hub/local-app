# usage: probe.py <job.json> '<json list of steps>' [out.png]
# steps: {"sheet":..,"range":..} or actions dict; {"shot": "path"}; {"dump": 1} prints visible menu-ish texts
import sys, json, os
sys.path.insert(0, r"G:\내 드라이브\DataBase\local-app\tools")
import wt_capture as W, wt_common as C
from playwright.sync_api import sync_playwright
job = C.read_json(sys.argv[1], None)
steps = json.loads(sys.argv[2])
tool = job["tool"]
SP = r"C:\Users\taeky\AppData\Local\Temp\claude\s\771930150123\scratchpad"
with sync_playwright() as p:
    ctx = W.open_context(p)
    try:
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        url = job.get("doc_url")
        for st in steps:
            if "open" in st:
                page.goto(st["open"] if st["open"].startswith("http") else url, wait_until="domcontentloaded", timeout=60000); page.wait_for_timeout(8000)
            elif "sheet" in st:
                W.goto_range(page, tool, st["sheet"], st["range"])
            elif "shot" in st:
                page.screenshot(path=os.path.join(SP, st["shot"]))
            elif "dump" in st:
                for f in page.frames:
                    try:
                        t = f.evaluate("()=>[...document.querySelectorAll('[role=menuitem],[role=tab],[role=option],[role=button]')].filter(e=>e.offsetParent).map(e=>(e.getAttribute('aria-label')||e.innerText||'').trim().slice(0,30)).filter(x=>x).join(' | ')")
                        if t: print("FRAME", f.url[:60], "::", t[:1500])
                    except Exception as e: pass
            elif "js" in st:
                print(page.evaluate(st["js"]))
            else:
                W.run_actions(page, [st])
        print("URL", page.url)
    finally:
        ctx.close()
