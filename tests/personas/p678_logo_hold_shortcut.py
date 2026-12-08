"""Persona 678 (v3.10.1684, hidden-until-found v3.10.1686): press-and-hold the MaxedHealth logo opens Settings at Max's two switches; a normal tap still opens the daily insight; the hold does not also open the insight; the switches stay reachable from normal Settings search.
NOT covered: a real finger on a real phone (long-press timing, Android context menu)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', has_touch=True); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    chk(ev("document.documentElement.classList.contains('mh-max-hidden')"), '0a: tile should be hidden until found')
    chk(ev("(()=>{const e=document.getElementById('title-set-max');return !!e && getComputedStyle(e).display==='none'})()"), '0b: tile heading should not be displayed')
    chk(ev("!SITE_SEARCH_SETTINGS.some(x => x.key === 'set-max')"), '0c: search list should not reveal it before it is found')
    box = pg.locator('#appLogo').bounding_box(); x, y = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
    # short tap = insight
    pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(120); pg.mouse.up(); pg.wait_for_timeout(600)
    chk(ev("!!document.getElementById('insightOverlay')"), '1: a short tap should still open the daily insight')
    ev("dismissInsight()"); pg.wait_for_timeout(400)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") != 'maintab-settings', '2: short tap went to Settings')
    # hold = Settings at the Max tile, no insight
    pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(1000); pg.mouse.up(); pg.wait_for_timeout(900)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '3: hold did not open Settings')
    chk(ev("!!document.getElementById('settingMaxEggs') && document.getElementById('settingMaxEggs').offsetParent !== null"), '4: Max switches not visible after hold')
    chk(ev("!document.getElementById('insightOverlay')"), '5: hold also opened the insight')
    chk(ev("localStorage.getItem('mh_max_found')") == '1' and ev("!document.documentElement.classList.contains('mh-max-hidden')"), '4b: found flag not set after the hold')
    pg.reload(); pg.wait_for_timeout(3000)
    chk(ev("!document.documentElement.classList.contains('mh-max-hidden')"), '4c: tile hidden again after reload (should stay once found)')
    # phone behaviour: Chrome on Android cancels the pointer during a long press, then fires contextmenu
    ev("localStorage.removeItem('mh_max_found'); mhMaxTileApply(); switchTab('today', document.getElementById('maintab-today'))"); pg.wait_for_timeout(300)
    ev("(()=>{const l=document.getElementById('appLogo');l.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,clientX:20,clientY:20,pointerType:'touch'}));setTimeout(()=>l.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerType:'touch'})),200)})()")
    pg.wait_for_timeout(1200)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '7: a pointercancel during the hold must not stop it')
    ev("localStorage.removeItem('mh_max_found'); mhMaxTileApply(); switchTab('today', document.getElementById('maintab-today'))"); pg.wait_for_timeout(300)
    ev("(()=>{const l=document.getElementById('appLogo');l.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,clientX:20,clientY:20,pointerType:'touch'}));l.dispatchEvent(new PointerEvent('pointercancel',{bubbles:true,pointerType:'touch'}));l.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true}))})()"); pg.wait_for_timeout(900)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '8: the browser long-press (contextmenu) alone must trigger it')
    # moving the finger away cancels
    ev("localStorage.removeItem('mh_max_found'); mhMaxTileApply(); switchTab('today', document.getElementById('maintab-today'))"); pg.wait_for_timeout(300)
    ev("(()=>{const l=document.getElementById('appLogo');l.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,clientX:20,clientY:20,pointerType:'touch'}));setTimeout(()=>document.dispatchEvent(new PointerEvent('pointermove',{bubbles:true,clientX:90,clientY:20,pointerType:'touch'})),150)})()")
    pg.wait_for_timeout(1000)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") != 'maintab-settings', '9: dragging away should cancel the hold')
    # three quick taps (the insight overlay covers the logo after tap 1, so taps 2 and 3 land on the overlay)
    ev("localStorage.removeItem('mh_max_found'); mhMaxTileApply(); switchTab('today', document.getElementById('maintab-today')); if(document.getElementById('insightOverlay')) dismissInsight()"); pg.wait_for_timeout(500)
    box = pg.locator('#appLogo').bounding_box(); x, y = box['x'] + box['width'] / 2, box['y'] + box['height'] / 2
    for _ in range(3): pg.mouse.click(x, y); pg.wait_for_timeout(180)
    pg.wait_for_timeout(700)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '10: three quick taps did not open the Max switches')
    chk(ev("!document.getElementById('insightOverlay')"), '11: insight card left open after three taps')
    ev("localStorage.removeItem('mh_max_found'); mhMaxTileApply(); switchTab('today', document.getElementById('maintab-today'))"); pg.wait_for_timeout(500)
    for _ in range(2): pg.mouse.click(x, y); pg.wait_for_timeout(180)
    pg.wait_for_timeout(1500)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") != 'maintab-settings', '12: two taps must not trigger it')
    ev("if(document.getElementById('insightOverlay')) dismissInsight()"); pg.wait_for_timeout(300)
    for _ in range(2): pg.mouse.click(x, y); pg.wait_for_timeout(180)
    pg.wait_for_timeout(1500); pg.mouse.click(x, y); pg.wait_for_timeout(500)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") != 'maintab-settings', '13: taps far apart in time must not add up')
    # still reachable the normal way
    chk(ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'set-max')"), '6: not in search list')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
