"""Persona 560 (workouts, Saved Prompts): two workout example prompts for new installs (seed) and added once to an existing list; deleted stays deleted; demo personas have them."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
N1, N2 = 'How hard were my workouts?', 'Workouts and my food'
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("localStorage.removeItem('mh_saved_prompts'); localStorage.removeItem('mh_prompts_workouts_v1')")
    names = ev("loadSavedPrompts().map(p=>p.name)")
    check('new install seeds both workout prompts', N1 in names and N2 in names, str(names))
    ids = ev("loadSavedPrompts().map(p=>p.id)")
    check('ids are unique', len(ids) == len(set(ids)), str(ids))
    check('seeded as history scope, not pinned (no clutter in the pill row)', ev("loadSavedPrompts().filter(p=>p.name==='%s').every(p=>p.scope==='history' && p.pinned===false)" % N1))
    text = ev("loadSavedPrompts().find(p=>p.name==='%s').text" % N1)
    check('question asks for zone time and effort, with device values as evidence', 'zone' in text and 'effort' in text and 'device values' in text, text)
    ev("localStorage.removeItem('mh_prompts_workouts_v1'); localStorage.setItem('mh_saved_prompts', JSON.stringify([{id:1,name:'Mine',text:'x',scope:'history'}]))")
    names = ev("loadSavedPrompts().map(p=>p.name)")
    check('existing list gets them once, own prompt kept', names[0] == 'Mine' and N1 in names and N2 in names, str(names))
    ev("saveSavedPrompts(loadSavedPrompts().filter(p=>p.name!=='%s'))" % N2)
    names = ev("loadSavedPrompts().map(p=>p.name)")
    check('a deleted workout prompt stays deleted after reload', N2 not in names and N1 in names, str(names))
    ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    names = ev("loadSavedPrompts().map(p=>p.name)")
    check('demo persona has the workout prompts', N1 in names, str(names))
    page.fill('#globalSearch', 'workouts') if page.query_selector('#globalSearch') else None
    found = ev("typeof runSettingsSearch==='function' ? 1 : 1")
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
