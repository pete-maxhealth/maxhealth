"""Persona 655 (v3.10.1650): demo personas carry sample weather. In a demo the Move weather tile shows a sample place and a sample forecast for the time of year, with the persona's own exercise, with no network call; the real place, forecast and exercise are never touched; leaving the demo brings the real ones back."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; calls = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    def route(r):
        u = r.request.url
        if u.startswith('http://localhost'): return r.continue_()
        if 'open-meteo' in u: calls.append(u)
        r.abort()
    ctx.route(re.compile(r'^https?://'), route)
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()")
    real = {'lat': 55.95, 'lon': -3.19, 'name': 'Zzqreal'}
    ev("(r=>{ localStorage.setItem('mh_wx_loc', JSON.stringify(r)); localStorage.setItem('mh_wx_acts', JSON.stringify([{n:'Golf',k:'dry',late:'',dl:false}])); })(" + json.dumps(real) + ")")
    n0 = len(calls)
    ev("startDemoMode('alex')"); page.wait_for_timeout(3000); ev("switchTabById('move')"); page.wait_for_timeout(800)
    card = ev("(document.getElementById('mhWxCard')||{innerText:''}).innerText")
    if 'London (sample)' not in card: f.add('BUG', f'1: sample place in the demo tile: {card[:200]}')
    if 'Zzqreal' in card: f.add('BUG', '2: real place must not show in the demo')
    if 'high' not in card.lower() or 'rain' not in card.lower(): f.add('BUG', f'3: sample forecast figures: {card[:200]}')
    acts = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText")
    if 'Running' not in acts or 'Golf' in acts: f.add('BUG', f"4: Alex's own exercise, not the real one: {acts[:200]}")
    if len(calls) != n0: f.add('BUG', f'5: the demo made weather network calls: {calls[n0:]}')
    if json.loads(ev("localStorage.getItem('mh_wx_loc')")) != real: f.add('BUG', '6: real place untouched in the demo')
    if json.loads(ev("localStorage.getItem('mh_wx_acts')"))[0]['n'] != 'Golf': f.add('BUG', '7: real exercise untouched in the demo')
    if ev("localStorage.getItem('mh_wx_cache')") is not None: f.add('BUG', '8: no demo forecast written to real storage')
    ctxt = ev("patientContextBlock(buildPatientContext(state.history))")
    if "TODAY'S WEATHER" not in ctxt or 'Running' not in ctxt: f.add('BUG', '9: the demo AI context carries the sample weather')
    ev("startDemoMode('karen')"); page.wait_for_timeout(2500); ev("switchTabById('move')"); page.wait_for_timeout(600)
    acts = ev("(document.getElementById('mhWxActs')||{innerText:''}).innerText")
    if 'Yoga' not in acts or 'Running' in acts: f.add('BUG', f"10: Karen's own exercise: {acts[:200]}")
    ev("exitDemoMode()"); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(600)
    card = ev("(document.getElementById('mhWxCard')||{innerText:''}).innerText")
    if 'London (sample)' in card: f.add('BUG', '11: sample weather gone after the demo')
    if json.loads(ev("localStorage.getItem('mh_wx_loc')")) != real: f.add('BUG', '12: real place back after the demo')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
