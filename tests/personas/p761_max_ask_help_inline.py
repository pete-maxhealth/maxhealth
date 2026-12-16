"""p761 (Pete 16 Dec): the "?" beside Ask anything opens its explanation in place inside the Max sheet (no toast), stays inside the sheet's width, and a second tap closes it."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("mhMaxOpen()"); pg.wait_for_timeout(1200)
    chk(ev("getComputedStyle(document.getElementById('mhMaxAskHelp')).display") == 'none', '1: help should start closed')
    ev("document.getElementById('mhMaxAskQ').click()"); pg.wait_for_timeout(300)
    r = ev("(()=>{const e=document.getElementById('mhMaxAskHelp'),b=e.getBoundingClientRect();return {d:getComputedStyle(e).display,l:Math.round(b.left),r:Math.round(b.right),t:e.textContent.length,toast:document.getElementById('toast').classList.contains('show')}})()")
    chk(r['d'] == 'block' and r['t'] > 100, f'2: help did not open {r}')
    chk(r['l'] >= 0 and r['r'] <= 360, f'3: help runs outside the screen {r}')
    chk(not r['toast'], f'4: still shows a toast {r}')
    ev("document.getElementById('mhMaxAskQ').click()"); pg.wait_for_timeout(200)
    chk(ev("getComputedStyle(document.getElementById('mhMaxAskHelp')).display") == 'none', '5: second tap should close it')
    chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
