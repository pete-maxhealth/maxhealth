"""Persona 645 (v3.10.1639): the AI context carries a DRINKS line from what was logged.
Units from the Library strength, drink days, kcal/carbs from drinks, water from drinks, groups; a drink with no strength is counted without units; nothing is added when no drinks were logged."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("saveLibrary([{name:'Toast',kcal:300,protein:10,carbs:50,fat:5,portion:'100g'},{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']},{name:'Cola',kcal:140,protein:0,carbs:35,fat:0,portion:'330ml',abv:0,categories:['drinks: soft']}])")
    ev("""(()=>{ const L=(n,k,c,a,w)=>({name:n,description:n,kcal:k,carbs:c,protein:0,fat:0,amount:a||'',waterMl:w||0});
      state.history=[ {date:'01/12/26',totals:{kcal:1700,carbs:260},log:[L('Toast',1500,250),L('Pint Of Lager',200,12,'568ml')]}, {date:'02/12/26',totals:{kcal:1540,carbs:275},log:[L('Toast',1400,240),L('Cola',140,35,'330ml',330)]}, {date:'03/12/26',totals:{kcal:1800,carbs:200},log:[L('Toast',1800,200)]} ]; saveState(); })()""")
    t = ev("mhDrinksContext(state.history)")
    if '2 drink day(s) of 3' not in t: f.add('BUG', f'1: drink days: {t}')
    if '2.4 alcohol units in total' not in t: f.add('BUG', f'2: units from the Library strength: {t}')
    if '330 ml' in t or 'about 110 ml/day of water' not in t: f.add('BUG', f'3: water from drinks averaged over days: {t}')
    if 'beer 1' not in t or 'soft 1' not in t: f.add('BUG', f'4: groups: {t}')
    if 'kcal/day' not in t: f.add('BUG', f'5: kcal from drinks: {t}')
    ctx = ev("patientContextBlock(buildPatientContext(state.history))")
    if 'DRINKS (this period' not in ctx or 'do not tell them to stop' not in ctx: f.add('BUG', '6: the context carries the DRINKS line')
    ev("state.history=[{date:'01/12/26',totals:{kcal:1500},log:[{name:'Toast',description:'Toast',kcal:1500,carbs:200,protein:0,fat:0}]}]; saveState()")
    if ev("mhDrinksContext(state.history)") != '' or 'DRINKS (this period' in ev("patientContextBlock(buildPatientContext(state.history))"): f.add('BUG', '7: no line when no drinks were logged')
    ev("""state.history=[{date:'01/12/26',totals:{kcal:1500},log:[{name:'Mystery Lager',description:'Mystery Lager',kcal:200,carbs:15,protein:0,fat:0,amount:'500ml'}]}]; saveLibrary(loadLibrary().concat([{name:'Mystery Lager',kcal:200,carbs:15,protein:0,fat:0,portion:'500ml',categories:['alcohol']}])); saveState()""")
    t2 = ev("mhDrinksContext(state.history)")
    if 'no strength set' not in t2: f.add('BUG', f'8: a drink with no strength is counted without units: {t2}')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
