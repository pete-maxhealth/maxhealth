"""Persona 575 (v3.10.1532): Plan my week never plans a day past about its calorie target (27 Nov: 4146 kcal planned against 3400).
Seeds a few very large meals; every built day stays within 5% of the target, a "nothing fits" slot appears rather than an over-target pick, and Another idea cannot step past the cap."""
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
    meals = [('Breakfast bomb', 1000, 18, 11), ('Big lunch', 1400, 58, 12), ('Big dinner', 1500, 60, 12), ('Keto snackaroons', 1840, 12, 17), ('Steak salad', 520, 46, 12)]
    lib = [{'id': 'm%d' % i, 'name': n, 'kcal': k, 'protein': p, 'carbs': c, 'fat': 20, 'portion': '1 serving', 'isMeal': True} for i, (n, k, p, c) in enumerate(meals)]
    ev("saveLibrary(%s)" % json.dumps(lib)); ev("saveRecipes([])"); page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(400)
    tk = ev("getTargets().standard.kcal")
    ev("window._w=mhWeekBuild(1)")
    days = ev("window._w.days.map(d=>({k:d.picks.filter(p=>!p.none).reduce((s,p)=>s+p.kcal,0), none:d.picks.filter(p=>p.none).length, n:d.picks.length}))")
    check('7 days built', len(days) == 7, len(days))
    check('every day within 5 percent of the calorie target ' + str(tk), all(d['k'] <= tk * 1.05 + 0.5 for d in days), [d['k'] for d in days])
    check('some meals still planned', sum(d['n'] - d['none'] for d in days) >= 7)
    # Another idea cannot push past the cap
    ev("(()=>{const w=window._w; for(let di=0;di<w.days.length;di++){const d=w.days[di]; d.picks.forEach((p,pi)=>{ if(!p.none) for(let k=0;k<4;k++) mhWeekReroll(di,pi); });}})()")
    days2 = ev("window._w.days.map(d=>d.picks.filter(p=>!p.none).reduce((s,p)=>s+p.kcal,0))")
    check('after stepping through Another idea, still within 5 percent', all(k <= tk * 1.05 + 0.5 for k in days2), days2)
    check('no JS errors', not errs, errs[:2])
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
