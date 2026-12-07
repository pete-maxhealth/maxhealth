"""Persona 648 (v3.10.1642): the alcohol-free group is "0% alcohol". Starter drinks use it, old "drinks: 0%" library entries are migrated, the Add a drink group list offers it, Choose my usual drinks shows it, no "0%" group is left."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); page = ctx.new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev("localStorage.setItem('maxhealth_foods', JSON.stringify([{id:'a1',name:'Old Zero Lager',kcal:60,protein:1,carbs:12,fat:0,portion:'330ml',abv:0,categories:['drinks: 0%']},{id:'a2',name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}]))")
    cats = ev("loadLibrary().map(x=>x.categories.join('|'))")
    if cats[0] != 'drinks: 0% alcohol': f.add('BUG', f'1: old entry migrated: {cats}')
    if cats[1] != 'alcohol|drinks: beer': f.add('BUG', f'2: others untouched: {cats}')
    r = ev("mhPoolApply('med', {drinks:true})")
    allc = ev("(()=>{const o={};loadLibrary().forEach(x=>(x.categories||[]).forEach(c=>{if(/^drinks: /.test(c))o[c]=(o[c]||0)+1}));return o})()")
    if not allc.get('drinks: 0% alcohol', 0) >= 2: f.add('BUG', f'3: starter alcohol-free drinks in the new group: {allc}')
    if 'drinks: 0%' in allc: f.add('BUG', f'4: old group left: {allc}')
    if ev("document.body.innerHTML.includes('value=\"0%\"')"): f.add('BUG', '5: add-a-drink group list still has the old value')
    if not ev("document.body.innerHTML.includes('value=\"0% alcohol\"')"): f.add('BUG', '6: add-a-drink group list offers 0% alcohol')
    ev("startDemoMode('alex')"); page.wait_for_timeout(2000); ev("mhDrinksChoose()"); page.wait_for_timeout(300)
    t = ev("(document.getElementById('mhDrinkChooseOverlay')||{innerText:''}).innerText")
    if '0% alcohol' not in t.lower(): f.add('BUG', f'7: Choose my usual drinks heading: {t[:200]}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
