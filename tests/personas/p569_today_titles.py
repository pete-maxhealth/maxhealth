"""Persona 569 (v3.10.1523): Today tiles Weight, Day mode, Ketosis / Carbs, Calories & macros, Goal check carry a title row with the standard "?"
(same classes as Water); "?" opens/closes the text and the state survives a reload; show/hide, reorder and fold still work; the tile tour now
lists them; Settings > About Screen check checks every screen, returns to Settings and names a forced wide element; Settings search finds it."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
TILES = {'weight': 'Weight', 'daymode': 'Day mode', 'ketosis': 'Ketosis / Carbs', 'macros': 'Calories & macros', 'goalcheck': 'Goal check'}
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(2500); ev = page.evaluate
    ev("document.getElementById('onboardingOverlay')?.remove()")
    for k, title in TILES.items():
        t = ev("(()=>{const c=document.getElementById('dashSection-%s'); const h=c&&c.querySelector('.water-title'); if(!h) return null; const x=h.cloneNode(true); x.querySelector('.mh-nut-btn')?.remove(); return x.textContent.replace(/\\s+/g,' ').trim()})()" % k)
        check(f'{k}: title row "{title}" with ?', bool(t) and title in t and t.endswith('?'), t)
        same = ev("(()=>{const c=document.getElementById('dashSection-%s'); const q=c.querySelector('.water-title .mh-q'); const w=document.querySelector('#dashSection-water .water-title .mh-q'); return !!q && q.className===w.className && q.getAttribute('title')===w.getAttribute('title')})()" % k)
        check(f'{k}: "?" is the same control as Water\'s', same)
        txt = ev("(document.getElementById('%sDetail')||{}).textContent||''" % k)
        check(f'{k}: help text present (over 30 chars)', len(txt) > 30, txt[:40])
    # open / close / reload
    for k in ('weight', 'daymode', 'ketosis', 'macros'):
        vis = lambda: ev("getComputedStyle(document.getElementById('%sDetail')).display !== 'none'" % k)
        check(f'{k}: text hidden at first', not vis())
        ev("document.querySelector('#dashSection-%s .water-title .mh-q').click()" % k); check(f'{k}: tap ? opens the text', vis())
    page.reload(); page.wait_for_timeout(2500)
    check('open state survives a reload', all(ev("getComputedStyle(document.getElementById('%sDetail')).display !== 'none'" % k) for k in ('weight', 'daymode', 'ketosis', 'macros')))
    for k in ('weight', 'daymode', 'ketosis', 'macros'): ev("document.querySelector('#dashSection-%s .water-title .mh-q').click()" % k)
    check('tap again closes them', not any(ev("getComputedStyle(document.getElementById('%sDetail')).display !== 'none'" % k) for k in ('weight', 'daymode', 'ketosis', 'macros')))
    # show / hide, fold, reorder still work
    ev("toggleDashboardSectionHidden('daymode')"); page.wait_for_timeout(300)
    check('daymode: hide works', ev("getComputedStyle(document.getElementById('dashSection-daymode')).display==='none'"))
    ev("toggleDashboardSectionHidden('daymode')"); page.wait_for_timeout(300)
    check('daymode: show again works', ev("getComputedStyle(document.getElementById('dashSection-daymode')).display!=='none'"))
    ev("mhCardBody('macros')"); page.wait_for_timeout(200)
    check('macros: fold hides the body, title row stays', ev("getComputedStyle(document.getElementById('macrosBody')).display==='none' && !!document.querySelector('#dashSection-macros .water-title')"))
    ev("mhCardBody('macros')")
    order0 = ev("[...document.querySelectorAll('[id^=dashSection-]')].map(e=>e.id).join()")
    ev("moveDashboardSection('ketosis','down')"); page.wait_for_timeout(300)
    check('ketosis: reorder still works', ev("[...document.querySelectorAll('[id^=dashSection-]')].map(e=>e.id).join()") != order0)
    ev("moveDashboardSection('ketosis','up')")
    # tile tour lists them
    ev("localStorage.setItem('mh_guide_force','1'); state.onboarded=true; saveState()")
    n = ev("mhGuideTiles().length"); titles = ev("mhGuideTiles().map(t=>t.title).join('|')")
    check('tile tour on Today lists the new tiles', n >= 8 and all(x in titles for x in ('Day mode', 'Weight')), titles)
    # Screen check
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(600)
    check('Settings search list has Screen check', ev("SITE_SEARCH_SETTINGS.some(x=>x.label==='Screen check')"))
    ev("(()=>{const d=document.createElement('div');d.id='testwide';d.style.cssText='width:700px;height:10px;flex:none';document.body.appendChild(d)})()")
    sub0 = ev("document.querySelector('#subtabs-today .sub-tab.active')?.id")
    ev("mhScreenCheck()"); page.wait_for_function("document.getElementById('mhScreenCheckOut').textContent.includes('Looked at')", timeout=60000)
    out = ev("document.getElementById('mhScreenCheckOut').textContent")
    check('Screen check reports version, window and every screen', 'Version v3.10.' in out and all(t in out for t in ('TODAY:', 'LOG:', 'INSIGHTS:', 'SETTINGS:')), out[:200])
    import re as _re
    mm = _re.search(r'Looked at (\d+) screens', out)
    check('Screen check walks the sub-screens too (12 or more)', bool(mm) and int(mm.group(1)) >= 12, out[-120:])
    check('Screen check names a sub-screen', ' > ' in out, out[:400])
    check('Screen check put the Today sub-tab back', ev("document.querySelector('#subtabs-today .sub-tab.active')?.id") == sub0, sub0)
    check('Screen check names the forced wide element', 'testwide' in out, out)
    check('Screen check returns to Settings', ev("document.getElementById('maintab-settings').classList.contains('active') || getComputedStyle(document.getElementById('mhScreenCheckBtn')).display!=='none'"))
    check('no JS errors', not errs, errs[:2])
    br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
