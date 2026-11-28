"""Persona 592 (v3.10.1551): automatic fill of missing figures. Matching only from products whose own kcal/protein/carbs agree, scaled to the saved portion, never overwrites, flagged verify, Undo, offline safe, audit screen."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
def prod(name, brand, kcal, p, c, f, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n); return {'product_name': name, 'brands': brand, 'nutriments': d}
DB = {'oats': [prod('Chocolate Oat Bar', 'Nix', 450, 6, 60, 18, fiber_100g=3), prod('Porridge Oats', 'Quaker', 372, 13, 60, 7, fiber_100g=10, iron_100g=0.0045, **{'saturated-fat_100g': 1.2})],
      'bread': [prod('Wholemeal Bread', 'Hovis', 250, 9.7, 47, 3, fiber_100g=6.8)],
      'beans': [prod('Baked Beans', 'Heinz', 80, 4.7, 13, 0.2, fiber_100g=3.7)]}
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []; mode = {'off': False}
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    def off(r):
        if mode['off']: return r.abort()
        q = r.request.url.split('search_terms=')[1].split('&')[0]
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q.split('%20')[0].lower(), [])}))
    page.route(re.compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'a1',name:'Oats',kcal:370,protein:13,carbs:60,fat:7,portion:'100g',per100g:true},
      {id:'a2',name:'Bread',kcal:90,protein:3.5,carbs:17,fat:1,portion:'36g'},
      {id:'a3',name:'Mystery bar',kcal:200,protein:5,carbs:20,fat:8,portion:'1 bar'},
      {id:'a4',name:'Beans',kcal:200,protein:12,carbs:30,fat:1,portion:'100g',per100g:true},
      {id:'a5',name:'Oats',kcal:370,protein:13,carbs:60,fat:7,portion:'100g',per100g:true,fibre:9,iron:4}])"""); page.reload(); page.wait_for_timeout(1500)
    lib = lambda: {f['id']: f for f in ev("loadLibrary()")}
    # pure matcher
    m = ev("mhAfMatch(loadLibrary()[1], %s)" % json.dumps(DB['bread']))
    check('bread 36g scaled from per-100g (6.8 -> 2.4)', m.get('fill', {}).get('fibre') == 2.4, m)
    check('unweighable portion is left (portion)', ev("mhAfMatch(loadLibrary()[2], [])")['why'] == 'portion')
    check('disagreeing product rejected (beans 200kcal vs 80)', ev("mhAfMatch(loadLibrary()[3], %s)" % json.dumps(DB['beans']))['why'] == 'nomatch')
    # run
    r = ev("mhAutoFillRun(['a1','a2','a3','a4'],{quiet:true})"); L = lib()
    check('oats picks the agreeing product, not the chocolate one', L['a1'].get('fibre') == 10 and L['a1'].get('iron') == 4.5 and L['a1'].get('satFat') == 1.2, L['a1'])
    check('flagged verify with where it came from', L['a1']['autoFill']['ok'] is False and 'Porridge Oats' in L['a1']['autoFill']['from'])
    check('bread filled at its portion', L['a2'].get('fibre') == 2.4)
    check('unmatched ones untouched and reported', 'fibre' not in L['a3'] and 'fibre' not in L['a4'] and sorted(x['id'] for x in r['needs']) == ['a3', 'a4'], r)
    ev("mhAutoFillRun(['a5'],{quiet:true})"); L = lib()
    check('existing figures are never overwritten', L['a5']['fibre'] == 9 and L['a5']['iron'] == 4)
    # badge + verify + undo
    ev("switchTabById('library')"); page.wait_for_timeout(500); ev("renderLibrary()")
    check('library card shows the verify badge', ev("document.body.innerText.includes('verify: extra figures auto-filled from Porridge Oats')"))
    ev("mhAfUndo('a1')"); L = lib()
    check('undo restores exactly (no fibre, no iron)', 'fibre' not in L['a1'] and 'iron' not in L['a1'] and 'autoFill' not in L['a1'] and not L['a1'].get('fibreChecked'))
    ev("mhAfVerify('a2')"); L = lib()
    check('verify keeps the figures and drops the badge', L['a2']['fibre'] == 2.4 and L['a2']['autoFill']['ok'] is True)
    # batch undo
    ev("mhAutoFillRun(['a1'],{quiet:true})"); ev("mhAfUndoBatch(['a1'])"); check('batch undo works', 'fibre' not in lib()['a1'])
    # offline
    mode['off'] = True; r = ev("mhAutoFillRun(['a1'])"); check('offline: nothing changes, reported', r['offline'] and 'fibre' not in lib()['a1'])
    mode['off'] = False
    # audit screen
    ev("mhNutrientAudit()"); page.wait_for_timeout(300)
    check('audit shows Fill the gaps with ticks', ev("document.querySelectorAll('#mhAuditModal .mhAfTick').length") >= 2)
    ev("mhAfTickAll(false)"); check('select none', ev("document.querySelectorAll('#mhAuditModal .mhAfTick:checked').length") == 0)
    ev("mhAfTickAll(true)"); ev("document.getElementById('mhAfGo').click()"); page.wait_for_timeout(2500)
    check('button fills ticked foods', lib()['a1'].get('fibre') == 10, lib()['a1'])
    check('no page errors', not errs, errs)
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
