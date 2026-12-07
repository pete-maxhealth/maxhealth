"""Persona 654 (v3.10.1648): the AI context carries TODAY'S WEATHER (figures only: high, low, feels-like, rain, UV, heat water raise, the exercise they chose) when a location is set and today's forecast is on the device; never the place name; nothing when no location, or the forecast is from another day."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ctx = lambda: ev("patientContextBlock(buildPatientContext(state.history))")
    if "TODAY'S WEATHER" in ctx(): f.add('BUG', '1: nothing without a location')
    ev("""(()=>{ const d=todayStr();
      localStorage.setItem('mh_wx_loc', JSON.stringify({lat:51.5,lon:-0.12,name:'Zzqtown'}));
      localStorage.setItem('mh_wx_cache', JSON.stringify({v:3,lat:51.5,lon:-0.12,at:Date.now(),date:d,temp:20,feelsNow:21,code:1,feelsMax:31,hi:28,lo:14,uv:7,rainPct:10,hr:null,days:[]}));
      localStorage.setItem('mh_wx_acts', JSON.stringify([{n:'Walking',k:'dry',late:'',dl:false},{n:'Outdoor swimming',k:'water',late:'',dl:false}])); })()""")
    c = ctx()
    if "TODAY'S WEATHER" not in c: f.add('BUG', '2: line present with location and today forecast')
    for need in ['high 28°C', 'low 14°C', 'feels up to 31°C', '10% chance of rain', 'UV 7', 'Walking, Outdoor swimming']:
        if need not in c: f.add('BUG', f'3: missing {need}')
    if 'Zzqtown' in c or '51.5,' in c or 'lat' in c.split("TODAY'S WEATHER")[1].split(chr(10))[0].lower(): f.add('BUG', '4: place or coordinates leaked')
    ev("""(()=>{ const x=JSON.parse(localStorage.getItem('mh_wx_cache')); x.date='2020-01-01'; localStorage.setItem('mh_wx_cache', JSON.stringify(x)); })()""")
    if "TODAY'S WEATHER" in ctx(): f.add('BUG', '5: a forecast from another day is not used')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
