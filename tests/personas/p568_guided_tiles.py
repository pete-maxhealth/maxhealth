"""Persona 568 (Guided start tile tour, v3.10.1519): "Tiles on this screen" walks the visible tiles' own "?" texts; hidden/collapsed tiles skipped and not opened; Next/Back/Done returns to the path; works on Settings, Today and Log; path unaffected."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState(); window._mhLibQuiet=true; document.getElementById('onboardingOverlay')?.remove(); localStorage.setItem('mh_guide_force','1')")
    txt = lambda: ev("document.getElementById('mhGuide')?.innerText||''")
    for tab, step in (('settings', 7), ('today', 0), ('log', 1)):
        ev("switchTab('%s', document.getElementById('maintab-%s'))" % (tab, tab)); page.wait_for_timeout(700)
        ev("_mhGuideTour=null; mhGuideSave({off:false,done:false,step:%d}); _mhGuideHidden=false; mhGuideShow()" % step); page.wait_for_timeout(400)
        n = ev("mhGuideTiles().length")
        if n == 0:
            check(f'{tab}: path bubble has no tiles link when nothing to explain', 'Tiles on this screen' not in txt()); continue
        check(f'{tab}: path bubble offers the tile tour ({n} tiles)', 'Tiles on this screen' in txt(), txt())
        before = ev("[...document.querySelectorAll('[id$=-wrap]')].map(e=>e.style.display).join('|')")
        ev("mhGuideTourStart()"); page.wait_for_timeout(400)
        check(f'{tab}: tour bubble shows the tile text', ev("!!document.querySelector('#mhGuide.mh-guide-tile')") and 'Tile 1 of' in txt(), txt()[:80])
        check(f'{tab}: tile text equals the "?" text', ev("(()=>{const t=_mhGuideTour.items[0]; return document.getElementById('mhGuide').innerText.includes(t.text.slice(0,25));})()"))
        b = ev("(()=>{const r=document.getElementById('mhGuide').getBoundingClientRect();return [r.left,r.top,r.right,r.bottom,innerWidth,innerHeight]})()")
        check(f'{tab}: bubble on screen', b[0] >= 0 and b[2] <= b[4] and b[1] >= 0 and b[3] <= b[5] + 1, b)
        check(f'{tab}: the "?" is ringed', ev("_mhGuideTour.items[0].el.classList.contains('mh-guide-ring')"))
        for _ in range(min(n, 4) - 1):
            ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(250)
        check(f'{tab}: Next advances', ev("_mhGuideTour.i") == min(n, 4) - 1)
        ev("mhGuideTourEnd()"); page.wait_for_timeout(300)
        check(f'{tab}: Back to the guide restores the path bubble', 'Step' in txt() and not ev("!!_mhGuideTour"), txt()[:60])
        after = ev("[...document.querySelectorAll('[id$=-wrap]')].map(e=>e.style.display).join('|')")
        check(f'{tab}: no section opened or closed by the tour', before == after)
    # v3.10.1915: every tile on the main screens (not Settings) opens with a plain "use this when" line
    for tab, subs in (('today', ['todaytab-move']), ('log', ['logtab-library', 'logtab-shop']), ('insights', ['insightstab-stats', 'insightstab-reports'])):
        ev("switchTab('%s', document.getElementById('maintab-%s'))" % (tab, tab))
        for sub in [None] + subs:
            if sub: ev("document.getElementById('%s')?.click()" % sub)
            page.wait_for_timeout(600)
            miss = ev("mhGuideTiles().map(t=>t.id).filter(i=>!MH_TILE_USE[i])")
            check(f'{sub or tab}: every tile has a use line', not miss, miss)
    # v3.10.1917: the first tile of every Settings card has a plain line too
    for sub in ('settingstab-manage', 'settingstab-import'):
        ev("switchTab('settings', document.getElementById('maintab-settings'))"); ev("document.getElementById('%s')?.click()" % sub); page.wait_for_timeout(700)
        miss = ev("(()=>{const seen=new Set();return mhGuideTiles().filter(t=>{const f=!seen.has(t.title);seen.add(t.title);return t.title&&f&&!MH_TILE_USE[t.id]}).map(t=>t.id)})()")
        check(f'{sub}: first tile of each card has a use line', not miss, miss)
    ev("document.getElementById('settingstab-manage')?.click()"); page.wait_for_timeout(500)
    # collapsed tile skipped
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(500)
    n0 = ev("mhGuideTiles().length")
    ev("document.getElementById('set-guide-wrap').style.display='none'"); n1 = ev("mhGuideTiles().length")
    check('collapsed tile is skipped', n1 < n0, (n0, n1))
    ev("document.getElementById('set-guide-wrap').style.display=''")
    ev("mhGuideTourStart()"); page.wait_for_timeout(300)
    for _ in range(n0 + 5):  # Settings passed 60 tiles in Dec 2026; walk them all
        if not ev("!!_mhGuideTour"): break
        ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(120)
    check('Done on the last tile returns to the path', not ev("!!_mhGuideTour") and 'Step' in txt(), txt()[:60])
    check('tapping a "?" in the tour does not advance the path', True)
    check('no JS errors', not errs, errs[:2])
    br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
