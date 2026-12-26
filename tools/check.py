"""Open the app and every recipe, and stop with an error if anything is broken. Run from the repository folder.
Needs: pip install playwright && playwright install chromium (often already there)."""
import threading,http.server,sys,json,re,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=v.serve_forever,daemon=True).start()
u=f'http://127.0.0.1:{v.server_port}/';bad=[]
for l in re.findall(r'\b(?:F|BIG)=(\[.*?\])',open('sw.js').read()):bad+=[f for f in json.loads(l) if f!='./' and not os.path.exists(f)]
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':390,'height':844});g.on('pageerror',lambda e:bad.append(str(e)));g.on('response',lambda r:bad.append(r.url) if r.status>399 else None)
    g.goto(u);g.wait_for_selector('.tile');ids=g.evaluate("[...document.querySelectorAll('.tile a')].map(a=>a.hash)");print(g.inner_text('#found'),'|',g.inner_text('#ver'))
    for h in ids:
        g.goto(u+h);g.wait_for_selector('.two');g.wait_for_function("[...document.querySelectorAll('.cards img')].every(i=>i.complete)")
        t=g.inner_text('#app')
        if 'undefined' in t or 'NaN' in t or g.evaluate("[...document.querySelectorAll('.cards img')].some(i=>!i.naturalWidth)"):bad.append(h)
print('PROBLEMS '+str(bad) if bad else f'OK, {len(ids)} recipes');sys.exit(bool(bad))
