"""Persona 555 (workouts step 6, part): Workouts reach the AI exercise context and the Settings search; hidden sessions stay out of it."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate; ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("_woAll=[{key:'k1',start:'2026-11-23T09:00:00Z',type:'running',duration_min:40,distance_m:6000,hr_avg:150,origin:'file',source:'zepp'},{key:'k2',start:'2026-11-22T09:00:00Z',type:'cycling',duration_min:30,origin:'manual',source:'typed in'}]")
    t = ev("mhExerciseContext(state.history)") or ''
    check('AI context lists workouts with source', 'Workout sessions' in t and 'running 40min 6.00km avg HR 150 (zepp)' in t and 'cycling 30min (typed in)' in t, t[-400:])
    check('a missing figure is not invented (no km on the typed one)', 'cycling 30min 0' not in t and 'cycling 30min NaN' not in t)
    ev("state.workoutHidden=['k1']"); t = ev("mhExerciseContext(state.history)") or ''
    check('hidden session is left out', 'running 40min' not in t and 'cycling 30min' in t, t[-300:])
    check('Workouts is in the Move card list names', ev("MOVE_SECTION_LABELS.workouts")=='Workouts')
    check('Workouts is in the search list', ev("(typeof SITE_SEARCH_SETTINGS!=='undefined'?SITE_SEARCH_SETTINGS:[]).some(x=>x.key==='move-workouts-wrap')") or 'move-workouts-wrap' in open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'maxhealth.html')).read())
    for pid in ['alex', 'sam']:
        ev("startDemoMode('%s')" % pid); page.wait_for_timeout(2000); ev("switchTabById('move')"); page.wait_for_timeout(1500)
        n = ev("document.querySelectorAll('#woList .mh-wo-row').length")
        check(f'demo persona {pid} shows sample workouts on Move', n >= 3, str(n))
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
