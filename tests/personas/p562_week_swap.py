"""Persona 562 (Plan my week, v3.10.1511): in the preview, "Another idea" steps a slot through its next best meals and "Day before / Day after" swap a day with its neighbour. Preview only: nothing saved until Add; carb ceiling and no-repeat-in-a-day hold; skipped days have no swap; Add uses the changed meals; scroll kept; German labels; 120% text."""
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
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'m1',name:'Omelette',kcal:350,protein:24,carbs:2,fat:27,portion:'1 serving',isMeal:true},
      {id:'m2',name:'Chicken salad',kcal:480,protein:40,carbs:6,fat:30,portion:'1 serving',isMeal:true},
      {id:'m3',name:'Steak and veg',kcal:620,protein:50,carbs:9,fat:40,portion:'1 serving',isMeal:true},
      {id:'m5',name:'Salmon and greens',kcal:520,protein:42,carbs:5,fat:32,portion:'1 serving',isMeal:true},
      {id:'m6',name:'Cheese board',kcal:450,protein:28,carbs:3,fat:36,portion:'1 serving',isMeal:true},
      {id:'m7',name:'Pork chop',kcal:560,protein:46,carbs:1,fat:38,portion:'1 serving',isMeal:true}
    ])"""); page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(500); ev("mhPlanRender()")
    tomorrow = ev("localISODate(new Date(Date.now()+864e5))")
    ev("mhPlanSave([{id:'mine1',date:'%s',time:'12:00',text:'My own lunch',foods:[{name:'X',kcal:100,protein:1,carbs:1,fat:1}],createdAt:1}])" % tomorrow)
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    check('first day is skipped (has own plan) and has no swap buttons', ev("window._mhWeek.days[0].skipped") and ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekSwapDay(0\"]').length") == 0)
    check('day 2 has no "Day before" (neighbour is skipped) but has "Day after"', ev("document.querySelectorAll('#mhWeekModal [onclick=\"mhWeekSwapDay(1,-1)\"]').length") == 0 and ev("document.querySelectorAll('#mhWeekModal [onclick=\"mhWeekSwapDay(1,1)\"]').length") == 1)
    n_btn = ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekReroll\"]').length")
    check('almost every planned meal has an Another idea button (3 x 6 days; a small library cannot give every slot a spare)', n_btn >= 15, n_btn)
    before = ev("JSON.stringify(window._mhWeek.days[1].picks.map(p=>p.name))"); k0 = ev("window._mhWeek.days[1].picks[0].name"); kcal0 = ev("window._mhWeek.days[1].kcal")
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekReroll(1,0)\"]').click()"); page.wait_for_timeout(200)
    after = ev("JSON.stringify(window._mhWeek.days[1].picks.map(p=>p.name))"); k1 = ev("window._mhWeek.days[1].picks[0].name")
    check('Another idea changes that slot to a different meal', k1 != k0, (k0, k1))
    names = ev("window._mhWeek.days[1].picks.map(p=>p.name)")
    check('no meal twice in a day after changing', len(set(names)) == len(names), names)
    check('day total recalculated from the picks', abs(ev("window._mhWeek.days[1].kcal") - sum(ev("window._mhWeek.days[1].picks.map(p=>p.kcal)"))) < 1e-6)
    check('carb ceiling still respected', ev("window._mhWeek.days[1].carbs") <= ev("window._mhWeek.t.carbs || 1e9"))
    for _ in range(8): ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekReroll(1,0)\"]').click()")
    names = ev("window._mhWeek.days[1].picks.map(p=>p.name)")
    check('stepping many times never repeats a meal within the day', len(set(names)) == len(names), names)
    check('nothing saved yet: the only plan is the user\'s own', ev("mhPlanLoad().length") == 1)
    d1 = ev("JSON.stringify(window._mhWeek.days[1].picks.map(p=>p.name))"); d2 = ev("JSON.stringify(window._mhWeek.days[2].picks.map(p=>p.name))")
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekSwapDay(1,1)\"]').click()"); page.wait_for_timeout(200)
    check('Day after swaps the two days\' meals', ev("JSON.stringify(window._mhWeek.days[1].picks.map(p=>p.name))") == d2 and ev("JSON.stringify(window._mhWeek.days[2].picks.map(p=>p.name))") == d1)
    check('dates stay put, only meals move', ev("window._mhWeek.days[1].date") < ev("window._mhWeek.days[2].date"))
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekSwapDay(2,-1)\"]').click()"); page.wait_for_timeout(200)
    check('Day before swaps back', ev("JSON.stringify(window._mhWeek.days[1].picks.map(p=>p.name))") == d1)
    # scroll kept
    ev("document.getElementById('mhWeekModal').firstElementChild.scrollTop = 200"); sc = ev("document.getElementById('mhWeekModal').firstElementChild.scrollTop")
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekReroll(5,1)\"]').click()"); page.wait_for_timeout(200)
    check('scroll position kept after a change', abs(ev("document.getElementById('mhWeekModal').firstElementChild.scrollTop") - sc) < 3, sc)
    want = ev("JSON.stringify(window._mhWeek.days.filter(d=>!d.skipped).map(d=>d.picks.map(p=>p.name)))")
    ev("mhWeekAdd()"); page.wait_for_timeout(300)
    plan = [p for p in ev("mhPlanLoad()") if p.get('auto') == 'week']
    got = {}
    for p in plan: got.setdefault(p['date'], []).append(p['text'])
    import json; check('Add puts exactly the changed meals into the plan', [got[k] for k in sorted(got)] == json.loads(want), (str(got), want))
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    check('Undo still removes exactly what was added', len(ev("mhPlanLoad()")) == 1)
    # German labels + large text
    ev("localStorage.setItem('mh_lang','de'); localStorage.setItem('mh_text_size','1.2')"); page.reload(); page.wait_for_timeout(2500)
    ev("switchTab('today')"); page.wait_for_timeout(600); ev("mhWeekStart()"); page.wait_for_timeout(500)
    t = ev("document.getElementById('mhWeekModal').innerText")
    check('German labels shown', 'Andere Idee' in t and 'Tag davor' in t or 'Tag danach' in t, t[:300])
    ov = ev("(()=>{const m=document.getElementById('mhWeekModal').firstElementChild;return m.scrollWidth>m.clientWidth+2})()")
    check('no sideways overflow at 120% text in German', not ov)
    page.screenshot(path='/tmp/p562_de_large.png')
    ev("localStorage.setItem('mh_lang','en'); localStorage.setItem('mh_text_size','1')"); page.reload(); page.wait_for_timeout(2000)
    ev("switchTab('today')"); page.wait_for_timeout(500); ev("mhWeekStart()"); page.wait_for_timeout(300); page.screenshot(path='/tmp/p562_en.png')
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
