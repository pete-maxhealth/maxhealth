"""Persona 556 (workouts step 6, part): History days show that day's workouts (device + typed), hidden ones stay out, empty days show nothing."""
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
    ev = page.evaluate; ev("startDemoMode('alex')"); page.wait_for_timeout(3500)
    day = ev("(()=>{const w=mhWoOverlay(_woAll)[0]; return w? w.date : null})()")
    check('demo workouts are loaded without opening Move', bool(day), str(day))
    n = ev("state.history.filter(d=>mhWoDayLine(d)!=='').length")
    check('some History days show a workouts line', n > 0, str(n))
    ev("document.getElementById('maintab-log')?.click()"); page.wait_for_timeout(300); ev("renderHistory()"); page.wait_for_timeout(400)
    html = ev("document.getElementById('histEntries').innerHTML")
    check('line is in the History DOM with minutes', 'mh-wo-day' in html and 'min' in html)
    d0 = ev("state.history.find(d=>mhWoDayLine(d)!=='')"); k = ev("(()=>{const d=state.history.find(d=>mhWoDayLine(d)!==''); return mhWoDayLine(d)})()")
    ev("mhMoveSetRange('exercise',90); renderExerciseReport()"); page.wait_for_timeout(300)
    t = ev("document.getElementById('exercise-report-content').innerText")
    check('Exercise over time lists workouts separately', 'WORKOUTS' in t and 'session' in t and 'counted separately' in t, t[-300:])
    ev("state.workoutHidden = _woAll.map(r=>r.key)")
    check('hiding every session removes the line', ev("state.history.filter(d=>mhWoDayLine(d)!=='').length") == 0)
    ev("renderExerciseReport()"); check('hidden sessions leave the report block', 'WORKOUTS' not in ev("document.getElementById('exercise-report-content').innerText"))
    check('a day with no sessions shows nothing', ev("mhWoDayLine({date:'01/01/20'})") == '')
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
