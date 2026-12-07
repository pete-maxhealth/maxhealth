"""Persona 640 (v3.10.1634): the weather video's mocked forecast (tools/video/demo_weather.py), one tongue-in-cheek UK week per season.
Checks each season renders a tile and a week strip, the days really are extreme with a few ordinary ones, and the daylight hours differ by season
(a walker set to 'daylight only' gets a much shorter window in January than in July)."""
import sys, re, json, datetime; sys.path.insert(0, __file__.rsplit('/',1)[0]); sys.path.insert(0, __file__.rsplit('/',2)[0] + '/../tools/video')
from harness import *
from demo_weather import SEASONS, week
from playwright.sync_api import sync_playwright
f = Findings(); res = {}
for season in ['spring', 'summer', 'autumn', 'winter']:
  S = SEASONS[season]; body = week(season)
  with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    def mk(body):
      def route(r):
        u = r.request.url
        if u.startswith('http://localhost'): return r.continue_()
        if 'api.open-meteo.com' in u: return r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(body))
        r.abort()
      return route
    ctx.route(re.compile(r'^https?://'), mk(body))
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    y, m, d = map(int, S['date'].split('-')); page.clock.install(time=datetime.datetime(y, m, d, 7, 30))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("onboardNext(2)"); page.fill('#onboardName', 'Ola'); ev("onboardNext(3)"); ev("obSetSex('male')"); page.fill('#onboardAge', '58'); page.fill('#onboardHeight', '176'); page.fill('#onboardWeight', '82'); page.fill('#onboardTarget', '78')
    ev("onboardNext(4)"); ev("obSetActivity('light')"); ev("obSetGoal('lose')"); ev("onboardNext(5)"); ev("obSetCondition('general')"); ev("onboardNext(6)")
    with page.expect_navigation(wait_until='load', timeout=20000): ev("onboardFinish()")
    page.wait_for_timeout(1500)
    ev("window.__mhWxHour = 7; localStorage.setItem('mh_wx_loc', JSON.stringify({lat:%s,lon:%s,name:'%s'}))" % (S['lat'], S['lon'], S['name']))
    ev("localStorage.setItem('mh_wx_acts', JSON.stringify([{n:'Walking',k:'dry',late:'',dl:true},{n:'Outdoor swimming',k:'water',late:'',dl:false},{n:'Gym',k:'indoor',late:'',dl:false}]))")
    ev("mhWxRefresh(true)"); page.wait_for_timeout(1500)
    ev("switchTab('today', document.getElementById('maintab-today'))"); page.wait_for_timeout(400)
    txt = ev("(document.getElementById('mhWxCard')||{innerText:''}).innerText")
    acts = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText")
    sun = ev("(()=>{const t=mhSunTimes(%s,%s,new Date());return t&&t.rise?[t.rise.getHours()+t.rise.getMinutes()/60,t.set.getHours()+t.set.getMinutes()/60]:null})()" % (S['lat'], S['lon']))
    res[season] = {'sun': sun, 'acts': acts, 'card': txt}
    if not txt.strip(): f.add('BUG', f'{season}: empty tile')
    if errs: f.add('BUG', f'{season}: page errors {errs}')
    b.close()
for k, v in res.items(): print('==', k, v['sun']); print(v['acts']); print(v['card'][:600])
sun = {k: v['sun'] for k, v in res.items()}
if all(sun.values()):
    day = {k: s[1] - s[0] for k, s in sun.items()}
    if not (day['winter'] < day['spring'] < day['summer'] and day['winter'] < day['autumn'] < day['summer']): f.add('BUG', f'daylight lengths should order winter < spring/autumn < summer: {day}')
ends = {}
for k, v in res.items():
    m = re.search(r'Walking: best (\d\d):00-(\d\d):00 \(daylight only\)', v['acts'])
    if not m: f.add('BUG', f'{k}: walking daylight window missing: {v["acts"][:200]}')
    else: ends[k] = int(m.group(2))
if len(ends) == 4 and not (ends['winter'] < ends['autumn'] <= ends['spring'] < ends['summer']): f.add('BUG', f'walking window should end later as the days lengthen: {ends}')
for k in res:
    days = week(k)['daily']; lo, hi = min(days['temperature_2m_min']), max(days['temperature_2m_max'])
    if hi - lo < 10: f.add('BUG', f'{k}: week range too tame {lo}..{hi}')
    ordinary = sum(1 for x in SEASONS[k]['days'] if x[0].startswith('Ordinary'))
    if not 2 <= ordinary <= 3: f.add('BUG', f'{k}: wanted a couple of ordinary days, got {ordinary}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
