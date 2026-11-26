"""Persona 571 (v3.10.1525): the Weekly workouts Trends card.
Hidden with no workouts; with typed sessions shows sessions-a-week, average minutes, best week and a chart; a hidden session is left out; hide/show, reorder, Filter pill (Heart & sleep),
"?" opens and survives re-render; older saved card order gets it after Distance; not shown in the Today view; light/dark screenshots."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta, datetime
from playwright.sync_api import sync_playwright
f = Findings()
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n): return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'log': [], 'totals': {'kcal': 1600, 'protein': 100, 'carbs': 11, 'fat': 60}, 'steps': 5000}
def sess(n, mins, i):
    s = datetime.combine(date.today() - timedelta(days=n), datetime.min.time()).replace(hour=9); e = s + timedelta(minutes=mins)
    return {'id': 'w%d' % i, 'type': 'running', 'start': s.isoformat(), 'end': e.isoformat()}
S = [sess(2, 30, 1), sess(3, 45, 2), sess(9, 60, 3), sess(10, 20, 4), sess(16, 40, 5)]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    disp = lambda: ev("getComputedStyle(document.getElementById('mcWorkouts')).display")
    t = lambda i: ev(f"document.getElementById('{i}').textContent")
    show = lambda: (ev("switchTab('insights'); switchSubTab('insights','trends'); trendsWindow = 30; renderTrends()"), page.wait_for_timeout(900))
    ev("state.history = " + json.dumps([day(i) for i in range(1, 25)]) + "; state.workoutSessions = []; saveState()"); show()
    if disp() != 'none': f.add('BUG', '1: hidden with no workouts')
    ev("state.workoutSessions = " + json.dumps(S) + "; saveState()"); ev("mhWoLoad()"); page.wait_for_timeout(600); show()
    if disp() == 'none': f.add('BUG', '2: shown with 5 sessions')
    if not ev("!!chartInstances['chartWorkouts']"): f.add('BUG', '3: chart drawn')
    n = ev("chartInstances['chartWorkouts'].data.datasets[0].data.reduce((a,b)=>a+b,0)")
    if n != 195: f.add('BUG', f'4: total minutes {n} (want 195)')
    if not t('statWorkoutsMax').startswith(str(max(ev("chartInstances['chartWorkouts'].data.datasets[0].data")))): f.add('BUG', '5: best week ' + t('statWorkoutsMax'))
    if not t('mcWorkoutsVal') or t('mcWorkoutsVal') == '—': f.add('BUG', '6: sessions a week empty')
    key = ev("mhWoOverlay(_woAll).find(r=>r.id==='w3').key")
    ev("state.workoutHidden=[%s]; saveState()" % json.dumps(key)); show()
    if ev("chartInstances['chartWorkouts'].data.datasets[0].data.reduce((a,b)=>a+b,0)") != 135: f.add('BUG', '7: a hidden session is left out')
    ev("state.workoutHidden=[]; saveState()"); show()
    ev("toggleTrendCardHidden('mcWorkouts')")
    if disp() != 'none': f.add('BUG', '8: can be hidden')
    ev("toggleTrendCardHidden('mcWorkouts')")
    if disp() == 'none': f.add('BUG', '8b: can be shown again')
    o0 = ev("getTrendCardsOrder()"); ev("moveTrendCard('mcWorkouts','up')"); o1 = ev("getTrendCardsOrder()")
    if o1.index('mcWorkouts') != o0.index('mcWorkouts') - 1: f.add('BUG', '9: moves up')
    ev("mhTrendsGroupSet('heart')"); page.wait_for_timeout(300)
    if disp() == 'none': f.add('BUG', '10: in the Heart & sleep filter')
    ev("mhTrendsGroupSet('food')"); page.wait_for_timeout(300)
    if disp() != 'none': f.add('BUG', '10b: not in the Food filter')
    ev("mhTrendsGroupSet('all')"); page.wait_for_timeout(300)
    vis = lambda: ev("getComputedStyle(document.getElementById('trendWorkoutsDetail')).display !== 'none'")
    if vis(): f.add('BUG', '11: ? text hidden at first')
    ev("document.querySelector('#mcWorkouts .mh-q').click()"); page.wait_for_timeout(250)
    if not vis(): f.add('BUG', '12: ? opens')
    ev("renderTrends()"); page.wait_for_timeout(500)
    if not vis(): f.add('BUG', '13: ? stays open after re-render')
    old = "['mcWeight','mcHR','mcSpO2','mcHRV','mcSteps','mcSleep','mcCal','mcProt','mcCarb','mcWater','mcFast','mcMealTime','mcGKI','mcFatPct','mcMusclePct','mcBoneMass','mcHydration','mcDistance']"
    ev(f"localStorage.setItem(TREND_CARDS_ORDER_KEY, JSON.stringify({old}))"); o = ev("getTrendCardsOrder()")
    if o.index('mcWorkouts') != o.index('mcDistance') + 1: f.add('BUG', f'14: older saved order gets it after Distance: {o}')
    ev("localStorage.removeItem(TREND_CARDS_ORDER_KEY)")
    show(); ev("document.getElementById('mcWorkouts').scrollIntoView({block:'center'})"); page.wait_for_timeout(400); page.screenshot(path='/tmp/p571_light.png')
    ev("document.documentElement.setAttribute('data-theme','dark')"); page.wait_for_timeout(300); page.screenshot(path='/tmp/p571_dark.png')
    ev("document.documentElement.removeAttribute('data-theme')")
    ev("trendsWindow = 'today'; renderTrends()"); page.wait_for_timeout(500)
    if disp() != 'none': f.add('BUG', '15: not in the Today view')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
