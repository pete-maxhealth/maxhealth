"""Persona 610 (v3.10.1574): Exercise Today "Use the watch figures". A watch/file session of the same kind today lets the matching row take the watch's minutes and
distance with one tap; one source per row (calories follow that one row, nothing double counted); "Use mine again" restores; a different kind, a typed (manual) session or
another day never prompts; a second session changes the offer and sums; it clears with the day. NOT covered: the phone, a real FIT import."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("startDemoMode('alex')"); page.wait_for_timeout(3800)   # past the 2.5 s workouts load, so nothing overwrites what the test sets
    ev("document.getElementById('maintab-today').click()"); page.wait_for_timeout(400); ev("switchSubTab('today','move')"); page.wait_for_timeout(600)
    # the app's own workout loads (startup timer, demo start, Move tab) finish at slightly different times and each one resets the session list to the stored rows;
    # let the ones already started land, then stop new ones, so only the rows this test sets are ever in the list
    page.wait_for_timeout(3000); ev("window.mhWoLoad = async () => _woAll")
    ev("""(() => { const a = getActivities(); a.forEach(x => { if (x.type === 'walking') { x.enabled = true; x.duration = '60'; x.distance = '5'; x.distanceUnit = 'miles'; } else if (x.type !== 'resistance') { x.enabled = false; x.duration = ''; } }); saveActivities(a); })()""")
    sess = lambda key, hh, mm, mins, m, typ='Walking', origin='file', src='Zepp': {'key': key, 'start': f"{{D}}T{hh}:{mm}:00", 'end': f"{{D}}T{hh}:{mm}:00", 'type': typ, 'duration_min': mins, 'distance_m': m, 'origin': origin, 'source': src}
    def setrows(rows):
        js = json.dumps(rows)
        ev("(() => { const D = localISODate(new Date()); _woAll = JSON.parse(%s.replace(/\\{D\\}/g, D)); renderActivityCard(); })()" % json.dumps(js))
    note = lambda: ev("document.getElementById('activityRows').innerText")
    kcal = lambda: ev("getActivities().reduce((s, a) => s + calcActivityKcal(a), 0)")
    wi = ev("getActivities().findIndex(a => a.type === 'walking')")
    # 1. no session: no offer
    setrows([]); check('no session, no offer', '⌚' not in note(), note()[:200])
    # 2. a typed (manual) session never prompts; neither does a different kind or another day
    setrows([sess('m1', '07', '40', 99, 9300, origin='manual', src='Manual')]); check('manual session does not prompt', '⌚' not in note())
    setrows([sess('r1', '07', '40', 40, 6000, typ='Running')]); check('running session leaves the walking row alone', 'Using the watch' not in note() and 'Use the watch figures' not in note() and ev(f"getActivities()[{wi}].duration") == '60', note()[-200:])
    ev("(() => { const y = new Date(); y.setDate(y.getDate() - 1); const D = localISODate(y); _woAll = [{key:'old', start: D + 'T07:40:00', end: D + 'T09:19:00', type:'Walking', duration_min: 99, distance_m: 9300, origin:'file', source:'Zepp'}]; renderActivityCard(); })()")
    check("yesterday's session does not prompt", '⌚' not in note())
    # v3.10.1962: the watch figures are joined by themselves; typed ones come back with "Use mine again"
    walkrow = lambda: ev(f"getActivities()[{wi}]")
    walkk = lambda: ev(f"calcActivityKcal(getActivities()[{wi}])")
    ev("_woAll = []; renderActivityCard()"); check('starts untouched', '⌚' not in note() and walkrow()['duration'] == '60')
    others_before = kcal() - walkk()
    ev("(() => { const D = localISODate(new Date()); _woAll = [{key:'w1', start: D+'T07:40:00', end: D+'T09:19:00', type:'Walking', duration_min: 99, distance_m: 9300, origin:'file', source:'Zepp'}]; mhActDeviceRefresh(); })()"); page.wait_for_timeout(300)
    a = walkrow(); t = note()
    check('a recorded walk fills the walking row by itself', a['duration'] == '99' and abs(float(a['distance']) - 5.78) < 0.01, str(a))
    check('note says it is using the watch, with Use mine again', 'Using the watch figures' in t and 'Use mine again' in t, t[:260])
    check('one source: only the walking row changed', kcal() - walkk() == others_before and walkk() > 0)
    check('saved with the row', ev("JSON.parse(localStorage.getItem('mh_activities')).find(a => a.type === 'walking')._deviceKeys") == ['w1'])
    ev("(() => { const D = localISODate(new Date()); _woAll.push({key:'w2', start: D+'T17:30:00', end: D+'T17:50:00', type:'Walking', duration_min: 20, distance_m: 1800, origin:'file', source:'Zepp'}); mhActDeviceRefresh(); })()"); page.wait_for_timeout(300)
    check('a second walk is added into the same row (99 + 20)', walkrow()['duration'] == '119', str(walkrow()))
    ev(f"mhActUseMine({wi})"); a = walkrow()
    check('Use mine again restores the typed 60 min / 5', a['duration'] == '60' and a['distance'] == '5', str(a))
    ev("mhActDeviceRefresh()"); page.wait_for_timeout(300)
    check('and it stays mine for the rest of the day', walkrow()['duration'] == '60' and 'Use the watch figures' in note())
    ev(f"mhActUseDevice({wi})"); check('the watch figures can be taken again', walkrow()['duration'] == '119')
    ev(f"updateActivity({wi}, 'duration', '45')"); ev("mhActDeviceRefresh()"); page.wait_for_timeout(300)
    check('editing the minutes afterwards keeps your figure', walkrow()['duration'] == '45', str(walkrow()))
    ev("(() => { const D = localISODate(new Date()); _woAll.push({key:'s1', start: D+'T12:00:00', end: D+'T12:30:00', type:'Strength_training', duration_min: 30, origin:'file', source:'Zepp'}); mhActDeviceRefresh(); renderActivityCard(); })()")
    check('a kind with no row is listed, not counted', 'not counted in your calories' in note() and 'Strength training 30 min' in note(), note()[-300:])
    ev(f"mhActUseDevice({wi})")
    # 6. it clears with the day
    ev(f"mhActUseDevice({wi})")
    ev("state.lastDate = '01/01/20'; updateDashboard()"); page.wait_for_timeout(800)
    a = ev(f"getActivities()[{wi}]")
    check('next day: the applied state is cleared', not a.get('_deviceKeys') and not a.get('_beforeDevice') and not a.get('_deviceDay'), str({k: v for k, v in a.items() if k.startswith('_')}))
    ev(f"(() => {{ const A = getActivities(); A[{wi}].enabled = true; A[{wi}].duration = '99'; A[{wi}].distance = '5.78'; A[{wi}].distanceUnit = 'miles'; A[{wi}]._manualEffort = false; saveActivities(A); renderActivityCard(); }})()")
    txt = ev("document.querySelector('#activityRows .activity-row').innerText")
    check('long walk: effort line explains the distance bump', 'a long distance counts as harder' in txt, txt[-200:])
    ev("localStorage.setItem('mh_lang','es')"); page.reload(); page.wait_for_timeout(2500)
    ev("(() => { const D = localISODate(new Date()); _woAll = [{key:'es1', start: D+'T07:00:00', end: D+'T08:00:00', type:'Walking', duration_min: 60, distance_m: 5000, origin:'file', source:'Zepp'}]; })()"); ev("mhActDeviceRefresh()"); page.wait_for_timeout(300)
    check('Spanish: the watch note is translated', 'Usando las cifras del reloj' in note() or 'Tu reloj registró' in note(), note()[:300])
    ev("localStorage.removeItem('mh_lang')")
    check('no page errors', not errs, str(errs[:2]))
print('p610:', 'ALL PASS' if not bad else f'{len(bad)} FAIL: {bad}'); sys.exit(1 if bad else 0)
