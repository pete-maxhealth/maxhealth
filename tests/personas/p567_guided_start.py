"""Persona 567 (Guided start, v3.10.1518): fixed 9-step hint path with an arrow at the real tab; Next/Back/tap-the-tab; hide (back next open); turn off + Undo; Settings switch, replay, search entry; never in demo or under automation unless forced; light and dark theme; reload resumes."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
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
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    # automation: not shown unless forced
    ev("mhGuideStart(0)"); page.wait_for_timeout(400)
    check('not shown under automation by default', not ev("!!document.getElementById('mhGuide')"))
    ev("localStorage.setItem('mh_guide_force','1')")
    ev("mhGuideStart(0)"); page.wait_for_timeout(500)
    check('shown when forced', ev("!!document.getElementById('mhGuide')"))
    txt = lambda: ev("document.getElementById('mhGuide')?.innerText||''")
    check('step 1 is Today, 1 of 9', 'Today' in txt() and 'Step 1 of 9' in txt(), txt())
    check('ring on the Today tab', ev("document.getElementById('maintab-today').classList.contains('mh-guide-ring')"))
    def box(): return ev("(()=>{const b=document.getElementById('mhGuide').getBoundingClientRect();return [b.left,b.top,b.right,b.bottom,innerWidth,innerHeight]})()")
    b = box(); check('bubble fully on screen', b[0] >= 0 and b[2] <= b[4] and b[1] >= 0 and b[3] <= b[5], b)
    check('arrow points up (target in top half)', ev("document.getElementById('mhGuide').classList.contains('below')"))
    ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(300)
    check('Next goes to Log', 'Step 2 of 9' in txt() and ev("document.getElementById('maintab-log').classList.contains('mh-guide-ring')") and not ev("document.getElementById('maintab-today').classList.contains('mh-guide-ring')"), txt())
    ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(500)
    check('third step is Log or Ask Max', 'Step 3 of 9' in txt() and 'Log or Ask Max' in txt() and ev("document.getElementById('mhMaxFab').classList.contains('mh-guide-ring')"), txt())
    ev("document.querySelector('#mhGuide .copy-btn').click()"); page.wait_for_timeout(300)
    check('Back returns to Log', 'Step 2 of 9' in txt(), txt())
    # Max button off: the Max step is skipped going forward and going back
    ev("localStorage.setItem('mh_max_fab','0'); mhMaxFabApply()")
    ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(600)
    check('Max button off: Max step skipped', 'Step 4 of 9' in txt(), txt())
    ev("mhGuideStep(-1)"); page.wait_for_timeout(500)
    check('Max button off: Back goes to Log, not stuck', 'Step 2 of 9' in txt(), txt())
    ev("localStorage.removeItem('mh_max_fab'); mhMaxFabApply()")
    # tapping the highlighted tab counts
    page.click('#maintab-log'); page.wait_for_timeout(800)
    check('tapping the highlighted tab advances', 'Step 3 of 9' in txt(), txt())
    # reload resumes
    page.reload(); page.wait_for_timeout(3500)
    check('reload resumes at step 3', ev("!!document.getElementById('mhGuide')") and 'Step 3 of 9' in txt(), txt())
    # hide for now: back next open, same step
    ev("document.querySelector('#mhGuide .mh-guide-x').click()"); page.wait_for_timeout(300)
    check('hide removes the hint and ring', not ev("!!document.getElementById('mhGuide')") and not ev("!!document.querySelector('.mh-guide-ring')"))
    check('hide keeps the guide on (step 3)', ev("JSON.parse(localStorage.getItem('mh_guide')).step")==2 and not ev("JSON.parse(localStorage.getItem('mh_guide')).off"))
    page.reload(); page.wait_for_timeout(3500)
    check('hint is back on next open', ev("!!document.getElementById('mhGuide')"))
    # tile tour: each tile opens with its plain "use this when" line, and titles carry no stray "?"
    ev("mhGuideTourStart()"); page.wait_for_timeout(400)
    check('tile tour shows a plain use line', ev("!!document.querySelector('#mhGuide .mh-guide-use')"))
    check('every Today tile has a use line', ev("_mhGuideTour.items.every(x=>MH_TILE_USE[x.id])"), ev("_mhGuideTour.items.map(x=>x.id)"))
    check('no tile title ends in "?"', ev("_mhGuideTour.items.every(x=>!/\\?$/.test(x.title))"))
    ev("mhGuideTourEnd()"); page.wait_for_timeout(300)
    # theme: bubble readable in light and dark
    for th in ('light', 'dark'):
        ev("document.documentElement.setAttribute('data-theme','%s')" % th); page.wait_for_timeout(200)
        c = ev("(()=>{const s=getComputedStyle(document.getElementById('mhGuide'));return [s.backgroundColor,s.color]})()")
        check(f'{th}: bubble background and text differ', c[0] != c[1], c)
    ev("document.documentElement.removeAttribute('data-theme')")
    # Settings tile
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(600)
    check('Settings has Guided start tile + switch (on)', ev("!!document.getElementById('settingGuideOn') && document.getElementById('settingGuideOn').checked && !!document.getElementById('title-set-guide')"))
    check('Settings tile has a "?"', ev("!!document.querySelector('#set-guide-wrap .help-slot, #set-guide-wrap [id^=help-]')"))
    check('findable in settings search list', ev("SITE_SEARCH_SETTINGS.some(x=>x.key==='set-guide')"))
    check('in show/hide + reorder lists', 'set-guide' in ev("JSON.stringify(getGenericOrder('manage'))") and 'set-guide' in ev("JSON.stringify(Object.values(MH_TOPIC_SCOPES.manage.groups).flat())"))
    # turn off from the pop-up, Undo
    ev("mhGuideShow()"); page.wait_for_timeout(300)
    ev("document.querySelector('#mhGuide .mh-guide-off').click()"); page.wait_for_timeout(300)
    check('Turn guide off removes it and stores off', not ev("!!document.getElementById('mhGuide')") and ev("JSON.parse(localStorage.getItem('mh_guide')).off"))
    check('switch in Settings now off', not ev("document.getElementById('settingGuideOn').checked"))
    page.reload(); page.wait_for_timeout(3500)
    check('stays off after reload', not ev("!!document.getElementById('mhGuide')"))
    # switch on from Settings
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(400)
    ev("document.getElementById('settingGuideOn').click()"); page.wait_for_timeout(500)
    check('switching on in Settings shows the guide', ev("!!document.getElementById('mhGuide')"))
    # run to the end
    for _ in range(10):
        if not ev("!!document.getElementById('mhGuide')"): break
        ev("document.getElementById('mhGuideNext').click()"); page.wait_for_timeout(350)
    check('finishing marks done and removes hint', ev("JSON.parse(localStorage.getItem('mh_guide')).done") and not ev("!!document.getElementById('mhGuide')"))
    ev("switchTab('settings', document.getElementById('maintab-settings'))"); page.wait_for_timeout(300)
    ev("mhGuideReplay()"); page.wait_for_timeout(500)
    check('Replay restarts at step 1', 'Step 1 of 9' in txt(), txt())
    # every step's target exists (some need a tab switch first)
    ok = ev("MH_GUIDE_STEPS.every(s=>{ if(s.go) s.go(); return !!document.querySelector(s.sel); })")
    check('every step has a real target', ok)
    # language: Spanish text on the hint
    ev("mhGuideClear(); mhGuideSave({off:false,done:false,step:0}); _mhGuideHidden=false; localStorage.setItem('mh_lang','es')"); page.reload(); page.wait_for_timeout(4500)
    check('hint is translated (Spanish)', 'Paso 1 de 9' in txt() and 'Siguiente' in txt(), txt())
    ev("localStorage.removeItem('mh_lang')"); page.reload(); page.wait_for_timeout(2500)
    # demo: never
    ev("mhGuideClear(); _demoMode=true; mhGuideSave({off:false,done:false,step:0}); _mhGuideHidden=false"); ev("mhGuideStart(0)"); page.wait_for_timeout(400)
    check('never in demo mode', not ev("!!document.getElementById('mhGuide')"))
    check('no JS errors', not errs, errs[:2])
    br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
