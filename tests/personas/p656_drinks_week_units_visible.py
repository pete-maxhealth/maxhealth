"""Persona 656 (v3.10.1651): units so far this week are always visible on the Drinks card when alcohol is in play (a usual drink with strength, or units this week); no line for a card with no alcohol; the number matches the Weekly alcohol total and moves when an alcoholic drink is logged."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("saveLibrary([{name:'Cola',kcal:140,protein:0,carbs:35,fat:0,portion:'330ml',abv:0,categories:['drinks: soft'],water:'yes'}]); localStorage.setItem('mh_drinks_usual', JSON.stringify(['Cola']))"); ev("state.history=[]; state.todayLog=[]; mhDrinksRender()")
    if ev("!!document.getElementById('drinksWeekUnits')"): f.add('BUG', '1: no week line on a card with no alcohol')
    ev("saveLibrary([{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}]); localStorage.setItem('mh_drinks_usual', JSON.stringify(['Pint Of Lager']))"); ev("mhDrinksRender()")
    t = ev("(document.getElementById('drinksWeekUnits')||{innerText:''}).innerText")
    if 'This week: 0 units so far' not in t: f.add('BUG', f'2: line shows with alcohol in the usual list: {t}')
    if ev("getComputedStyle(document.getElementById('drinksDetail')).display") != 'none': f.add('BUG', '3: the ? stays closed (the line is outside it)')
    ev("mhDrinkPlus(0)"); page.wait_for_timeout(400)
    t = ev("(document.getElementById('drinksWeekUnits')||{innerText:''}).innerText")
    if 'This week: 2.4 units so far' not in t: f.add('BUG', f'4: moves when a pint is logged: {t}')
    if f'{ev("mhAlcWeekUnits()")}' not in t: f.add('BUG', '5: same number as the guidance line')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
