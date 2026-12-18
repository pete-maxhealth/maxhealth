"""p787 (18 Dec 2026): Settings > My AIs has a 'Watch it on video' link to the published clip (id 7ncHsBVX8i0), opening in a new tab, visible and styled like the sheet footers, and translated in German."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2000); ev = page.evaluate
    a = ev("(()=>{const e=document.getElementById('myAIsVideo');return e?{h:e.href,t:e.target,x:e.textContent.trim(),c:getComputedStyle(e).color}:null})()")
    if not a: f.add('BUG', 'no My AIs video link')
    else:
        if 'youtube.com/watch?v=7ncHsBVX8i0' not in a['h']: f.add('BUG', f"wrong href {a['h']}")
        if a['t'] != '_blank': f.add('BUG', 'link does not open in a new tab')
        if 'Watch it on video' not in a['x']: f.add('BUG', f"text {a['x']}")
    ev("localStorage.setItem('mh_lang','de');0"); page.goto('http://localhost:5757/'); page.wait_for_timeout(2500)
    de = ev("(document.getElementById('myAIsVideo')||{}).textContent")
    if not de or 'Watch it on video' in de: f.add('BUG', f'not translated in German: {de}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
