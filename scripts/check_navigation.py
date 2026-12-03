"""Browser regression checks for the static marketing site's public navigation."""
import os
import re
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
ROUTES = {
    "/": "index.html", "/use-cases": "use-cases.html", "/pricing": "pricing.html",
    "/contact/": "contact/index.html",
    "/compare/tradify-servicem8-alternative/": "compare/tradify-servicem8-alternative/index.html",
    "/blog": "blog.html", "/blog/voice-first-entry/": "blog/voice-first-entry/index.html",
    "/blog/choosing-job-management-software/": "blog/choosing-job-management-software/index.html",
    **{"/"+s:s+".html" for s in ("electricians","plumbers","builders","hvac","solar-installers","carpenters","landscapers","painters","privacy","terms")},
}
class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        route = urlsplit(path).path
        if route in ROUTES:
            return str(ROOT / ROUTES[route])
        return super().translate_path(path)
    def log_message(self,*args): pass

server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
BASE="http://127.0.0.1:"+str(server.server_port)
COMPARE="/compare/tradify-servicem8-alternative/"
FOOTER=re.compile(r"<footer\b[\s\S]*?</footer>",re.I)
canonical=FOOTER.search((ROOT/"index.html").read_text()).group()
for route,path in ROUTES.items():
    assert FOOTER.search((ROOT/path).read_text()).group()==canonical, path

def check_section(page, section):
    expect(page).to_have_url(re.compile(r"#"+section+r"$"))
    target=page.locator("#"+section)
    expect(target).to_be_visible()
    expect(target).to_be_in_viewport(timeout=10000)
    page.wait_for_function("(id) => { const r=document.getElementById(id).getBoundingClientRect(); return r.top < innerHeight && r.bottom > 64; }",arg=section)

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width,height in ((390,844),(768,1024),(1050,800),(1051,800),(1440,900)):
        context=browser.new_context(viewport={"width":width,"height":height},is_mobile=width==390,has_touch=width==390,device_scale_factor=1)
        # No customer data, analytics, external forms or app requests in this test.
        context.route("**/*",lambda route: route.continue_() if route.request.url.startswith(BASE+"/") else route.abort())
        page=context.new_page()
        page.set_default_timeout(8000)
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        for path in ROUTES:
            response=page.goto(BASE+path,wait_until="domcontentloaded")
            assert response and response.ok,(path,response.status if response else None)
            expect(page.locator("nav .nav-resources summary")).to_have_text("Resources")
            expect(page.locator("#mobMenu .mob-resources summary")).to_have_text("Resources")
            assert page.locator('nav a[href="/#intake"],#mobMenu a[href="/#intake"]').count()==0
            assert page.locator('footer a[href="/#intake"]').count()==1
            if width<=1050:
                expect(page.locator("nav .nav-links")).to_be_hidden()
                burger=page.locator("nav .burger")
                expect(burger).to_be_visible()
                burger.click()
                expect(burger).to_have_attribute("aria-expanded","true")
                group=page.locator("#mobMenu .mob-resources")
                trade=page.locator("#mobMenu .mob-trades").first
            else:
                expect(page.locator("nav .nav-links")).to_be_visible()
                expect(page.locator("#mobMenu")).to_be_hidden()
                group=page.locator("nav .nav-resources")
                trade=page.locator("nav .nav-trades").first
            trade.locator("summary").click()
            expect(trade.locator('a[href="/painters"]')).to_be_visible()
            group.locator("summary").click()
            expect(trade.locator('a[href="/painters"]')).to_be_hidden()
            blog=group.get_by_role("link",name="Blog",exact=True)
            compare=group.get_by_role("link",name="Compare job management apps",exact=True)
            expect(blog).to_be_visible()
            expect(compare).to_be_visible()
            expect(blog).to_have_attribute("href","/#blog-preview")
            expect(compare).to_have_attribute("href",COMPARE)
            # Exercise the actual click destination from every page, not just hrefs.
            blog.click()
            check_section(page,"blog-preview")
            expect(page.locator(".blog-preview-card")).to_have_count(3)
            if width<=1050:
                page.locator("nav .burger").click()
                group=page.locator("#mobMenu .mob-resources")
            else: group=page.locator("nav .nav-resources")
            group.locator("summary").click()
            group.get_by_role("link",name="Compare job management apps",exact=True).click()
            expect(page).to_have_url(BASE+COMPARE)
            expect(page.locator("h1")).to_be_visible()
            if errors: raise AssertionError((width,path,errors))
        # Test native fragment entries, including the initially hidden FAQ and retained hash.
        page.goto(BASE+"/",wait_until="domcontentloaded")
        for section in ("workflow","intake","faq-page","blog-preview"):
            page.locator('footer a[href="/#'+section+'"]').first.click()
            check_section(page,section)
        for section in ("faq-page","intake","workflow"):
            page.go_back()
            check_section(page,section)
        for section in ("intake","faq-page","blog-preview"):
            page.go_forward()
            check_section(page,section)
        page.goto(BASE+"/#faq-page",wait_until="domcontentloaded")
        check_section(page,"faq-page")
        assert not errors,errors
        context.close()
        print(f"PASS: {width}px, all {len(ROUTES)} routes, Resources links and Back/Forward",flush=True)
    browser.close()
server.shutdown()
