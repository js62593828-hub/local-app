# usage: ui.py <folder> '<json steps>'   steps: {"open":url|1} {"sheet":..,"range":..} {"snap":"name"} {"dump":1} {"raw":"x.png"} {"js":..} else run_actions
import sys, json, os
sys.path.insert(0, r"G:\내 드라이브\DataBase\local-app\tools")
import wt_capture as W, wt_common as C
from playwright.sync_api import sync_playwright
R=r"G:\내 드라이브\DataBase\local-app\pipeline\worktools_drafts\승인전"
SP=r"C:\Users\js625\AppData\Local\Temp\claude\s\636889233024\scratchpad"
folder=sys.argv[1]; steps=json.loads(sys.argv[2]) if not sys.argv[2].startswith('@') else json.load(open(sys.argv[2][1:],encoding='utf-8'))
job=C.read_json(os.path.join(R,folder,"capture_job.json"),None); tool=job["tool"]
os.makedirs(os.path.join(R,folder,"captures"),exist_ok=True)
with sync_playwright() as p:
    ctx=W.open_context(p)
    try:
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        for st in steps:
            try:
                if "open" in st:
                    page.goto(job["doc_url"] if st["open"]==1 else st["open"],wait_until="domcontentloaded",timeout=60000); page.wait_for_timeout(8000)
                    if tool=="excel" and st.get("zoom",True): W.excel_zoom100(page)
                elif "sheet" in st: W.goto_range(page,tool,st["sheet"],st["range"])
                elif "snap" in st:
                    img=W.masked_shot(page,st.get("tool",tool))
                    if img is None: print("SNAP FAIL no account",st["snap"])
                    else: img.save(os.path.join(R,folder,"captures",st["snap"]+".jpg"),"JPEG",quality=86); print("snap",st["snap"])
                elif "raw" in st: page.screenshot(path=os.path.join(SP,st["raw"]))
                elif "choose" in st:
                    el=W._visible_in_frames(page,lambda f:f.get_by_text(st["choose"][0],exact=True),8000)
                    with page.expect_file_chooser(timeout=15000) as fc: el.click()
                    pth=st["choose"][1]; 
                    fc.value.set_files([{"name":os.path.basename(pth),"mimeType":st["choose"][2],"buffer":open(pth,"rb").read()}])
                    page.wait_for_timeout(3000)
                elif "rclick" in st:
                    page.mouse.click(st["rclick"][0],st["rclick"][1],button="right"); page.wait_for_timeout(1500)
                elif "lastpage" in st:
                    page=ctx.pages[-1]; page.bring_to_front(); page.wait_for_timeout(st.get("wait",6000)); print("PAGE",page.url[:80])
                elif "dump" in st:
                    for f in page.frames:
                        try:
                            t=f.evaluate("()=>[...document.querySelectorAll('[role=menuitem],[role=tab],[role=option],[role=button],[role=checkbox],[role=dialog] *')].filter(e=>e.offsetParent&&e.children.length<2).map(e=>{const r=e.getBoundingClientRect();return (e.getAttribute('aria-label')||e.innerText||'').trim().slice(0,25)+'@'+Math.round(r.x)+','+Math.round(r.y)}).filter(x=>x.length>3).join(' | ')")
                            if t: print("FRAME",f.url[:50],"::",t[:2500])
                        except Exception as e: pass
                elif "js" in st: print(page.evaluate(st["js"]))
                elif "reset" in st: W.reset_ui(page)
                else: W.run_actions(page,[st])
            except Exception as e:
                print("ERR",st,str(e).splitlines()[0][:150]); 
                try: page.screenshot(path=os.path.join(SP,"err.png"))
                except: pass
                break
        print("URL",page.url[:100])
    finally: ctx.close()
