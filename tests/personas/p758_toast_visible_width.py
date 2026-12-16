"""p758 (Pete 16 Dec): a long toast must fit inside what is visible. When the layout is wider than the visible screen (visual viewport narrower), the toast is sized and centred on the visible part."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
LONG = 'Premium Max answers any question about your own logged data, in your own words. Ask a follow-up and it builds on the last answer, so you can narrow things down. It quotes your own numbers, says what is missing, and labels health claims Proven, Early Stage or Speculative.'
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 400, 'height': 740}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    R = "(()=>{const r=document.getElementById('toast').getBoundingClientRect();return [Math.round(r.left),Math.round(r.right)]})()"
    ev(f"showToast({LONG!r},null,null,9000)"); pg.wait_for_timeout(600)
    l, r = ev(R); chk(l >= 0 and r <= 400, f'1: normal screen, toast outside the screen ({l},{r})')
    # layout wider than the visible screen: visible part is 300 wide
    ev("Object.defineProperty(window,'visualViewport',{configurable:true,value:{width:300,offsetLeft:0,offsetTop:0,height:700,scale:1,addEventListener(){},removeEventListener(){}}})")
    ev(f"showToast({LONG!r}+' ',null,null,9000)"); pg.wait_for_timeout(600)
    l, r = ev(R); chk(l >= 0 and r <= 300, f'2: visible width 300, toast runs to ({l},{r})')
    # the visual viewport LIES (reports 640 wide on a 400 screen, as Pete's phone seemed to): the measured fit still keeps the toast on the screen
    ev("Object.defineProperty(window,'visualViewport',{configurable:true,value:{width:640,offsetLeft:0,offsetTop:0,height:700,scale:1,addEventListener(){},removeEventListener(){}}})")
    ev(f"showToast({LONG!r}+'  ',null,null,9000)"); pg.wait_for_timeout(700)
    l, r = ev(R); chk(l >= 0 and r <= 400, f'2b: viewport reports 640 on a 400 screen, toast runs to ({l},{r})')
    chk(not errs, f'3: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
