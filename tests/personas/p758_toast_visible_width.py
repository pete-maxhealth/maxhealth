"""p758 (Pete 16 Dec): a long message must fit inside the visible screen. Long messages without an Undo button use the full-width notice box (not the shrink-to-fit toast), whatever the browser reports as the viewport width; short ones and ones with Undo stay toasts."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
LONG = 'Premium Max answers any question about your own logged data, in your own words. Ask a follow-up and it builds on the last answer, so you can narrow things down. It quotes your own numbers, says what is missing.'
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    R = "(()=>{const e=document.getElementById('mhLongNoticeBox'),r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(r.top),getComputedStyle(document.getElementById('mhLongNotice')).display]})()"
    ev(f"showToast({LONG!r},null,null,9000)"); pg.wait_for_timeout(400)
    l, r, t, d = ev(R); chk(d == 'flex' and l >= 0 and r <= 360 and t >= 0, f'1: long message box not inside the screen ({l},{r},{t},{d})')
    chk(not ev("document.getElementById('toast').classList.contains('show')"), '2: long message also shown as a toast')
    # the browser lies about the viewport
    ev("Object.defineProperty(window,'visualViewport',{configurable:true,value:{width:640,offsetLeft:0,offsetTop:0,height:700,scale:1,addEventListener(){},removeEventListener(){}}})")
    ev(f"showToast({LONG!r}+' ',null,null,9000)"); pg.wait_for_timeout(400)
    l, r, t, d = ev(R); chk(l >= 0 and r <= 360, f'3: viewport lies, box runs to ({l},{r})')
    # closes on tap
    ev("document.getElementById('mhLongNoticeBox').click()"); pg.wait_for_timeout(200)
    chk(ev("getComputedStyle(document.getElementById('mhLongNotice')).display") == 'none', '4: tap should close it')
    # short message stays a toast; long message WITH Undo stays a toast
    ev("showToast('Saved ✓')"); pg.wait_for_timeout(300)
    chk(ev("document.getElementById('toast').classList.contains('show')") and ev("getComputedStyle(document.getElementById('mhLongNotice')).display") == 'none', '5: short message should stay a toast')
    ev(f"showToast({LONG!r}+'  ','Undo',()=>{{}},4000)"); pg.wait_for_timeout(300)
    chk(ev("!!document.querySelector('#toast .toast-undo')"), '6: a long message with Undo must stay a toast with its button')
    chk(not errs, f'7: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
