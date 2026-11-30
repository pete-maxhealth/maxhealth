"""Persona 599 (v3.10.1559): My cupboards opens fully closed on each visit to Shopping, one Close all button on the card shuts everything, folds stay put through actions inside a visit."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
NAMES = ['Chicken breast', 'Salmon fillet', 'Rice', 'Pasta', 'Apple', 'Broccoli', 'Milk', 'Cheddar', 'Bread', 'Olive oil', 'Eggs', 'Butter']
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    items = {n.lower().replace(' ', ''): {'key': n.lower().replace(' ', ''), 'name': n, 'base': 'g', 'level': 500, 'reorder': 100, 'serving': 50} for n in NAMES}
    ev("o => localStorage.setItem(MH_STOCK_KEY, JSON.stringify({enabled:true, ledger:[], imports:[], items:o}))", items)
    ev("localStorage.setItem('mh_shop_pane','stock')"); page.reload(); page.wait_for_timeout(1500)
    ev("document.getElementById('onboardingOverlay')?.remove()")
    shut = lambda: ev("[...document.querySelectorAll('[data-cb-aisle]')].map(e => e.innerText.trim().startsWith('▸'))")
    pill = lambda t: ev("t => document.querySelector(\"#subtabs-log .sub-tab[onclick*='\" + t + \"']\")?.click()", t)
    # open the Shopping tab through its pill: closed on arrival
    ev("switchTabById('hist')"); page.wait_for_timeout(300); pill('shop'); page.wait_for_timeout(500)
    s0 = shut(); check('first visit: there are aisle sections and every one is closed', len(s0) >= 3 and all(s0), s0)
    check('the card header has one Close all button', ev("!!document.querySelector('#stockctlCard #mhCbCloseAllTop button')"))
    # open two aisles by hand, then do an action inside the visit
    ev("mhCbFold('a1'); mhCbFold('a2')"); page.wait_for_timeout(300); s1 = shut()
    check('two aisles opened by hand', s1.count(False) == 2, s1)
    ev("mhShopRender()"); check('an ordinary re-draw inside the visit keeps them as left (4 Nov rule)', shut() == s1)
    ev("mhShopOpen()"); page.wait_for_timeout(400); check('a jump into Shopping from inside the app keeps them as left', shut() == s1, shut())
    # Close all
    ev("document.querySelector('#mhCbCloseAllTop button').click()"); page.wait_for_timeout(300)
    check('Close all shuts every aisle', all(shut()), shut())
    check('Close all also shuts Use soon and Filtered', ev("mhCbIsShut('soon')") is True and ev("!!_shopUi.heldOpen") is False)
    # reopen, leave through a sibling pill and come back through the pill: new visit, closed
    ev("mhCbFold('a1'); mhCbFold('a3')"); page.wait_for_timeout(300); check('reopened some', not all(shut()))
    pill('library'); page.wait_for_timeout(400); pill('shop'); page.wait_for_timeout(500)
    check('leaving to Library and back via the pill is a new visit: all closed', all(shut()), shut())
    # leave through another main tab and come back
    ev("mhCbFold('a1')"); page.wait_for_timeout(300)
    ev("switchTabById('settings')") if False else ev("switchTab('today')"); page.wait_for_timeout(300); ev("switchTab('log')"); page.wait_for_timeout(500)
    check('leaving to Today and coming back is a new visit: all closed', all(shut()), shut())
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
