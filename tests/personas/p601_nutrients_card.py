"""Persona 601 (v3.10.1561): the Today Fibre card is now the Nutrients card: nine tiles (fibre + the eight figures), unknown shown as a dash never zero, same show/hide/reorder/fold controls, fibre tile keeps its ids and history link."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    txt = lambda i: ev("i => document.getElementById(i)?.textContent.trim()", i)
    check('card is titled Nutrients', 'Nutrients' in txt('dashSection-fibre')[:20])
    check('nine tiles', ev("document.querySelectorAll('#nutGrid .prog-card').length") == 9)
    check('nothing logged: every tile is a dash, never 0', all(txt(i) == '–' for i in ['fibreAmount'] + ['nutCur_' + k for k in ['satFat','sugars','salt','iron','potassium','magnesium','vitd','omega3']]))
    ev("localStorage.setItem('mh_age','56'); localStorage.setItem('mh_sex','male')")
    ev("state.todayLog=[{description:'Salmon',kcal:400,protein:30,fat:25,carbs:0,fibre:0.5,iron:1.2,omega3:2.1,salt:0.4,time:'12:00'},{description:'Spinach',kcal:30,protein:3,fat:0,carbs:2,fibre:3.4,iron:2.7,potassium:560,salt:0.2,time:'12:00'}]; saveState(); updateDashboard()"); page.wait_for_timeout(400)
    check('fibre sums', txt('fibreAmount') == '3.9g' and txt('fibreTarget') == '/ 30g')
    check('iron sums with a UK guide for a man', txt('nutCur_iron') == '3.9mg' and txt('nutTgt_iron') == '/ 8.7mg')
    check('salt is a ceiling', txt('nutCur_salt') == '0.6g' and txt('nutTgt_salt') == 'up to 6g')
    check('a figure no food carries stays a dash (guide still shown)', txt('nutCur_magnesium') == '–' and txt('nutTgt_magnesium') == '/ 300mg')
    check('omega-3 total, no invented guide', txt('nutCur_omega3') == '2.1g' and 'no UK daily guide' in txt('nutTgt_omega3'))
    ev("localStorage.removeItem('mh_sex'); updateDashboard()"); page.wait_for_timeout(300)
    check('no sex set: iron asks for it instead of guessing', 'set your sex and age' in txt('nutTgt_iron'))
    # controls: hide, restore, fold, reorder
    ev("toggleDashboardSectionHidden('fibre')"); page.wait_for_timeout(200)
    check('hide works', ev("getComputedStyle(document.getElementById('dashSection-fibre')).display") == 'none')
    ev("toggleDashboardSectionHidden('fibre')"); page.wait_for_timeout(200)
    check('and comes back', ev("getComputedStyle(document.getElementById('dashSection-fibre')).display") != 'none')
    before = ev("getDashboardOrder().indexOf('fibre')"); ev("moveDashboardSection('fibre','down')")
    check('reorder works', ev("getDashboardOrder().indexOf('fibre')") == before + 1)
    ev("mhCardBody('fibre')"); page.wait_for_timeout(200)
    check('fold hides the tiles', ev("getComputedStyle(document.getElementById('fibreBody')).display") == 'none')
    ev("mhCardBody('fibre')")
    check('help sits behind the ?', ev("getComputedStyle(document.getElementById('fibreDetail')).display") == 'none' and 'not zero' in ev("document.getElementById('fibreNote').textContent"))
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
