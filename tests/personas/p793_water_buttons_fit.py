"""Persona 793 (v3.10.1916): every water size button shows its whole label at 360 and 390px, English and German, light and dark."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch()
    for w in (360, 390):
        for lang in ('en', 'de'):
            pg = br.new_context(viewport={'width': w, 'height': 800}, service_workers='block').new_page()
            pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
            pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev = pg.evaluate
            ev("localStorage.setItem('mh_lang','%s'); state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()" % lang)
            pg.reload(); pg.wait_for_timeout(2000); ev("document.getElementById('onboardingOverlay')?.remove()")
            r = ev("[...document.querySelectorAll('.water-btn')].map(b=>[b.innerText.replace(/\\n/g,' '), b.offsetParent!==null && b.scrollWidth<=b.clientWidth+1 && b.getBoundingClientRect().right<=innerWidth])")
            ok = len(r) == 7 and all(x[1] for x in r)
            print(('PASS ' if ok else 'FAIL ') + f'{w}px {lang}', '' if ok else r)
            if not ok: bad.append((w, lang))
            if w == 360:
                for theme in ('dark', 'light'):
                    ev("document.documentElement.setAttribute('data-theme','%s')" % theme); pg.wait_for_timeout(200)
                    pg.locator('#dashSection-water').screenshot(path=f'/tmp/cs/w_{lang}_{theme}.png')
    br.close()
print('\nALL PASS' if not bad else '\nFAILED'); sys.exit(1 if bad else 0)
