"""Persona 840 (v3.10.1953): Ask Max in the Smart style (greeting, round ask box, coloured tiles) still opens, takes a request and closes; Classic unchanged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2200)
    ev("setVisualTheme('smart'); mhMaxOpen(); 0"); page.wait_for_timeout(1200)
    vis = lambda s: ev(f"(()=>{{const e=document.querySelector('{s}'); return !!(e&&e.offsetHeight)}})()")
    if not vis('.mh-max-hello'): f.add('BUG', 'no greeting')
    if ev("[...document.querySelectorAll('.mh-max-card')].some(c=>c.querySelectorAll('.v > .mh-smart').length!==1)"): f.add('BUG', 'a card has no or two drawings')
    st = [vis('#mhMaxMic .mh-mic-e'), vis('#mhMaxEgNote'), ev("document.getElementById('mhMaxMic').innerHTML.slice(0,160)"), ev("(()=>{const e=document.querySelector('#mhMaxMic .mh-mic-s'); return e?e.getBoundingClientRect().width:null})()")]
    if not st[3] or st[0] or st[1]: f.add('BUG', f'mic or extra text wrong {st}')
    page.locator('.mh-max-card').first.click(); page.wait_for_timeout(800)
    if not ev("document.querySelectorAll('.mh-max-card.on .mh-max-chip').length"): f.add('BUG', 'card does not open its choices')
    ev("document.getElementById('mhMaxInput').value='how much protein have I had today'; mhMaxSubmit(); 0"); page.wait_for_timeout(1200)
    if not ev("document.getElementById('mhMaxOut').innerText.trim().length"): f.add('BUG', 'no answer')
    ev("mhMaxClose(); setVisualTheme('none'); mhMaxOpen(); 0"); page.wait_for_timeout(1000)
    if vis('.mh-max-hello') or vis('.mh-max-card .mh-smart') or ev("document.querySelector('#mhMaxMic .mh-mic-s').getBoundingClientRect().width") or not vis('#mhMaxMic .mh-mic-e'): f.add('BUG', 'Classic Max changed')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
