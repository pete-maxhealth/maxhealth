"""Persona 846 (v3.10.1958, Pete: the other screens should look as warm as Log): in Smart the typewriter lettering is replaced on the screens he named, buttons are soft, headers are cards; other styles are unchanged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
MONO = """()=>[...document.querySelectorAll('.view.active .subview.active *, .view.active .subview.active button')].filter(e=>e.offsetParent && [...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()) && /^"?Space Mono/.test(getComputedStyle(e).fontFamily)).slice(0,5).map(e=>e.tagName+' '+e.textContent.trim().slice(0,30))"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2000)
    for style, smart in (('smart', True), ('none', False), ('smart', True)):
        ev(f"setVisualTheme('{style}'); 0")
        for tab, sub in (('today', 'supplements'), ('log', 'hist'), ('log', 'library'), ('settings', 'manage')):
            ev(f"switchTab('{tab}'); " + (f"switchSubTab('{tab}','{sub}')" if sub != 'manage' else '0')); page.wait_for_timeout(700)
            mono = ev(MONO)
            if smart and mono: f.add('BUG', f'{style} {sub}: typewriter lettering left {mono}')
        ev("switchTab('log'); switchSubTab('log','hist')"); page.wait_for_timeout(500)
        radius = ev("getComputedStyle(document.querySelector('#histScroll .mh-headcard')).borderTopLeftRadius")
        if (radius == '20px') != smart: f.add('BUG', f'{style}: header card radius {radius}')
    q = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); q.goto('http://localhost:5757/'); q.wait_for_timeout(1200)
    q.evaluate("state.onboarded=true; saveState(); setVisualTheme('smart'); 0"); q.reload(); q.wait_for_timeout(2000)
    got = q.evaluate("[localStorage.getItem('mh_visual_theme'), document.documentElement.getAttribute('data-visual-theme'), !!document.getElementById('mhSmartType')]")
    if got != ['smart', 'smart', True]: f.add('BUG', f'after reload {got}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
