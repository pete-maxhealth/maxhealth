"""Clip (8 Dec 2026): the weather tile, "More than the weather" (WEATHER_VIDEO.md). Fresh profile, mocked Open-Meteo forecast (demo_weather.py), male narrator, taps only, no typing.
Scenes: find it on Move, your exercise, one line each on a wet morning, the hour strip, the heat water note on Today, Not right? Adjust, the four seasons, the hide confirmation.
Output /home/claude/voice/clip/out_weather/c_weather.mp4"""
import sys, os, re, json, datetime; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
from demo_weather import SEASONS, week
LINES = [
 "This is not just a weather report. Find it on Move, right next to your exercise. It tells you what the day means for the exercise you actually do.",
 "Tell it what you do, once. Walking, outdoor swimming, the gym, anything you add. Each one has its own rule, like never walking after dark.",
 "Then every activity gets its own line. On a wet morning the walk waits for the dry hours, the swim goes ahead because rain does not matter in the water, and the gym does not care at all.",
 "Heat, wind, daylight and your finish time all feed into the best time. Scroll the hours and watch the day change.",
 "On a hot day your water target rises too, and one tap tells you why. It eases the suggested effort as well.",
 "Forecast wrong? Your word wins. Tap not right, adjust, and say what it feels like, or whether it is wet.",
 "Same set-up, different time of year. Watch the walking window shrink as the days get shorter. Yes, this is a normal British week.",
 "Switch the tile off and you lose all of that, so it asks first. It is advice only. Ignore it whenever you like. Sample data shown.",
]
CUR = {'body': None}
def wet_morning():
    b = week('autumn')
    for i in range(0, 11): b['hourly']['precipitation_probability'][i] = 90; b['hourly']['weather_code'][i] = 63
    for i in range(11, 24): b['hourly']['precipitation_probability'][i] = 5; b['hourly']['weather_code'][i] = 1
    return b
def hot_day():
    b = week('summer')
    for k in b['daily']:
        if isinstance(b['daily'][k], list): b['daily'][k] = b['daily'][k][1:] + b['daily'][k][:1]
    for k in b['hourly']:
        if isinstance(b['hourly'][k], list): b['hourly'][k] = b['hourly'][k][24:] + b['hourly'][k][:24]
    b['current'] = {'temperature_2m': b['hourly']['temperature_2m'][8], 'apparent_temperature': b['hourly']['apparent_temperature'][8], 'weather_code': 0}
    return b
def at(h, iso, hh=7, mm=30):
    y, m, d = map(int, iso.split('-')); h.page.clock.set_system_time(datetime.datetime(y, m, d, hh, mm))
def refresh(h): h.page.evaluate("mhWxRefresh(true)"); h.wait(1.6)
def setup(h):
    P = h.page.evaluate
    def wx(r): r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(CUR['body']))
    h.page.route(re.compile(r'https://api\.open-meteo\.com/.*'), wx)
    A = SEASONS['autumn']; CUR['body'] = wet_morning()
    h.page.clock.install(time=datetime.datetime(2027, 10, 11, 7, 30))
    P("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display=''"); h.wait(0.5)
    P("onboardNext(2)"); h.page.fill('#onboardName', 'Ola'); P("onboardNext(3)"); P("obSetSex('male')"); h.page.fill('#onboardAge', '58'); h.page.fill('#onboardHeight', '176'); h.page.fill('#onboardWeight', '82'); h.page.fill('#onboardTarget', '78')
    P("onboardNext(4)"); P("obSetActivity('light')"); P("obSetGoal('lose')"); P("onboardNext(5)"); P("obSetCondition('general')"); P("onboardNext(6)")
    with h.page.expect_navigation(wait_until='load', timeout=20000): P("onboardFinish()")
    h.page.wait_for_timeout(1500)
    P("window.__mhWxHour = 7; localStorage.setItem('mh_wx_loc', JSON.stringify({lat:%s,lon:%s,name:'London'}))" % (A['lat'], A['lon']))
    P("localStorage.setItem('mh_wx_acts', JSON.stringify([{n:'Walking',k:'dry',late:'',dl:true},{n:'Outdoor swimming',k:'water',late:'',dl:false},{n:'Gym',k:'indoor',late:'',dl:false}]))")
    P("mhWxRefresh(true)"); h.wait(1.5)
    P("switchTabById('move')"); h.wait(1.0)
def s0(h):
    h.smooth('#mhWxCard'); h.wait(3.0)
def s1(h):
    h.tap('#mhWxCard [onclick="mhWxActsOpen()"]', 1.5)
    h.page.evaluate("var b=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.getAttribute('onclick')==='mhWxActsSave()'});b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
    h.tap('button[onclick="mhWxActsSave()"]', 1.5)
def s2(h):
    h.smooth('#mhWxCard'); h.wait(4.5)
def s3(h):
    JS = "var c=document.getElementById('mhWxCard');var s=[].slice.call(c.querySelectorAll('*')).find(function(e){return e.scrollWidth>e.clientWidth+20&&getComputedStyle(e).overflowX!=='visible'});if(s)s.scrollTo({left:%s,behavior:'smooth'})"
    h.page.evaluate(JS % 's.scrollWidth'); h.wait(3.0); h.page.evaluate(JS % '0'); h.wait(2.0)
def s4(h):
    CUR['body'] = hot_day(); at(h, '2027-07-13'); h.page.evaluate("mhWxRefresh(true)"); h.wait(2.0)
    h.tap('#todaytab-dash', 1.2)
    h.page.evaluate("try{updateDashboard()}catch(e){}"); h.wait(1.0)
    h.tap('span[onclick*="mhWaterHeatWhy"]', 2.5)
    try: h.tap('text=See weather', 2.5)
    except Exception: h.page.evaluate("mhGoMove('mhWxCard')"); h.wait(2.0)
def s5(h):
    h.page.evaluate("switchSubTab('today','move',document.getElementById('todaytab-move'))"); h.wait(0.8); h.smooth('#mhWxCard'); h.tap('#mhWxCard [onclick="mhWxOpenOverride()"]', 1.5)
    h.page.select_option('#mhWxWet', label='Wet'); h.wait(1.2)
    h.tap('button[onclick="mhWxSaveOverride()"]', 2.5)
    h.tap('#mhWxCard [onclick="mhWxOpenOverride()"]', 1.0)
    h.tap('button[onclick="mhWxClearOverride()"]', 2.0)
def s6(h):
    for key in ('summer', 'autumn', 'winter', 'spring'):
        S = SEASONS[key]; CUR['body'] = week(key); at(h, S['date']); refresh(h); h.smooth('#mhWxCard'); h.wait(1.6)
def s7(h):
    h.tap('[onclick="mhWxHideAsk()"]', 3.0)
    h.tap('button:visible:has-text("Cancel")', 1.5)
run_clip('weather', LINES, [s0, s1, s2, s3, s4, s5, s6, s7], 'http://localhost:5757/', setup=setup, trim_lead=True)
