"""p744 (Pete 14 Dec: new screens scrollable with quick up / down arrows): an open bottom sheet that is long enough to scroll shows the up/down arrows and they move it; none show for a short sheet or with no sheet open."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 600}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    VIS = "(()=>{const a=document.getElementById('mhSheetArrows');return a&&a.style.display!=='none'&&getComputedStyle(a).display!=='none'})()"
    chk(not ev(VIS), '1: arrows showing with no sheet open')
    ev("document.getElementById('missedDayModal').style.display='flex'"); pg.wait_for_timeout(800)
    chk(ev(VIS), '2: arrows missing on a long sheet')
    chk(ev("getComputedStyle(document.getElementById('mhSheetUp')).display")=='none', '3: up arrow shown at the top')
    pg.click('#mhSheetDown'); pg.wait_for_timeout(1200)
    chk(ev("(()=>{const p=document.getElementById('missedDayModal').firstElementChild;return p.scrollTop+p.clientHeight>=p.scrollHeight-4})()"), '4: Down did not reach the end')
    pg.wait_for_timeout(600)
    chk(ev("getComputedStyle(document.getElementById('mhSheetUp')).display")!='none' and ev("getComputedStyle(document.getElementById('mhSheetDown')).display")=='none', '5: arrows did not swap at the end')
    pg.click('#mhSheetUp'); pg.wait_for_timeout(1200)
    chk(ev("document.getElementById('missedDayModal').firstElementChild.scrollTop")<4, '6: Up did not reach the top')
    ev("document.getElementById('missedDayModal').style.display='none'"); pg.wait_for_timeout(800)
    chk(not ev(VIS), '7: arrows left behind after the sheet closed')
    ev("mhMaxOpen()"); pg.wait_for_timeout(800)
    ev("document.getElementById('mhMaxModal').firstElementChild.scrollHeight>document.getElementById('mhMaxModal').firstElementChild.clientHeight+40") and chk(ev(VIS), '8: arrows missing on the Max sheet')
    chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
