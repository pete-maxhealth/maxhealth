"""Persona 678 (v3.10.1689): the MaxedHealth wordmark has two tap targets: MAXED opens the daily insight (the quote) as always; HEALTH opens Max's two switches (Settings, centred, with a "you found it" message, no insight card). The tile stays hidden in Settings and Settings search until found, then stays. Tap target is big enough for a thumb.
NOT covered: a real finger on a real phone."""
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
    chk(ev("(()=>{const e=document.getElementById('title-set-max');return !!e && e.getClientRects().length===0})()"), '0b: tile heading should not be displayed')
    chk(ev("!SITE_SEARCH_SETTINGS.some(x => x.label.startsWith('Max: playful'))"), '0c: search list should not reveal it before it is found')
    rect = lambda sel: pg.locator(sel).bounding_box()
    lg, hl = rect('#appLogo'), rect('#appLogoDefault > span')
    chk(lg['height'] >= 36, '1: tap target too short for a thumb: %s' % lg['height'])
    mx = rect('#appLogoDefault')['x'] + 4; my = lg['y'] + lg['height'] / 2
    hx = hl['x'] + hl['width'] / 2
    # MAXED = the quote
    pg.touchscreen.tap(mx, my); pg.wait_for_timeout(700)
    chk(ev("!!document.getElementById('insightOverlay')"), '2: tapping MAXED should open the daily insight')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") != 'maintab-settings', '3: MAXED went to Settings')
    ev("dismissInsight()"); pg.wait_for_timeout(500)
    # HEALTH = the switches
    pg.touchscreen.tap(hx, my); pg.wait_for_timeout(2600)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '4: tapping HEALTH did not open Settings')
    chk(ev("!document.getElementById('insightOverlay')"), '5: HEALTH also opened the insight')
    chk(ev("(()=>{const r=document.getElementById('title-set-max').getBoundingClientRect();const bar=document.getElementById('mainTabRow').getBoundingClientRect();return r.top>=bar.bottom-2 && r.bottom<=innerHeight})()"), '6: the Max heading should be in view below the top bar')
    chk('found Max' in ev("document.body.innerText"), '7: no "you found it" message')
    chk(ev("!!document.getElementById('settingMaxEggs') && document.getElementById('settingMaxEggs').offsetParent !== null"), '8: switches not visible')
    chk(ev("localStorage.getItem('mh_max_found')") == '1' and ev("SITE_SEARCH_SETTINGS.some(x => x.label.startsWith('Max: playful'))"), '9: found flag / search entry missing')
    pg.reload(); pg.wait_for_timeout(3000)
    chk(ev("!document.documentElement.classList.contains('mh-max-hidden')"), '10: tile hidden again after reload')
    chk(ev("document.getElementById('settingMaxEggs').checked") is False and ev("document.getElementById('settingMaxPlayful').checked") is False, '11: switches should start off')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
