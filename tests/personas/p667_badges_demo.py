"""Persona 667 (v3.10.1671): in a demo persona the Badges card shows working from the sample history (on, earned levels, no pop-up), and hiding it in the demo sticks."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(4000); ev("document.getElementById('onboardingOverlay')?.remove()")
    vis = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e && e.offsetParent!==null})()" % i)
    shown = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e && getComputedStyle(e).display!=='none'})()" % i)
    ev("switchTabById('today')"); page.wait_for_timeout(800)
    if not vis('dashSection-badges'): f.add('BUG', '1: the Badges card shows in a demo persona')
    t = ev("document.getElementById('badgesRows').innerText")
    # v3.10.1914: the demo's sample estimated day (12 back) never counts toward streaks, so the logging streak is 12 and the 14 day badge is 2 away.
    if '📝 7' not in t or '12 now' not in t or '2 to go for the 14 day badge' not in t: f.add('BUG', f'2: sample badges earned from the demo history ({t[:140]!r})')
    if shown('mhBadgeOverlay'): f.add('BUG', '3: no pop-up on opening a demo')
    ev("toggleDashboardSectionHidden('badges')"); page.wait_for_timeout(300)
    if vis('dashSection-badges'): f.add('BUG', '4: hiding the card in a demo sticks')
    ev("toggleDashboardSectionHidden('badges')"); page.wait_for_timeout(300)
    if not vis('dashSection-badges'): f.add('BUG', '5: showing it again works')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
