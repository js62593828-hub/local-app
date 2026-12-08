import sys, json
sys.path.insert(0, r"G:\내 드라이브\DataBase\local-app\tools")
import wt_capture as W, wt_common as C
from playwright.sync_api import sync_playwright
job = C.read_json(sys.argv[1], None)
pre = json.loads(sys.argv[2]); q = sys.argv[3]
with sync_playwright() as p:
    ctx = W.open_context(p)
    try:
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(job["doc_url"], wait_until="domcontentloaded"); page.wait_for_timeout(8000)
        W.run_actions(page, pre)
        for f in page.frames:
            try:
                r = f.evaluate("""(q)=>[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&((e.innerText||'').trim()==q||(e.value||'')==q||(e.getAttribute('aria-label')||'').includes(q))).slice(0,10).map(e=>e.tagName+'|'+e.id+'|'+e.className.toString().slice(0,50)+'|'+e.getAttribute('role')+'|'+e.getAttribute('aria-label'))""", q)
                if r: print(f.url[:50], r)
            except Exception as e: pass
    finally: ctx.close()
