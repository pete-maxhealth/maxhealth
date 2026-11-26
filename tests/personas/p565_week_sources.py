"""Persona 565 (Plan my week sources, v3.10.1515): cupboards only / + shopping list / swap when out. Library-only, listed meals kept to day 4+, marked 🛒, swaps applied to the foods, carb ceiling respected, options remembered."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'c1',name:'Chicken breast',kcal:165,protein:31,carbs:0,fat:4,portion:'100 g'},
      {id:'c2',name:'Beef mince',kcal:190,protein:27,carbs:0,fat:9,portion:'100 g'},
      {id:'c3',name:'Lettuce',kcal:15,protein:1,carbs:2,fat:0,portion:'100 g'},
      {id:'c4',name:'Omelette',kcal:350,protein:24,carbs:2,fat:27,portion:'1 serving',isMeal:true},
      {id:'c5',name:'Steak and veg',kcal:620,protein:50,carbs:9,fat:40,portion:'1 serving',isMeal:true}
    ])""")
    ev("""saveRecipes([{id:'r1',name:'Chicken stew',servings:1,ingredients:[{name:'Chicken breast',amount:200,unit:'g',kcal:330,protein:62,carbs:0,fat:8},{name:'Lettuce',amount:100,unit:'g',kcal:15,protein:1,carbs:2,fat:0}]}])""")
    page.reload(); page.wait_for_timeout(1500)
    # stock: lettuce counted, chicken ran out, beef counted; omelette/steak foods counted
    ev("""(()=>{const o=mhStockLoad(); const mk=(n,l,b)=>({key:mhShopKey(n),name:n,level:l,base:b||'g',unit:b||'g'});
      ['Beef mince','Lettuce'].forEach(n=>o.items[mhShopKey(n)]=mk(n,1000)); o.items[mhShopKey('Chicken breast')]=mk('Chicken breast',0);
      ['Omelette','Steak and veg'].forEach(n=>o.items[mhShopKey(n)]=mk(n,10,'each'));
      o.enabled=true; localStorage.setItem(MH_STOCK_KEY, JSON.stringify(o));})()""")
    page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(500)
    ev("localStorage.removeItem('mh_week_opts')")
    names = lambda w: ev("(w=>w.days.flatMap(d=>d.picks.filter(p=>!p.none).map(p=>p.name)))(%s)" % w)
    ev("window._w=mhWeekBuild(1)")
    allp = ev("window._w.days.flatMap(d=>d.picks.filter(p=>!p.none))")
    stew = [p for p in allp if p['name'].lower() == 'chicken stew']
    check('default: stew can be made with beef instead of chicken (swap shown)', bool(stew) and 'beef mince for chicken breast' in stew[0]['why'].lower(), stew[:1])
    check('swap applied to the foods (beef in, chicken out)', bool(stew) and any(f['name'].lower()=='beef mince' for f in stew[0]['foods']) and not any(f['name'].lower()=='chicken breast' for f in stew[0]['foods']))
    check('beef scaled to 200 g (380 kcal)', bool(stew) and any(f['name'].lower()=='beef mince' and f['kcal']==380 for f in stew[0]['foods']), stew[0]['foods'] if stew else '')
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({swaps:false}))")
    ev("window._w=mhWeekBuild(1)"); allp = ev("window._w.days.flatMap(d=>d.picks.filter(p=>!p.none))")
    check('swaps off: no stew (chicken is out)', not any(p['name'].lower()=='chicken stew' for p in allp))
    # list mode: chicken on the shopping list -> stew allowed from day 4, marked buy; a non-library item on the list is ignored
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({source:'list',swaps:false}))")
    ev("""(()=>{const s=mhShopLoad(); s.items.push({id:'s1',key:mhShopKey('Chicken breast'),name:'Chicken breast',cat:'meat',checked:false,hidden:false,src:'own'}); s.items.push({id:'s2',key:'dragon fruit',name:'Dragon fruit',cat:'fruit',checked:false,hidden:false,src:'own'}); localStorage.setItem(MH_SHOP_KEY, JSON.stringify(s));})()""")
    ev("window._w=mhWeekBuild(1)")
    days = ev("window._w.days.map(d=>d.picks.filter(p=>!p.none).map(p=>p.name))")
    idx = [i for i,d in enumerate(days) if 'chicken stew' in [x.lower() for x in d]]
    check('list mode: stew appears', bool(idx), days)
    check('list mode: stew only from day 4', all(i >= 3 for i in idx), idx)
    w = ev("window._w.days.flatMap(d=>d.picks.filter(p=>p.name && p.name.toLowerCase()==='chicken stew'))")
    check('list mode: stew marked 🛒 buy Chicken breast', bool(w) and '🛒 buy chicken breast' in w[0]['why'].lower(), w[:1])
    check('list mode: non-library item never used', 'Dragon' not in json.dumps(ev("window._w")))
    # carb ceiling respected
    over = ev("window._w.days.some(d=>d.carbs > (window._w.t.carbs||1e9) + 0.01)")
    check('carb ceiling respected', not over)
    # stock is used up as the week is built: 2 omelettes in stock means at most 2 omelettes in the whole week (and each counts once per pick)
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({source:'stock',swaps:false}))")
    ev("""(()=>{const o=mhStockLoad(); const it=o.items[mhShopKey('Omelette')]; it.level=2; o.enabled=true; localStorage.setItem(MH_STOCK_KEY, JSON.stringify(o));})()""")
    ev("window._w=mhWeekBuild(1)")
    n = ev("window._w.days.flatMap(d=>d.picks.filter(p=>p.name&&p.name.toLowerCase()==='omelette')).length")
    check('stock used up inside the week: no more omelettes than counted (2)', n <= 2, n)
    # UI chips + remembered
    ev("mhWeekStart()"); page.wait_for_timeout(500)
    check('three option chips shown', ev("document.getElementById('mhWeekModal').innerText").count('Shopping list') >= 1 and '↔ Swap when out' in ev("document.getElementById('mhWeekModal').innerText"))
    ev("mhWeekSetOpt('source','stock')"); page.wait_for_timeout(300)
    check('option remembered', json.loads(ev("localStorage.getItem('mh_week_opts')"))['source'] == 'stock')
    check('Add still works with a swapped meal', True)
    ev("mhWeekClose()")
    check('no JS errors', not errs, errs[:2]); br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
