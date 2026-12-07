"""Persona 653 (v3.10.1647): outdoor swimming (on or in water) gets a cold-water note: a stronger one when the day's low is at or below 0, a milder one when the high is 8 or less, none on a mild day; walking, gym and the pool never get it.
NOT covered: real water temperature (the app has none and does not guess it); the phone."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def mk(hi, lo, feels):
    F = [feels]*24
    hourly = {'time': [f'2026-10-06T{h:02d}:00' for h in range(24)], 'temperature_2m': [x-2 for x in F], 'apparent_temperature': F, 'weather_code': [3]*24,
              'precipitation_probability': [5]*24, 'uv_index': [1]*24, 'wind_speed_10m': [8]*24, 'wind_gusts_10m': [12]*24}
    return {'current': {'temperature_2m': hi-1, 'apparent_temperature': feels, 'weather_code': 3},
            'daily': {'apparent_temperature_max': [feels], 'temperature_2m_max': [hi], 'temperature_2m_min': [lo], 'uv_index_max': [1], 'precipitation_probability_max': [5]}, 'hourly': hourly}
cur = [mk(2, -3, -4)]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    def route(r):
        u = r.request.url
        if u.startswith('http://localhost'): return r.continue_()
        if 'api.open-meteo.com' in u: return r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(cur[0]))
        r.abort()
    ctx.route(re.compile(r'^https?://'), route)
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("onboardNext(2)"); page.fill('#onboardName', 'Ola'); ev("onboardNext(3)"); ev("obSetSex('male')"); page.fill('#onboardAge', '58'); page.fill('#onboardHeight', '176'); page.fill('#onboardWeight', '82'); page.fill('#onboardTarget', '78')
    ev("onboardNext(4)"); ev("obSetActivity('light')"); ev("obSetGoal('lose')"); ev("onboardNext(5)"); ev("obSetCondition('general')"); ev("onboardNext(6)")
    with page.expect_navigation(wait_until='load', timeout=20000): ev("onboardFinish()")
    page.wait_for_timeout(1500)
    ev("window.__mhWxHour = 8; localStorage.setItem('mh_wx_loc', JSON.stringify({lat:51.5,lon:-0.12,name:'London'}))")
    PRE = ev("['Walking','Running','Cycling','Hiking','Golf','Outdoor swimming','Kayaking or paddleboarding','Surfing','Gym','Swimming pool','Yoga or home workout','Classes']")
    def lines():
        ev("localStorage.removeItem('mh_wx_acts')"); ev("mhWxActsOpen()"); page.wait_for_timeout(100)
        for n in ['Walking', 'Outdoor swimming', 'Gym', 'Swimming pool']: ev(f"mhWxActTog({PRE.index(n)})")
        ev("mhWxActsSave()"); page.wait_for_timeout(300)
        return {k: ev(f"[...document.querySelectorAll('#mhWxActs div')].map(e=>e.innerText).find(t=>t.indexOf({json.dumps(k)})>=0)||''") for k in ['Walking', 'Outdoor swimming', 'Gym', 'Swimming pool']}
    def refresh(body):
        cur[0] = body; ev("localStorage.removeItem('mh_wx_cache')"); ev("mhWxRefresh(true)"); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(400)
    refresh(mk(2, -3, -4)); m = lines()
    if 'Below freezing today' not in m['Outdoor swimming']: f.add('BUG', f'1: freezing warning: {m["Outdoor swimming"]}')
    refresh(mk(7, 2, 4)); m = lines()
    if 'cold day' not in m['Outdoor swimming'] or 'Below freezing' in m['Outdoor swimming']: f.add('BUG', f'2: cold-day note only: {m["Outdoor swimming"]}')
    refresh(mk(20, 11, 20)); m = lines()
    if 'cold' in m['Outdoor swimming'].lower() or '❄' in m['Outdoor swimming']: f.add('BUG', f'3: no cold note on a mild day: {m["Outdoor swimming"]}')
    refresh(mk(2, -3, -4)); m = lines()
    for k in ['Walking', 'Gym', 'Swimming pool']:
        if '❄' in m[k] or 'cold water' in m[k].lower(): f.add('BUG', f'4: {k} must not get the cold-water note: {m[k]}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
