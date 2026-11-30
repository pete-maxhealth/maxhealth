"""Persona 605 (v3.10.1565): a danger confirm names its action (Remove / Clear / Reset...) instead of always saying Delete, explicit labels still win; and an opened "?" text inside a Settings row wraps instead of widening the page (About > Keep it running)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch()
    page = br.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    def label(msg, labels='null', danger='true'):
        ev(f"document.querySelectorAll('.app-modal-overlay').forEach(e=>e.remove()); appConfirm({msg!r}, ()=>{{}}, null, {danger}, {labels})")
        return ev("document.getElementById('appModalConfirm').textContent")
    check('Remove this activity? says Remove', label('Remove this activity?') == 'Remove')
    check("Clear today's food log? says Clear", label("Clear today's food log? This cannot be undone.") == 'Clear')
    check('Delete this entry? says Delete', label('Delete this entry?') == 'Delete')
    check('a message with no verb keeps Delete', label('This cannot be undone. Go on?') == 'Delete')
    check('explicit labels win', label('Remove this?', "{confirm:'Save anyway'}") == 'Save anyway')
    check('a plain (non-danger) confirm still says OK', label('Remove this?', 'null', 'false') == 'OK')
    for w in (360, 320):
        page.set_viewport_size({'width': w, 'height': 700}); ev("switchTabById('manage')"); page.wait_for_timeout(400)
        ev("[...document.querySelectorAll('.settings-label')].filter(l=>l.querySelector('[id^=help-]')).forEach(l=>{const q=l.querySelector('[onclick]');q&&q.click()})"); page.wait_for_timeout(300)
        check(f'{w}px: every opened help in Settings fits the screen', ev("document.documentElement.scrollWidth") <= w, ev("document.documentElement.scrollWidth"))
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
