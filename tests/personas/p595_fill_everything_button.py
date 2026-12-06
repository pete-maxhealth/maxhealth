"""Persona 595 (v3.10.1555): one Fill everything button: library first, then logged days, then planned meals; one Undo; planned meals caught up like logged ones."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
def prod(name, brand, kcal, p, c, f, tags=None, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n)
    return {'product_name': name, 'brands': brand, 'nutriments': d, 'categories_tags': tags or []}
DB = {'zzq': [prod('Zzq Sourdough Loaf', 'Bakery', 250, 8, 49, 1.5, ['en:breads'], fiber_100g=3.1)]}
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    def off(r):
        q = r.request.url.split('search_terms=')[1].split('&')[0]
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q.split('%20')[0].lower(), [])}))
    page.route(re.compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'c1',name:'Zzq sourdough',kcal:250,protein:8,carbs:49,fat:1.5,portion:'100g',per100g:true,categories:['bread']},
      {id:'c4',name:'Chicken breast',kcal:165,protein:31,carbs:0,fat:3.6,portion:'100g',per100g:true},
      {id:'c6',name:'Bread',kcal:90,protein:3.5,carbs:17,fat:1,portion:'36g',fibre:2.4,iron:0.6}])""")
    ev("""state.history = [{date:'2026-11-20', mode:'standard', totals:{kcal:0,protein:0,carbs:0,fat:0,fibre:0}, log:[
        {id:111, time:'08:00', description:'Zzq sourdough', kcal:500, protein:16, carbs:98, fat:3, fibre:0, items:[{name:'Zzq sourdough', kcal:500, protein:16, carbs:98, fat:3}]}]}]; saveState()""")
    ev("""mhPlanSave([
      {id:'pp1', date:localISODate(new Date(Date.now()+864e5)), time:'12:00', text:'Bread', createdAt:1, foods:[{name:'Bread', kcal:180, protein:7, carbs:34, fat:2}]},
      {id:'pp2', date:localISODate(new Date(Date.now()+2*864e5)), time:'12:00', text:'Bread odd', createdAt:2, foods:[{name:'Bread', kcal:90, protein:3.5, carbs:60, fat:1}]},
      {id:'pp3', date:localISODate(new Date(Date.now()+3*864e5)), time:'12:00', text:'Kept', createdAt:3, foods:[{name:'Bread', kcal:90, protein:3.5, carbs:17, fat:1, fibre:1.1}]}])""")
    page.reload(); page.wait_for_timeout(1500)
    lib = lambda: {f['id']: f for f in ev("loadLibrary()")}
    plan = lambda: {p['id']: p for p in ev("mhPlanLoad()")}
    # --- planned plan: only the one that agrees and has a blank
    pl = ev("mhAfPlanPlan().map(x => [x.p.id, x.fill])")
    d_ = {x[0]: x[1] for x in pl}
    check('planned plan: pp1 gets fibre 4.8 + iron 1.2 (double bread); pp3 keeps its fibre and only gets blank iron 0.6; disagreeing pp2 skipped', sorted(d_) == ['pp1', 'pp3'] and d_['pp1'] == {'fibre': 4.8, 'iron': 1.2} and d_['pp3'] == {'iron': 0.6}, pl)
    # --- before: library food c1 has no fibre, so history cannot fill yet
    check('history cannot fill before the library is filled (Zzq has no fibre yet)', ev("mhAfHistPlan().length") == 0)
    # --- audit card
    ev("mhNutrientAudit()"); page.wait_for_timeout(300); t = ev("document.getElementById('mhAuditModal').innerText")
    check('audit shows the Fill everything card with the three counts', 'Fill everything' in t and 'Library foods: 3' in t and 'Logged items: 0' in t and 'Planned items: 2' in t, t[:400])
    # --- run it
    ev("mhAfEverything()"); page.wait_for_timeout(4000)
    L = lib(); P = plan(); d = ev("state.history[0]")
    check('library step: Zzq took fibre 3.1 from the product, chicken got fibre 0 by rule', L['c1'].get('fibre') == 3.1 and L['c4'].get('fibre') == 0, [L['c1'], L['c4']])
    check('logged step ran AFTER the library: history item scaled (500/250 = 2 x 3.1 = 6.2), entry and day totals follow', d['log'][0]['items'][0].get('fibre') == 6.2 and d['log'][0]['fibre'] == 6.2 and d['totals']['fibre'] == 6.2, d)
    check('planned step: pp1 filled, pp2 untouched, pp3 fibre kept', P['pp1']['foods'][0].get('fibre') == 4.8 and P['pp1']['foods'][0].get('iron') == 1.2 and 'fibre' not in P['pp2']['foods'][0] and P['pp3']['foods'][0]['fibre'] == 1.1 and P['pp3']['foods'][0]['iron'] == 0.6, P)
    check('protein, fat, carbs and kcal never touched on planned items', all(P['pp1']['foods'][0][k] == v for k, v in {'kcal': 180, 'protein': 7, 'carbs': 34, 'fat': 2}.items()))
    check('running it again changes nothing', ev("mhAfHistPlan().length") == 0 and ev("mhAfPlanPlan().length") == 0)
    page.reload(); page.wait_for_timeout(1200)
    check('survives a reload', plan()['pp1']['foods'][0].get('fibre') == 4.8 and ev("state.history[0].log[0].items[0].fibre") == 6.2 and lib()['c1'].get('fibre') == 3.1)
    # --- one undo for all three
    ev("mhAfEverythingUndo()"); page.wait_for_timeout(500)
    L = lib(); P = plan(); d = ev("state.history[0]")
    check('undo puts library back (Zzq no fibre, chicken no rule)', 'fibre' not in L['c1'] and 'fibre' not in L['c4'] and not L['c4'].get('fibreChecked'), [L['c1'], L['c4']])
    check('undo puts logged day back', 'fibre' not in d['log'][0]['items'][0] and d['log'][0]['fibre'] == 0 and d['totals']['fibre'] == 0, d)
    check('undo puts planned meal back', 'fibre' not in P['pp1']['foods'][0] and 'iron' not in P['pp1']['foods'][0] and P['pp3']['foods'][0]['fibre'] == 1.1 and 'iron' not in P['pp3']['foods'][0], P)
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
