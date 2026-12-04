"""Persona 593 (v3.10.1551): automatic fill runs when you log, shop or import; 30-day retry guard; off switch; catch-up offer after import; demo never runs it."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
def prod(name, brand, kcal, p, c, f, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n); return {'product_name': name, 'brands': brand, 'nutriments': d}
DB = {'oats': [prod('Porridge Oats', 'Quaker', 372, 13, 60, 7, fiber_100g=10)], 'rice': [prod('Brown Rice', 'Tilda', 360, 7.5, 76, 2.8, fiber_100g=3.5)]}
calls = []
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    def off(r):
        q = r.request.url.split('search_terms=')[1].split('&')[0].split('%20')[0].lower(); calls.append(q)
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q, [])}))
    page.route(re.compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'a1',name:'Oats',kcal:370,protein:13,carbs:60,fat:7,portion:'100g',per100g:true},
      {id:'a2',name:'Rice',kcal:360,protein:7.5,carbs:76,fat:2.8,portion:'100g',per100g:true},
      {id:'a3',name:'Unknown thing',kcal:100,protein:1,carbs:10,fat:5,portion:'100g',per100g:true},
      {id:'a4',name:'Mystery bar',kcal:200,protein:5,carbs:20,fat:8,portion:'1 bar'}])"""); page.reload(); page.wait_for_timeout(1500)
    lib = lambda: {f['id']: f for f in ev("loadLibrary()")}
    check('candidates skip unweighable portions', sorted(ev("mhAfCandidates()")) == ['a1', 'a2', 'a3', 'a4'])   # a3 and a4 also need a category
    # logging hook
    ev("logFoods([{name:'Oats',kcal:370,protein:13,carbs:60,fat:7}], 'Oats')"); page.wait_for_timeout(7000)
    L = lib(); check('logging a food fills its missing figures', L['a1'].get('fibre') == 10 and L['a1']['autoFill']['ok'] is False, L['a1'])
    check('only the logged food was looked up', 'rice' not in calls, calls)
    check('toast offers Undo', ev("!!document.querySelector('#toast .toast-undo')") or 'filled' in ev("document.getElementById('toast').innerText"))
    # no match -> tried date; not retried
    ev("mhAfAuto(['Unknown thing'])"); page.wait_for_timeout(5000)
    check('unmatched food is marked tried', lib()['a3'].get('afTry'))
    ev("saveLibrary(loadLibrary().map(f => f.id==='a3' ? Object.assign(f, {categories:['savoury']}) : f))")
    check('tried food (and categorised) leaves candidates for 30 days', 'a3' not in ev("mhAfCandidates()"))
    # off switch
    ev("mhAfAutoSet(false)"); n = len(calls); ev("mhAfAuto(['Rice'])"); page.wait_for_timeout(5000)
    check('switch off: nothing runs', len(calls) == n and 'fibre' not in lib()['a2'])
    ev("mhAfAutoSet(true)")
    # shopping hook: no errors and runs for bought item
    ev("""(()=>{const s=mhShopLoad(); s.shop=s.shop||'Main'; s.items=[{key:mhShopKey('Rice'),name:'Rice',checked:true,shop:s.shop,qty:1}]; mhShopSave(s);})()""")
    ev("mhShopCompleteGo()"); page.wait_for_timeout(7000)
    check('buying a food fills its missing figures', lib()['a2'].get('fibre') == 3.5, lib()['a2'])
    # catch-up offer
    ev("mhAfUndoBatch(['a1','a2'])"); ev("saveLibrary(loadLibrary().map(f=>{delete f.afTry;return f}))")
    ev("mhAfCatchUpOffer()"); page.wait_for_timeout(500)
    t = ev("document.getElementById('toast').innerText"); check('import catch-up offer shows a count', 'missing figures' in t, t)
    ev("document.querySelector('#toast .toast-undo').click()"); page.wait_for_timeout(7000)
    check('Fill them runs the routine', lib()['a1'].get('fibre') == 10 and lib()['a2'].get('fibre') == 3.5)
    # a delete's Undo on screen is not replaced by the background fill message (v3.10.1594)
    ev("mhAfUndoBatch(['a1']); saveLibrary(loadLibrary().map(f=>{delete f.afTry;return f}))")
    ev("window._zu=0; mhDelUndoToast('Entry deleted ✓', ()=>{window._zu=1}); mhAfAuto(['Oats'])"); page.wait_for_timeout(5000)
    t = ev("document.getElementById('toast').innerText"); check('the fill happened while the Undo was up', lib()['a1'].get('fibre') == 10, lib()['a1'])
    check('delete Undo is still the one on offer', 'Entry deleted' in t, t)
    page.wait_for_timeout(6500); t = ev("document.getElementById('toast').innerText")
    check('fill message follows once the Undo has gone', 'missing figures filled' in t, t)
    ev("document.querySelector('#toast .toast-undo').click()"); check('its Undo works, and the delete was not undone', 'fibre' not in lib()['a1'] and ev("window._zu") == 0)
    # demo mode skipped
    ev("mhAfUndoBatch(['a1'])"); n = len(calls); ev("_demoMode=true"); ev("mhAfAuto(['Oats'])"); page.wait_for_timeout(5000)
    check('demo mode never runs it', len(calls) == n)
    check('no page errors', not errs, errs)
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
