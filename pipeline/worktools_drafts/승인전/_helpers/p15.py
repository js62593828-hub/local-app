import sys, json
sys.path.insert(0, r"G:\내 드라이브\DataBase\local-app\tools")
import wt_capture as W
from playwright.sync_api import sync_playwright
D=r"G:\내 드라이브\DataBase\local-app\pipeline\worktools_drafts\승인전\15_pdf_text\captures"
with sync_playwright() as p:
    ctx=W.open_context(p)
    try:
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://drive.google.com/file/d/1dEZ2K3bENdXL-O7i4nCJ8achS_TvfZO9/view",wait_until="domcontentloaded");page.wait_for_timeout(7000)
        page.get_by_text("편집 앱:").first.click();page.wait_for_timeout(1200)
        try:
            with ctx.expect_page(timeout=25000) as np:
                page.get_by_text("Google 문서",exact=True).first.click()
            pg=np.value
        except Exception as e:
            print("nopage",e);pg=ctx.pages[-1]
        pg.wait_for_timeout(15000)
        print(pg.url[:80])
        for i,n in enumerate(["12_text_pdf_docs"]):
            img=W.masked_shot(pg,"gdoc")
            print("mask",img is not None)
            if img: img.save(D+"/"+n+".jpg","JPEG",quality=86)
    finally:
        ctx.close()
