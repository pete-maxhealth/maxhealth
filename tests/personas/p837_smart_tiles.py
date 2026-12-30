"""Persona 837 (v3.10.1950): in the Smart style the shopping action tiles match the Log tiles (circle icon, name, short line), fit the screen and still work; other styles unchanged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris'); 0"); page.wait_for_timeout(2500)
    ev("const o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; setVisualTheme('smart'); switchTab('log'); switchSubTab('log','shop'); 0"); page.wait_for_timeout(1500)
    tiles = '#shopScroll .mh-tile'
    n = ev(f"document.querySelectorAll('{tiles}').length")
    if not n: f.add('BUG', 'no tiles on Shopping')
    bad = ev(f"[...document.querySelectorAll('{tiles}')].filter(t=>t.offsetHeight&&(!t.querySelector('.mh-sb')||!t.querySelector('.mh-tile-sub')||t.querySelectorAll('.mh-tile-sub').length>1||t.scrollWidth>t.clientWidth+1||t.getBoundingClientRect().right>innerWidth)).map(t=>t.textContent)")
    if bad: f.add('BUG', f'tiles wrong: {bad[:4]}')
    el = page.locator(tiles).first
    if el.count() and el.is_visible(): el.scroll_into_view_if_needed(); page.screenshot(path='/tmp/lay/tiles.png')
    page.locator(tiles, has_text='Quick list').first.click(); page.wait_for_timeout(900)
    if ev(f"!!document.querySelector('{tiles}') && document.querySelector('{tiles}').offsetHeight>0 && document.getElementById('shopScroll').innerText.includes('My usuals (')"): f.add('BUG', 'tile did not open its view')
    ev("mhShopView('list'); setVisualTheme('none'); 0"); page.wait_for_timeout(1200)
    if ev(f"[...document.querySelectorAll('{tiles} .mh-tile-sub, {tiles} .mh-sb')].some(e=>e.offsetHeight)"): f.add('BUG', 'Classic tiles changed')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
