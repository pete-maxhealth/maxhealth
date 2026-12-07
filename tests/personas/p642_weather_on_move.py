"""Persona 642 (v3.10.1635): the weather tile lives on Move, not Today.
Gone from the Today dashboard and its order; a Today order saved with weather in it keeps the rest; a hidden Weather on Today stays hidden on Move; hiding on Move asks first and the Hidden strip brings it back;
the Water headline's heat part is tappable and says what the weather is, and offers the tile on Move; no heat part on a mild day; search finds the tile and points at Move."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); ctx.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    if ev("!!document.querySelector('#view-dash #mhWxCard')"): f.add('BUG', '1: weather still on Today')
    if not ev("!!document.querySelector('#view-move #mhWxCard')"): f.add('BUG', '2: weather not on Move')
    if 'weather' in ev("getDashboardOrder()") or 'weather' in ev("DASHBOARD_SECTION_LABELS && Object.keys(DASHBOARD_SECTION_IDS)"): f.add('BUG', '3: weather still a Today card')
    # old Today layout: weather in the order and hidden
    ev("localStorage.setItem('mh_dashboard_order', JSON.stringify(['water','weight','weather','fasting','ketosis','macros','mealplan','macroratio','fibre','goalcheck','symptoms','treatment','log','guides','daymode']))")
    ev("localStorage.setItem('mh_dashboard_hidden', JSON.stringify(['weather']))"); ev("localStorage.removeItem('mh_move_hidden')")
    o = ev("getDashboardOrder()")
    if 'weather' in o or o[0] != 'water': f.add('BUG', f'4: order keeps the rest and drops weather: {o}')
    if 'weather' not in ev("getMoveHidden()") or ev("getDashboardHidden()") != []: f.add('BUG', '5: hidden state moves to Move')
    ev("toggleMoveSectionHidden('weather')")  # show again
    # heat: tappable, explains, offers Move
    ev("localStorage.setItem('mh_wx_loc', JSON.stringify({lat:51.5,lon:-0.1,name:'London'})); localStorage.setItem('mh_wx_cache', JSON.stringify({v:3,lat:51.5,lon:-0.1,at:Date.now(),date:todayStr(),temp:31,feelsNow:33,code:0,feelsMax:34,hi:32,lo:20,uv:7,rainPct:0,hr:[],days:null}))")
    ev("updateDashboard(true)"); page.wait_for_timeout(500)
    t = ev("document.getElementById('waterTarget').innerText")
    if 'heat' not in t or not ev("!!document.querySelector('#waterTarget [onclick*=mhWaterHeatWhy]')"): f.add('BUG', f'6: heat part is tappable: {t}')
    ev("mhWaterHeatWhy()"); page.wait_for_timeout(300)
    toast = ev("(document.getElementById('toast')||document.querySelector('.toast')||{innerText:''}).innerText")
    if '+500ml' not in toast or '34' not in toast: f.add('BUG', f'7: toast says what the weather is: {toast}')
    ev("mhGoMove('mhWxCard')"); page.wait_for_timeout(500)
    if not ev("document.getElementById('view-move').classList.contains('active') || getComputedStyle(document.getElementById('view-move')).display !== 'none'"): f.add('BUG', '8: heat tap goes to Move')
    # mild day: no heat part
    ev("localStorage.setItem('mh_wx_cache', JSON.stringify({v:3,lat:51.5,lon:-0.1,at:Date.now(),date:todayStr(),temp:14,feelsNow:13,code:3,feelsMax:15,hi:15,lo:9,uv:2,rainPct:20,hr:[],days:null}))"); ev("updateDashboard(true)"); page.wait_for_timeout(400)
    if 'heat' in ev("document.getElementById('waterTarget').innerText"): f.add('BUG', '9: no heat part on a mild day')
    # hide on Move asks first and the strip restores it
    ev("mhWxHideAsk()"); page.wait_for_timeout(300)
    txt = ev("document.body.innerText")
    if 'Hidden list at the top of Move' not in txt and 'also gives your exercise advice' not in txt: f.add('BUG', '10: hide asks first and says what else it does')
    # search points at Move
    hit = ev("SITE_SEARCH_SETTINGS.find(x=>x.key==='dash-weather')")
    if not hit or hit.get('subtab') != 'move': f.add('BUG', f'11: search entry points at Move: {hit}')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
