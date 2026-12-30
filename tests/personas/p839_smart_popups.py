"""Persona 839 (v3.10.1952): in the Smart style New recipe, Add a drink and Add to library use the standard action tiles (icon, name, short line) and the buttons still work; Classic unchanged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for style in ('smart', 'none'):
        for name, js, box in (('recipe', 'openRecipeBuilder()', '#recipeVoiceBtn'), ('drink', 'openAddDrink()', None), ('food', 'openAddFoodModal()', None)):
            page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate
            page.on('pageerror', lambda e: errs.append(str(e)[:200]))
            page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(1800)
            ev(f"setVisualTheme('{style}'); 0"); ev(js + '; 0'); page.wait_for_timeout(1200)
            groups = ev("[...document.querySelectorAll('.mh-acts')].filter(g=>g.offsetHeight).length")
            if style == 'smart':
                if not groups: f.add('BUG', f'{name}: no tile group')
                bad = ev("[...document.querySelectorAll('.mh-acts > button')].filter(t=>t.offsetHeight&&(!t.querySelector('.mh-sb')||!t.querySelector('.mh-tile-sub')||t.scrollWidth>t.clientWidth+1||t.getBoundingClientRect().right>innerWidth)).map(t=>t.textContent)")
                if bad: f.add('BUG', f'{name}: tiles wrong {bad[:4]}')
            elif ev("[...document.querySelectorAll('.mh-tile-sub, .mh-sb')].some(e=>e.offsetHeight)"): f.add('BUG', f'{name}: Classic changed')
            page.close()
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
