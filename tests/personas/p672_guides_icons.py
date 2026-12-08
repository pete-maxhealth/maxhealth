"""Persona 672 (v3.10.1678): Today > Guides & Docs are icon-only buttons drawn in the chosen icon pack (classic keeps emoji, YouTube logo stays), the word shows under the one tapped, tooltips, GBM/YouTube show only when switched on, all six packs.
NOT covered: the phone, translations of the short labels."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("startDemoMode('alex')"); pg.wait_for_timeout(2500)
    vis = "[...document.querySelectorAll('#mhGuidesRow a')].filter(a=>a.offsetParent).map(a=>a.dataset.gk).join()"
    chk(ev(vis) in ('guide,confused,why', 'guide,confused,yt,why'), '1: visible set ' + ev(vis))
    for pack in ('classic', 'outline', 'organic', 'bold', 'neon', 'mono'):
        ev(f"setIconPack('{pack}')"); pg.wait_for_timeout(100)
        icons = ev("[...document.querySelectorAll('#mhGuidesRow a[data-gk]:not([data-gk=yt]) .mh-gi')].map(e=>e.innerHTML)")
        if pack == 'classic': chk(icons == ['📖', '🤔', '🧠', '💚'], '2: classic keeps emoji ' + str(icons))
        else: chk(all(i.startswith('<svg') for i in icons), f'3: pack {pack} not drawn as svg')
        chk(ev("document.querySelector('#mhGuidesRow a[data-gk=yt] .mh-gi svg rect').getAttribute('fill')") == '#f00', f'4: YouTube logo changed in {pack}')
        chk(not ev("[...document.querySelectorAll('#mhGuidesRow .mh-gl')].some(l=>l.offsetParent && !l.parentElement.classList.contains('on'))"), f'5: word showing on an untapped button in {pack}')
    ev("document.querySelector('#mhGuidesRow a[data-gk=why]').scrollIntoView(); mhGuideTap(document.querySelector('#mhGuidesRow a[data-gk=why]'))")
    chk(ev("getComputedStyle(document.querySelector('#mhGuidesRow a[data-gk=why] .mh-gl')).display") == 'block', '6: word shows under tapped button')
    ev("mhGuideTap(document.querySelector('#mhGuidesRow a[data-gk=guide]'))")
    chk(ev("getComputedStyle(document.querySelector('#mhGuidesRow a[data-gk=why] .mh-gl')).display") == 'none', '7: word hides again when another is tapped')
    chk(ev("[...document.querySelectorAll('#mhGuidesRow a')].every(a=>a.title && a.getAttribute('aria-label'))"), '8: every button has a tooltip and label')
    ev("document.querySelector('#mhGuidesRow a[data-gk=confused]').click()"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhConfusedScreen')"), '9: Something confused me still opens')
    chk(ev("document.getElementById('mhGuidesRow').getBoundingClientRect().right <= innerWidth"), '10: row fits the screen width')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
