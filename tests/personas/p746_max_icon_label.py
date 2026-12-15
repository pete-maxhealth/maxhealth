"""p746 (Pete 15 Dec: "their name appears under apart from Max"): the Max icon shows its name while the Max sheet is open, like the other icons do when chosen, and loses it when the sheet closes; the other tabs are unchanged."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
L = "(()=>{const e=document.querySelector('#mainbtn-max .mh-tl');return !!e&&getComputedStyle(e).display!=='none'&&e.textContent.trim().length>0})()"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 760}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    chk(ev("!!document.querySelector('#mainbtn-max .mh-tl')"), '0: Max has no label element (icon pack without a Max icon?)')
    chk(not ev(L), '1: Max name showing with the sheet closed')
    pg.click('#mainbtn-max'); pg.wait_for_timeout(500)
    chk(ev(L), '2: Max name not showing while its sheet is open')
    chk(ev("document.querySelector('#mainbtn-max .mh-tl').textContent.trim().toUpperCase()")=='MAX', '3: label text is not MAX')
    ev("mhMaxClose()"); pg.wait_for_timeout(300)
    chk(not ev(L), '4: Max name left behind after closing')
    pg.click('#mainbtn-max'); pg.wait_for_timeout(300); pg.click('#mhMaxModal .mh-x'); pg.wait_for_timeout(300)
    chk(not ev(L), '5: Max name left behind after the close button')
    # other tabs: only the chosen one shows a name
    pg.click('#maintab-insights'); pg.wait_for_timeout(300)
    n = ev("[...document.querySelectorAll('#mainTabRow .tab .mh-tl')].filter(e=>getComputedStyle(e).display!=='none').length")
    chk(n == 1, f'6: expected exactly one name showing with Max closed, got {n}')
    chk(not errs, f'7: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
