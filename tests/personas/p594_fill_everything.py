"""Persona 594 (v3.10.1553): one automatic fill for categories, fibre and cupboard details, plus a catch-up for past days.
Walks: categories (database tags, calorie profile, left for you), the no-fibre rule, never overwriting, verify and Undo, the audit screen's leftovers list,
past-days catch-up (history and today, blanks only, totals, Undo), cupboard serving from the library, reload."""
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
DB = {'zzq': [prod('Zzq Sourdough Loaf', 'Bakery', 250, 8, 49, 1.5, ['en:plant-based-foods', 'en:breads'], fiber_100g=3.1)]}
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
      {id:'c1',name:'Zzq sourdough',kcal:250,protein:8,carbs:49,fat:1.5,portion:'100g',per100g:true},
      {id:'c2',name:'Zzq lump',kcal:400,protein:1,carbs:1,fat:44,portion:'1 lump'},
      {id:'c3',name:'Zzq mush',kcal:150,protein:5,carbs:20,fat:4,portion:'1 bowl'},
      {id:'c4',name:'Chicken breast',kcal:165,protein:31,carbs:0,fat:3.6,portion:'100g',per100g:true},
      {id:'c5',name:'Zzq tagged',kcal:100,protein:3,carbs:10,fat:2,portion:'1 pot',categories:['dairy']},
      {id:'c6',name:'Bread',kcal:90,protein:3.5,carbs:17,fat:1,portion:'36g',fibre:2.4},
      {id:'c7',name:'Rice',kcal:130,protein:2.7,carbs:28,fat:0.3,portion:'45g'}])""")
    page.reload(); page.wait_for_timeout(1500)
    lib = lambda: {f['id']: f for f in ev("loadLibrary()")}
    # --- categories
    check('c1 c2 c3 need a category; c4 (chicken by name) and c5 (set) do not', ev("[mhAfNeedsCat(loadLibrary()[0]),mhAfNeedsCat(loadLibrary()[1]),mhAfNeedsCat(loadLibrary()[2]),mhAfNeedsCat(loadLibrary()[3]),mhAfNeedsCat(loadLibrary()[4])]") == [True, True, True, False, False])
    check('database category tags map (breads -> bread, grain)', ev("mhAfCatsFromTags(['en:plant-based-foods','en:breads'])") == ['bread', 'grain'])
    r = ev("mhAutoFillRun(['c1','c2','c3','c4','c5'],{quiet:true})"); L = lib()
    check('c1 takes bread + grain from the matched product, flagged verify', L['c1'].get('categories') == ['bread', 'grain'] and L['c1']['autoCat']['ok'] is False and 'Zzq Sourdough Loaf' in L['c1']['autoCat']['from'], L['c1'])
    check('c1 also got its missing fibre in the same run', L['c1'].get('fibre') == 3.1, L['c1'])
    check('c2 (90% fat by calories) becomes fat from its calorie profile', L['c2'].get('categories') == ['fat'] and L['c2']['autoCat']['from'] == 'its calorie profile', L['c2'])
    check('c3 cannot be placed: left alone and reported', 'categories' not in L['c3'] and any(x['id'] == 'c3' for x in r['needs']), r)
    check('c5 keeps the category you set', L['c5']['categories'] == ['dairy'] and 'autoCat' not in L['c5'])
    # --- no-fibre rule
    check('chicken (meat) records fibre 0 by rule, flagged, no network needed', L['c4'].get('fibre') == 0 and L['c4'].get('fibreChecked') is True and 'category rule' in L['c4']['autoFill']['from'], L['c4'])
    check('a food that is not meat/fish/dairy/fat/herbs gets no fibre zero (c3)', 'fibre' not in L['c3'])
    check('existing fibre never overwritten (Bread 2.4)', ev("mhAutoFillRun(['c6'],{quiet:true})") is not None and lib()['c6']['fibre'] == 2.4)
    # --- badge, verify, undo
    ev("switchTabById('library')"); page.wait_for_timeout(500); ev("renderLibrary()")
    check('library card says the category was set and by what', ev("document.body.innerText.includes('category set from Zzq Sourdough Loaf')"))
    ev("mhAfUndo('c1')"); L = lib()
    check('undo removes the category and the figure together', 'categories' not in L['c1'] and 'fibre' not in L['c1'] and 'autoCat' not in L['c1'] and 'autoFill' not in L['c1'], L['c1'])
    ev("mhAfUndo('c4')"); check('undo of the rule restores no fibre', 'fibre' not in lib()['c4'] and not lib()['c4'].get('fibreChecked'))
    ev("mhAutoFillRun(['c1','c2','c4'],{quiet:true})"); ev("mhAfVerify('c2')"); L = lib()
    check('verify keeps the category and drops the badge', L['c2']['categories'] == ['fat'] and L['c2']['autoCat']['ok'] is True)
    # --- Auto-Categorize button: automatic first, only leftovers in the queue
    ev("saveLibrary(loadLibrary().map(f => f.id==='c1' ? {id:f.id,name:f.name,kcal:f.kcal,protein:f.protein,carbs:f.carbs,fat:f.fat,portion:f.portion,per100g:true} : f))")
    ev("autoCategorizeLibrary()"); page.wait_for_timeout(2500)
    check('Auto-Categorize fills c1 itself', lib()['c1'].get('categories') == ['bread', 'grain'])
    check('only the food it cannot place is queued (c3)', ev("(window._pendingCategoryReview||[]).map(f=>f.id)") == ['c3'] and 'zzq mush' in ev("(document.getElementById('categoryReviewModal')?.innerText||'').toLowerCase()"))
    ev("document.getElementById('categoryReviewModal')?.remove(); window._pendingCategoryReview=[]")
    # --- audit screen
    ev("mhNutrientAudit()"); page.wait_for_timeout(300); t = ev("document.getElementById('mhAuditModal').innerText")
    check('audit has the Past days card and no manual no-fibre button', 'Past days' in t and 'Mark these' not in t)
    check('audit heading is now Left for you (not the old long fibre list)', 'Foods with no fibre figure' not in t)
    ev("document.getElementById('mhAuditModal').remove()")
    # --- past days catch-up
    ev("""state.history = [
      {date:'2026-11-20', mode:'standard', totals:{kcal:0,protein:0,carbs:0,fat:0,fibre:0}, log:[
        {id:111, time:'08:00', description:'Bread', kcal:180, protein:7, carbs:34, fat:2, fibre:0, items:[{name:'Bread', kcal:180, protein:7, carbs:34, fat:2}]},
        {id:112, time:'12:00', description:'Bread kept', kcal:90, protein:3.5, carbs:17, fat:1, fibre:1.1, items:[{name:'Bread', kcal:90, protein:3.5, carbs:17, fat:1, fibre:1.1}]},
        {id:113, time:'18:00', description:'Bread odd', kcal:90, protein:3.5, carbs:60, fat:1, fibre:0, items:[{name:'Bread', kcal:90, protein:3.5, carbs:60, fat:1}]}]}];
      state.todayLog = [{id:221, time:'09:00', description:'Bread', kcal:90, protein:3.5, carbs:17, fat:1, items:[{name:'Bread', kcal:90, protein:3.5, carbs:17, fat:1}]}]; saveState()""")
    plan = ev("mhAfHistPlan().map(p => [p.e.id, p.fill])")
    check('plan: 2 items (double bread in history, one in today); kept-figure and disagreeing items are skipped', sorted(x[0] for x in plan) == [111, 221], plan)
    check('scaled by quantity (2 x 2.4 = 4.8, 1 x = 2.4)', {x[0]: x[1].get('fibre') for x in plan} == {111: 4.8, 221: 2.4}, plan)
    ev("mhAfHistRun()"); page.wait_for_timeout(300)
    d = ev("state.history[0]"); e0 = d['log'][0]
    check('history item filled, entry fibre and day total follow', e0['items'][0]['fibre'] == 4.8 and e0['fibre'] == 4.8 and d['totals']['fibre'] == 5.9, [e0, d['totals']])
    check('a figure already there is untouched', d['log'][1]['items'][0]['fibre'] == 1.1 and d['log'][1]['fibre'] == 1.1)
    check('an item whose figures disagree is untouched', 'fibre' not in d['log'][2]['items'][0])
    check('today filled too', ev("state.todayLog[0].items[0].fibre") == 2.4)
    check('running it again changes nothing', ev("mhAfHistPlan().length") == 0)
    page.reload(); page.wait_for_timeout(1200)
    check('survives a reload', ev("state.history[0].log[0].items[0].fibre") == 4.8 and ev("state.todayLog[0].items[0].fibre") == 2.4)
    ev("mhAfHistUndo()"); d = ev("state.history[0]")
    check('Undo puts every item and total back', 'fibre' not in d['log'][0]['items'][0] and d['log'][0]['fibre'] == 0 and d['totals']['fibre'] == 1.1 and 'fibre' not in ev("state.todayLog[0].items[0]"), d)
    # --- cupboards: serving from the library, reorder optional
    ev("""localStorage.setItem(MH_STOCK_KEY, JSON.stringify({enabled:true, ledger:[], imports:[], items:{
      rice:{key:'rice',name:'Rice',base:'g',level:500,reorder:null,serving:null},
      oil:{key:'oil',name:'Oil',base:'ml',level:null,reorder:null,serving:null}}}))""")
    n = ev("mhStockAutoServing()"); it = ev("mhStockLoad().items")
    check('Rice takes its 45 g serving from the library portion', n == 1 and it['rice']['serving'] == 45, it)
    check('Oil (no library food) is left alone', not it['oil'].get('serving'))
    check('gaps: no reorder nag, no serving gap once filled', ev("mhStockGaps(mhStockLoad().items.rice)") == [] and ev("mhStockGaps(mhStockLoad().items.oil)") == ['how much you have', 'one serving'])
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
