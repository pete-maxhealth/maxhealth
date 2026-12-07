"""Persona 637 (v3.10.1630): the weather tile advises for the exercise you do (My exercise).
On a wet day: outdoors-prefers-dry finds no comfortable time, on/in water ignores the rain, indoors says the weather does not matter; a finish-by time and daylight narrow the window;
past the finish-by time there is no window; indoor-only hides the outdoor tips, effort and hour strip; nothing set shows the invitation; choices survive a reload; hiding the tile asks first and says what else it does."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
F = [14]*24
hourly = {'time': [f'2026-10-06T{h:02d}:00' for h in range(24)], 'temperature_2m': [x-2 for x in F], 'apparent_temperature': F, 'weather_code': [63]*24,
          'precipitation_probability': [85]*24, 'uv_index': [1]*24, 'wind_speed_10m': [10]*24, 'wind_gusts_10m': [15]*24}
body = {'current': {'temperature_2m': 12, 'apparent_temperature': 11, 'weather_code': 63},
        'daily': {'apparent_temperature_max': [15], 'temperature_2m_max': [14], 'temperature_2m_min': [9], 'uv_index_max': [2], 'precipitation_probability_max': [85]}, 'hourly': hourly}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    def route(r):
        u = r.request.url
        if u.startswith('http://localhost'): return r.continue_()
        if 'api.open-meteo.com' in u: return r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(body))
        r.abort()
    ctx.route(re.compile(r'^https?://'), route)
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("onboardNext(2)"); page.fill('#onboardName', 'Ola'); ev("onboardNext(3)"); ev("obSetSex('male')"); page.fill('#onboardAge', '58'); page.fill('#onboardHeight', '176'); page.fill('#onboardWeight', '82'); page.fill('#onboardTarget', '78')
    ev("onboardNext(4)"); ev("obSetActivity('light')"); ev("obSetGoal('lose')"); ev("onboardNext(5)"); ev("obSetCondition('general')"); ev("onboardNext(6)")
    with page.expect_navigation(wait_until='load', timeout=20000): ev("onboardFinish()")
    page.wait_for_timeout(1500)
    ev("window.__mhWxHour = 8; localStorage.setItem('mh_wx_loc', JSON.stringify({lat:38.42,lon:27.14,name:'Izmir'}))")
    ev("mhWxRefresh(true)"); page.wait_for_timeout(1500)
    ev("switchTab('today', document.getElementById('maintab-today'))"); page.wait_for_timeout(400)
    card = lambda: ev("(document.getElementById('mhWxCard')||{innerText:''}).innerText")
    html = lambda: ev("(document.getElementById('mhWxCard')||{innerHTML:''}).innerHTML")
    if 'Tell me what exercise you do' not in card(): f.add('BUG', '1: no invitation when nothing is set')
    def setacts(names, late=None, dl=None):
        ev("mhWxActsOpen()"); page.wait_for_timeout(100)
        for n in names:
            i = ev(f"[...document.querySelectorAll('#mhWxCard span[onclick^=mhWxActTog]')].findIndex(e=>e.textContent==={json.dumps(n)})")
            ev(f"mhWxActTog({i if i >= 0 else 0})") if False else None
        return
    PRE = ev("['Walking','Running','Cycling','Hiking','Golf','Outdoor swimming','Kayaking or paddleboarding','Surfing','Gym','Swimming pool','Yoga or home workout','Classes']")
    def pick(names, late=None, dl=None):
        ev("localStorage.removeItem('mh_wx_acts')"); ev("mhWxActsOpen()"); page.wait_for_timeout(100)
        for n in names: ev(f"mhWxActTog({PRE.index(n)})")
        for i, n in enumerate(names):
            if late and n in late: ev(f"mhWxActLate({i}, '{late[n]}')")
            if dl and n in dl: ev(f"mhWxActDl({i}, true)")
        ev("mhWxActsSave()"); page.wait_for_timeout(300)
    pick(['Walking', 'Outdoor swimming', 'Gym'], late={'Walking': '19'})
    c = card()
    if 'Tell me what exercise you do' in c: f.add('BUG', '2: invitation still shown once set')
    m = {k: ev(f"[...document.querySelectorAll('#mhWxActs div')].map(e=>e.innerText).find(t=>t.indexOf({json.dumps(k)})>=0)||''") for k in ['Walking', 'Outdoor swimming', 'Gym']}
    if 'nothing comfortable' not in m['Walking']: f.add('BUG', f'3: walking on a wet day should have no comfortable time: {m["Walking"]}')
    if '08:00-22:00' not in m['Outdoor swimming'] and '08:00' not in m['Outdoor swimming']: f.add('BUG', f'4: swimming ignores the rain: {m["Outdoor swimming"]}')
    if 'Rain does not matter' not in m['Outdoor swimming']: f.add('BUG', '4b: water note missing')
    if 'indoors' not in m['Gym']: f.add('BUG', f'5: gym is indoors: {m["Gym"]}')
    if 'not after 19:00' not in m['Walking']: f.add('BUG', f'6: finish-by shown: {m["Walking"]}')
    # finish-by narrows a water activity
    pick(['Outdoor swimming'], late={'Outdoor swimming': '12'})
    t = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText")
    if '08:00-12:00' not in t or 'not after 12:00' not in t: f.add('BUG', f'7: finish-by narrows the window: {t}')
    # past the finish time
    ev("window.__mhWxHour = 13; mhWxRender()"); t = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText")
    if 'nothing comfortable' not in t: f.add('BUG', f'8: no window after the finish-by time: {t}')
    # daylight only keeps the window inside the sun hours
    ev("window.__mhWxHour = 6"); pick(['Outdoor swimming'], dl={'Outdoor swimming': 1})
    t = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText"); mm = re.search(r'best (\d\d):00-(\d\d):00', t)
    sun = ev("(()=>{const s=mhSunTimes(38.42,27.14,new Date());return s&&s.rise?[s.rise.getHours(),s.set.getHours()+(s.set.getMinutes()>0?1:0)]:null})()")
    if not mm or not sun or int(mm.group(1)) < sun[0] or int(mm.group(2)) > sun[1] or 'daylight only' not in t: f.add('BUG', f'9: daylight window {t} sun {sun}')
    # indoor only: no outdoor tips, effort or strip
    ev("window.__mhWxHour = 8"); pick(['Gym', 'Yoga or home workout'])
    h = html()
    if ev("!!document.getElementById('mhWxHours')"): f.add('BUG', '10: hour strip shown to an indoor-only user')
    if 'Suggested effort today' in h or '🌧 Wet:' in h: f.add('BUG', '11: outdoor tips shown to an indoor-only user')
    if 'Tell me what exercise you do' in card(): f.add('BUG', '12: invitation after choosing')
    # a mix with a water activity: rain tip hidden, strip kept
    pick(['Outdoor swimming'])
    if '🌧 Wet:' in html(): f.add('BUG', '13: rain tip for a water-only user')
    if not ev("!!document.getElementById('mhWxHours')"): f.add('BUG', '14: strip hidden for an outdoor user')
    # a walker still gets the rain tip
    pick(['Walking'])
    if '🌧 Wet:' not in html(): f.add('BUG', '15: walker should still get the rain tip')
    # the Add your own name box is usable (it was squeezed to nothing beside the dropdown and button)
    ev("mhWxActsOpen()"); w = ev("document.getElementById('mhWxOwnName').getBoundingClientRect().width")
    if w < 200: f.add('BUG', f'15b: Add your own name box too narrow: {w}px')
    # custom activity and removal
    ev("mhWxActsOpen()"); ev("document.getElementById('mhWxOwnName').value='Bowls'; document.getElementById('mhWxOwnKind').value='dry'; mhWxActAdd()")
    if ev("document.querySelectorAll('#mhWxCard .mh-x').length") != 2: f.add('BUG', '16: custom activity added')
    ev("mhWxActDel(0)"); ev("mhWxActsSave()"); page.wait_for_timeout(300)
    if [a['n'] for a in ev("mhWxActs()")] != ['Bowls']: f.add('BUG', f'17: removal/custom saved: {ev("mhWxActs()")}')
    # reload keeps it
    with page.expect_navigation(wait_until='load', timeout=20000): ev("location.reload()")
    page.wait_for_timeout(1500)
    if [a['n'] for a in ev("mhWxActs()")] != ['Bowls']: f.add('BUG', '18: choice lost on reload')
    # hide asks first
    ev("switchTab('today', document.getElementById('maintab-today'))"); page.wait_for_timeout(300)
    ev("mhWxHideAsk()"); page.wait_for_timeout(200)
    if 'water target' not in ev("(document.querySelector('.app-modal-msg')||{innerText:''}).innerText"): f.add('BUG', '19: hide does not explain what else the tile does')
    ev("document.getElementById('appModalCancel').click()"); page.wait_for_timeout(200)
    if ev("getComputedStyle(document.getElementById('mhWxCard')).display") == 'none': f.add('BUG', '20: cancelled hide still hid the tile')
    # cancel in the editor keeps old choices
    ev("mhWxActsOpen(); mhWxActTog(0)"); ev("mhWxRender()")
    if [a['n'] for a in ev("mhWxActs()")] != ['Bowls']: f.add('BUG', '21: cancel changed choices')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
