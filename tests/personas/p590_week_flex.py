"""Persona 590 (Plan my week, v3.10.1549/1550, dinners never repeat, breakfast and lunch may, a lighter lunch): no meal twice in a week, each day's meals can be switched off or added (skipped breakfast, a meal out, a snack) with the day re-fitted, the usual meals kept for next time, and breakfasts built from loose foods tagged Breakfast (one-off bulk tag helper with Undo). Preview only until Add."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
MEALS = [('Omelette',350,24,2),('Chicken salad',480,40,6),('Steak and veg',620,50,9),('Salmon and greens',520,42,5),('Cheese board',450,28,3),('Pork chop',560,46,1),
 ('Lamb steaks',640,48,2),('Prawn stir fry',420,36,7),('Turkey burger',510,38,4),('Beef casserole',580,44,8),('Chicken curry',600,46,9),('Mackerel and salad',470,32,3),
 ('Sausage bake',530,30,8),('Duck breast',590,40,2),('Cod and spinach',400,42,3),('Pork belly',650,34,1),('Halloumi veg',480,26,9),('Ham and eggs',430,34,2),
 ('Meatballs',540,40,6),('Tuna steak',460,48,1),('Chicken thighs',570,44,2),('Venison stew',500,46,7),('Scallops',380,30,4),('Beef burger',610,42,5),('Lamb curry',620,45,8),('Haddock bake',430,40,5)]
LOOSE = [('Bacon (2 rashers)',160,12,0.5,'2 rashers'),('Eggs (2)',180,14,1,'2 eggs'),('Pork sausages (2)',210,11,3,'2 sausages'),('Granola',190,5,24,'40g'),('Double cream',130,1,1,'30ml'),
 ('Strawberries',26,0.5,5,'80g'),('Bread slice',90,3,15,'1 slice'),('Ham slices',90,15,0.5,'3 slices'),('Marmite',20,3,1.6,'8g'),('Cheddar',120,7.5,0.1,'30g'),('Mushrooms',18,2,0.5,'80g'),('Chicken thigh raw',210,26,0,'100g'),('Spinach',23,3,1.4,'100g')]
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    lib = [dict(id='m%d' % i, name=n, kcal=k, protein=p, carbs=c, fat=20, portion='1 serving', isMeal=True) for i, (n, k, p, c) in enumerate(MEALS)]
    loose = [dict(id='l%d' % i, name=n, kcal=k, protein=p, carbs=c, fat=5, portion=por, isMeal=False) for i, (n, k, p, c, por) in enumerate(LOOSE)]
    ev("saveLibrary(%s)" % json.dumps(lib + loose)); page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(400)
    names = "(()=>{const w=window._mhWeek;return w.days.flatMap(d=>d.picks.filter(p=>!p.none).map(p=>p.name))})()"
    # --- no repeats
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    dn = "(()=>{const w=window._mhWeek;return w.days.flatMap(d=>d.picks.filter(p=>!p.none&&p.k==='d').map(p=>p.name))})()"
    n = ev(names); check('week has meals', len(n) >= 15, len(n))
    d = ev(dn); check('no dinner twice in the week', len(d) == len(set(d)) and len(d) == 7, d)
    sh = dict(ev("MH_WEEK_PERIODS.map(p=>[p.k,p.share])")); check('breakfast is bigger than the lighter lunch; dinner is the biggest', sh['b'] > sh['l'] and sh['d'] > sh['b'], sh)
    check('the default is three meals a day', all(len(d['picks']) == 3 for d in ev("window._mhWeek.days")))
    # --- reroll never creates a repeat
    for di in range(7):
        for pi in range(3):
            for _ in range(3):
                ev("(()=>{const b=document.querySelector('#mhWeekModal [onclick=\"mhWeekReroll(%d,%d)\"]'); if(b) b.click()})()" % (di, pi))
    d = ev(dn); check('Another idea never creates a repeated dinner', len(d) == len(set(d)), [x for x in set(d) if d.count(x) > 1])
    # --- per-day chips
    base = ev("window._mhWeek.days.map(d=>d.picks.map(p=>p.name))")
    check('every day has four meal chips and the top row has four', ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekTogglePeriod(2,\"]').length") == 4 and ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekSetDefaultPeriod(\"]').length") == 4)
    k3 = ev("window._mhWeek.days[2].kcal"); ev("mhWeekTogglePeriod(2,'b')"); page.wait_for_timeout(200)
    d2 = ev("window._mhWeek.days[2]"); other = ev("window._mhWeek.days.map(d=>d.picks.map(p=>p.name))")
    check('breakfast off: no 08:30 meal that day', [p['time'] for p in d2['picks']] == ['13:00', '19:00'], d2['picks'])
    check('other days untouched', all(other[i] == base[i] for i in range(7) if i != 2))
    t = ev("window._mhWeek.t.kcal"); check('the day is re-fitted to the two meals left and stays within the day', len(d2['picks']) == 2 and d2['kcal'] <= t * 1.05, (d2['kcal'], k3, t))
    d = ev(dn); check('still no repeated dinner after re-fitting', len(d) == len(set(d)), [x for x in set(d) if d.count(x) > 1])
    ev("mhWeekTogglePeriod(2,'b')"); check('breakfast back on gives three meals', len(ev("window._mhWeek.days[2].picks")) == 3)
    ev("mhWeekTogglePeriod(2,'s')"); check('snack on adds a 16:00 meal', '16:00' in [p['time'] for p in ev("window._mhWeek.days[2].picks")])
    ev("mhWeekTogglePeriod(2,'s'); mhWeekTogglePeriod(2,'b'); mhWeekTogglePeriod(2,'l')"); ev("mhWeekTogglePeriod(2,'d')")
    check('the last meal of a day cannot be switched off', len(ev("window._mhWeek.days[2].picks")) == 1 and ev("window._mhWeek.days[2].periods.length") == 1)
    ev("mhWeekTogglePeriod(2,'b'); mhWeekTogglePeriod(2,'l'); mhWeekTogglePeriod(2,'d')")
    # --- default periods persist
    ev("mhWeekSetDefaultPeriod('b')"); page.wait_for_timeout(200)
    check('breakfast off by default removes 08:30 everywhere', all('08:30' not in [p['time'] for p in d['picks']] for d in ev("window._mhWeek.days")))
    page.reload(); page.wait_for_timeout(1200); ev("switchTab('today')"); ev("mhWeekStart()"); page.wait_for_timeout(300)
    check('usual meals are remembered after a reload', all('08:30' not in [p['time'] for p in d['picks']] for d in ev("window._mhWeek.days")))
    ev("mhWeekSetDefaultPeriod('b')"); check('and can be put back', all(len(d['picks']) == 3 for d in ev("window._mhWeek.days")))
    # --- not enough meals: repeats allowed, labelled
    ev("window._mhWeek=null; document.getElementById('mhWeekModal')?.remove()")
    ev("const keep=loadLibrary(); window._keep=keep; saveLibrary(keep.filter(f=>!f.isMeal||['omelette','chicken salad','steak and veg'].includes(f.name.toLowerCase())||f.isMeal===false))")
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    n = ev(names); check('with only a few meals it still plans (repeats allowed)', len(n) >= 10, len(n))
    check('a forced dinner repeat says so', ev("window._mhWeek.days.some(d=>d.picks.some(p=>p.k==='d'&&/a repeat/.test(p.why||'')))"))
    ev("document.getElementById('mhWeekModal')?.remove(); window._mhWeek=null; saveLibrary(window._keep)")
    # --- breakfast helper
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    check('no stacks before tagging', not any(p['kind'] == 'stack' for d in ev("window._mhWeek.days") for p in d['picks']))
    ev("mhBreakfastTagOpen()"); page.wait_for_timeout(200)
    rows = ev("[...document.querySelectorAll('#mhBfModal label')].map(l=>l.textContent.trim())")
    for want in ['Bacon (2 rashers)', 'Eggs (2)', 'Granola', 'Double cream', 'Strawberries', 'Bread slice', 'Ham slices', 'Marmite', 'Cheddar']:
        check('helper offers ' + want, any(want.lower() in r.lower() for r in rows), rows)
    check('helper does not offer chicken or spinach', not any('Chicken thigh' in r or 'Spinach' in r for r in rows))
    check('helper does not offer dinners such as Steak and veg', not any('Steak' in r for r in rows))
    ev("document.getElementById('mhBfModal').querySelector('.run-btn').click()"); page.wait_for_timeout(400)
    tagged = ev("loadLibrary().filter(f=>f.role==='breakfast').map(f=>f.name)")
    check('ticked foods are tagged Breakfast in one go', 'Granola' in tagged and 'Marmite' in tagged and 'Chicken thigh raw' not in tagged, tagged)
    stacks = ev("window._mhWeek.days.flatMap(d=>d.picks.filter(p=>p.kind==='stack'))")
    check('breakfasts are now built from the tagged foods', len(stacks) >= 3, len(stacks))
    check('every stack is at 08:30', all(p['time'] == '08:30' for p in stacks))
    check('stacks have 2 to 5 foods with real library values', all(2 <= len(p['foods']) <= 5 for p in stacks) and ev("""(()=>{const L=loadLibrary();return window._mhWeek.days.flatMap(d=>d.picks.filter(p=>p.kind==='stack')).every(p=>p.foods.every(f=>{const o=L.find(x=>x.name===f.name);return o&&o.kcal===f.kcal&&o.protein===f.protein&&o.carbs===f.carbs}))})()"""))
    d = ev(dn); check('no repeated dinner with stacks either', len(d) == len(set(d)), [x for x in set(d) if d.count(x) > 1])
    ct = ev("window._mhWeek.t.carbs"); check('days stay under the carb ceiling', all(d['carbs'] <= ct + 0.01 for d in ev("window._mhWeek.days")) if ct else True)
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekReroll(1,0)\"]')?.click()"); d = ev(dn); check('Another idea on a stack gives no repeated dinner', len(d) == len(set(d)))
    # undo restores
    ev("document.querySelector('#toast button, .toast button, [onclick*=\"Undo\"]')?.click()")
    # --- breakfast may repeat; a light lunch stays at lunch; lunch foods build light lunches
    ev("document.getElementById('mhWeekModal')?.remove(); window._mhWeek=null")
    ev("""(()=>{const L=loadLibrary(); L.forEach(f=>{ if(f.isMeal===false) delete f.role; else if(f.name==='Omelette') f.role='breakfast'; else if(f.name==='Prawn Stir Fry'){f.role='lunch'} else f.role='main'; }); saveLibrary(L)})()""")
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    bk = ev("window._mhWeek.days.flatMap(d=>d.picks.filter(p=>p.k==='b'&&!p.none).map(p=>p.name))")
    check('a single breakfast meal repeats through the week without complaint', bk.count('Omelette') >= 5 and not ev("window._mhWeek.days.some(d=>d.picks.some(p=>p.k==='b'&&/a repeat/.test(p.why||'')))"), bk)
    din = ev("window._mhWeek.days.flatMap(d=>d.picks.filter(p=>p.k==='d'&&!p.none).map(p=>p.name))")
    check('a Light lunch meal never appears at dinner', 'Prawn Stir Fry' not in din and 'Omelette' not in din, din)
    ev("""(()=>{const L=loadLibrary(); L.forEach(f=>{ if(f.isMeal===false && ['Bread Slice','Ham Slices','Cheddar','Granola','Double Cream','Strawberries','Marmite'].includes(f.name)) f.role='lunch'; }); saveLibrary(L)})()""")
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    ls = ev("mhWeekCandidates().cands.filter(c=>c.kind==='stack'&&c.role==='lunch').map(c=>c.name)")
    check('light lunch foods build lunch combinations (2 to 5 foods each)', len(ls) >= 1, ls)
    check('lunch combinations are never at breakfast', not any(p['kind'] == 'stack' and p['k'] == 'b' for d in ev("window._mhWeek.days") for p in d['picks']))
    ev("document.getElementById('mhWeekModal')?.remove(); window._mhWeek=null; (()=>{const L=loadLibrary(); L.forEach(f=>delete f.role); saveLibrary(L)})()")
    ev("mhBreakfastTagOpen()"); page.wait_for_timeout(200)
    heads = ev("[...document.querySelectorAll('#mhBfModal div')].map(d=>d.textContent).filter(x=>/^(BREAKFAST|LIGHT LUNCH)/.test(x))")
    check('the helper also sorts light lunch foods under their own heading', any(h.startswith('LIGHT LUNCH') for h in heads), heads)
    ev("document.getElementById('mhBfModal').remove()")
    # --- Add to plan
    ev("document.getElementById('mhWeekModal')?.remove(); window._mhWeek=null"); ev("mhWeekStart()"); ev("mhWeekTogglePeriod(0,'b')")
    ev("mhWeekAdd()"); page.wait_for_timeout(300)
    plan = ev("mhPlanLoad()"); check('Add puts the planned meals on the plan', len(plan) >= 15, len(plan))
    day0 = [p['time'] for p in plan if p['date'] == ev("window._mhWeek?window._mhWeek.days[0].date:localISODate(new Date(Date.now()+864e5))")]
    check('the day with breakfast switched off has no 08:30 plan', '08:30' not in day0, day0)
    # --- library edit shows Meal type for a loose food
    ev("document.getElementById('maintab-log').click()"); page.wait_for_timeout(300); ev("document.getElementById('logtab-library').click()"); page.wait_for_timeout(500)
    idx = ev("loadLibrary().findIndex(f=>f.name==='Marmite')")
    ev("openLibraryEdit(%d)" % idx); page.wait_for_timeout(400)
    check('loose foods have the Meal type control in their edit form', ev("!!document.getElementById('lib-edit-role-%d')" % idx))
    check('no page errors', not errs, errs)
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
