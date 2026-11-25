"""Persona 549 (v3.10.1503): adding water (+250/+500/custom) now offers Undo on the toast, as Reset does. Undo puts back the amount and the 'last added' stamp, survives reload, and a target-reached celebration is one message with the Undo and can fire again after Undo. Invented data only."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500); ev = page.evaluate
    ev("state.onboarded=true; saveState(); var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; localStorage.setItem('mh_target_water','2000')")
    # accidental +500, then Undo
    ev("state.waterToday=750; state.waterLast=null; saveState(); updateDashboard()")
    ev("logWater(500)"); page.wait_for_timeout(300)
    ev("state.waterToday") == 1250 or f.add('FAIL', 'add 500 did not add: %s' % ev("state.waterToday"))
    page.locator('#toast .toast-undo').count() or f.add('FAIL', '+500: no Undo on the toast')
    page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(300)
    ev("state.waterToday") == 750 or f.add('FAIL', 'Undo did not take the 500ml back: %s' % ev("state.waterToday"))
    ev("state.waterLast") is None or f.add('FAIL', 'Undo left the Last added stamp: %s' % ev("state.waterLast"))
    page.reload(); page.wait_for_timeout(1500)
    ev("state.waterToday") == 750 or f.add('FAIL', 'Undo not saved across reload: %s' % ev("state.waterToday"))
    # custom amount also offers Undo
    ev("_addWaterAndCelebrate(300, '+300ml added')"); page.wait_for_timeout(200)
    page.locator('#toast .toast-undo').count() or f.add('FAIL', 'custom add: no Undo')
    page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(300)
    # target reached: celebration is part of the same toast, Undo still there, and can fire again after Undo
    ev("state.waterToday=1700; saveState(); localStorage.removeItem('mh_water_celebrated_'+todayStr())")
    ev("logWater(500)"); page.wait_for_timeout(300)
    t = ev("document.getElementById('toast').innerText")
    ('target reached' in t) or f.add('FAIL', 'celebration missing from the toast: %r' % t)
    page.locator('#toast .toast-undo').count() or f.add('FAIL', 'celebration hid the Undo')
    page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(300)
    ev("state.waterToday") == 1700 or f.add('FAIL', 'Undo after target did not restore 1700: %s' % ev("state.waterToday"))
    ev("localStorage.getItem('mh_water_celebrated_'+todayStr())") is None or f.add('FAIL', 'celebration flag not cleared by Undo')
    ev("logWater(500)"); page.wait_for_timeout(300)
    'target reached' in ev("document.getElementById('toast').innerText") or f.add('FAIL', 'celebration did not fire again after Undo')
    # not undone: stands
    page.wait_for_timeout(300); ev("state.waterToday") == 2200 or f.add('FAIL', 'add did not stand: %s' % ev("state.waterToday"))
    errs and f.add('JS-exception', errs[0])
print('findings', len(f)); [print(' ', x) for x in f]; sys.exit(1 if [x for x in f if x[0] in ('FAIL', 'JS-exception')] else 0)
