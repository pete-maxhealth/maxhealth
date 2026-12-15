"""Persona 740 (C3, Pete 14 Dec: Nutrients should sit with calories and macros, behind the title as a layer over the 4 boxes, closed with a close button): by default the Nutrients card is not a separate dashboard card; a button in the Calories & macros title opens it as a layer that covers the four boxes, the standard X closes it, open/shut is remembered over a reload, hiding Nutrients in the Filter removes the button, the Settings switch puts it back as its own card in its old place, and re-ordering code does not pull it out of an open layer.
NOT covered: logging while the layer is open on a real device; the site-search jump (checked in p741 if added)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
VIS = "id=>{const e=document.getElementById(id);return !!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden'}"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    v = lambda i: ev(f"({VIS})('{i}')")
    chk(not v('dashSection-fibre'), '1: Nutrients still shows as its own card by default')
    chk(v('macrosNutBtn'), '2: no Nutrients button in the Calories & macros title')
    chk(v('calCurrent'), '2b: the four boxes are not showing by default')
    ev("document.getElementById('macrosNutBtn').click()"); pg.wait_for_timeout(300)
    chk(v('macrosNutLayer') and v('fibreAmount') and not v('calCurrent'), f"3: layer open: layer={v('macrosNutLayer')} fibre={v('fibreAmount')} boxes={v('calCurrent')}")
    chk(ev("document.getElementById('dashSection-fibre').parentNode.id") == 'macrosNutrientsMount', '3b: card not inside the layer')
    chk(len(ev("(document.getElementById('fibreAmount').textContent||'').trim()")) > 0, '3c: Nutrients values empty in the layer')
    ev("applyDashboardOrder();mhDcApply()"); chk(ev("document.getElementById('dashSection-fibre').parentNode.id") == 'macrosNutrientsMount', '4: reorder pulled the card out of the open layer')
    pg.reload(); pg.wait_for_timeout(3500)
    chk(v('macrosNutLayer') and v('fibreAmount'), '5: open layer not remembered after reload')
    ev("document.querySelector('#macrosNutLayer .mh-x').click()"); pg.wait_for_timeout(300)
    chk(not v('macrosNutLayer') and v('calCurrent') and not v('dashSection-fibre'), '6: X did not close the layer back to the four boxes')
    chk(ev("document.querySelector('#macrosNutLayer .mh-x').className") == 'mh-x', '6b: close control is not the standard mh-x')
    ev("document.getElementById('macrosNutBtn').click()"); ev("toggleDashboardSectionHidden('fibre')"); pg.wait_for_timeout(300)
    chk(not v('macrosNutBtn') and not v('macrosNutLayer') and v('calCurrent'), '7: hiding Nutrients in the Filter left the button or layer')
    ev("toggleDashboardSectionHidden('fibre')"); pg.wait_for_timeout(300); chk(v('macrosNutBtn'), '7b: unhide did not bring the button back')
    ev("mhNutToggleMode()"); pg.wait_for_timeout(300)
    chk(v('dashSection-fibre') and not v('macrosNutBtn'), '8: switch off: Nutrients is not its own card again')
    order = ev("[...document.getElementById('dashSection-fibre').parentNode.children].map(c=>c.id).filter(Boolean)")
    chk(order.index('dashSection-fibre') > order.index('dashSection-macros') and (ev("getDashboardOrder().indexOf('fibre')") > ev("getDashboardOrder().indexOf('macros')")), f'8b: own-card place wrong {order}')
    ev("mhNutToggleMode()"); ev("mhNutLayer(true)"); ev("mhDoResetLayout(mhLayoutKeys(null))"); pg.wait_for_timeout(4000)
    chk(not v('macrosNutLayer'), '9: Reset layout left the layer open')
    # 11 search: the Nutrients entry exists and opens the layer (also when the card was hidden), the Calories & macros entry exists
    ev("mhNutLayer(false)"); ev("toggleDashboardSectionHidden('fibre')")
    have = ev("SITE_SEARCH_SETTINGS.filter(e=>/^(dash-fibre|dash-macros)$/.test(e.key)).map(e=>e.key)"); chk(sorted(have) == ['dash-fibre', 'dash-macros'], f'11: search entries missing {have}')
    ev("siteSearchOpenSettings('dash-fibre','dash','today','dashSection-fibre')"); pg.wait_for_timeout(900)
    chk(v('macrosNutLayer') and v('fibreAmount') and not ev("getDashboardHidden().includes('fibre')"), '11b: search for Nutrients did not open the layer (and unhide the card)')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
