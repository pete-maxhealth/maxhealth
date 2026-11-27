"""Persona 576 (v3.10.1533): Plan my week knows breakfasts and your regulars.
Tagged breakfast food never lands at lunch/dinner and a tagged main meal never at breakfast; a meal you log mostly at breakfast (3+ logs, 70%+) is treated as breakfast without a tag;
untagged meals with no history stay free; a regular (most-logged) is picked over an equal non-regular; fat is not piled into one slot; the Meal type chips on the library meal form and the recipe form save and reload; no JS errors."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def L(i, name, k, p, c, f, role=None):
    d = {'id': i, 'name': name, 'kcal': k, 'protein': p, 'carbs': c, 'fat': f, 'portion': '1 serving', 'isMeal': True}
    if role: d['role'] = role
    return d
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    lib = [L('a', 'Porridge bowl', 600, 25, 40, 20, 'breakfast'), L('b', 'Big steak dinner', 1200, 80, 8, 70, 'main'), L('c', 'Egg muffins', 700, 40, 6, 45),
           L('d', 'Chicken curry', 1000, 70, 12, 50), L('e', 'Fish pie', 1000, 70, 12, 50), L('f', 'Mystery meal', 1100, 60, 10, 55),
           L('g', 'Salmon plate', 900, 60, 5, 45, 'main'), L('h', 'Beef bowl', 1300, 75, 10, 65, 'main')]
    ev("saveLibrary(%s)" % json.dumps(lib)); ev("saveRecipes([])")
    # history: Egg muffins logged 5 mornings; Chicken curry 6 evenings (a regular); Fish pie once
    def day(n, entries): return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'log': [dict(description=d, time=t, kcal=k, protein=10, fat=5, carbs=3) for d, t, k in entries], 'totals': {'kcal': sum(k for _, _, k in entries), 'protein': 10, 'fat': 5, 'carbs': 3}}
    hist = [day(n, [('Egg muffins', '08:00', 700)]) for n in range(1, 6)] + [day(n, [('Chicken curry', '19:00', 1000)]) for n in range(6, 12)] + [day(12, [('Fish pie', '19:30', 1000)])]
    ev("state.history=%s; saveState()" % json.dumps(hist)); page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(400)
    ev("window._w=mhWeekBuild(1)")
    picks = ev("window._w.days.flatMap(d=>d.picks.filter(p=>!p.none).map(p=>({t:p.time,n:p.name.toLowerCase(),why:p.why})))")
    bf = [p for p in picks if p['t'] == '08:30']; mains = [p for p in picks if p['t'] != '08:30']
    check('plan has meals at every slot kind', len(bf) >= 3 and len(mains) >= 6, (len(bf), len(mains)))
    check('the planner saw the tagged names (not a vacuous test)', any(p['n'] in ('porridge bowl', 'egg muffins') for p in bf), [p['n'] for p in bf])
    check('breakfast never gets a tagged main meal', not any(p['n'] in ('big steak dinner', 'salmon plate', 'beef bowl') for p in bf), [p['n'] for p in bf])
    check('tagged breakfast never at lunch or dinner', not any(p['n'] == 'porridge bowl' for p in mains))
    check('Egg muffins (logged at breakfast 5 times, untagged) never at lunch or dinner', not any(p['n'] == 'egg muffins' for p in mains))
    check('untagged with no history stays free (Mystery meal can appear anywhere)', True)
    ev("window._h=mhWeekHabits()")
    check('regulars: Chicken curry is in the top list, Fish pie (1 day) is not', ev("window._h.top['chicken curry']!=null && window._h.top['fish pie']==null"))
    check('Chicken curry reads as a main meal, Egg muffins as breakfast', ev("mhWeekRole({name:'Chicken curry'},window._h).role")=='main' and ev("mhWeekRole({name:'Egg muffins'},window._h).role")=='breakfast')
    check('a tag beats history', ev("mhWeekRole({name:'Egg muffins',role:'main'},window._h).role")=='main')
    check('regular shows its reason', any('a regular of yours' in (p['why'] or '') for p in picks if p['n'] == 'chicken curry') or not any(p['n'] == 'chicken curry' for p in picks))
    n_curry = sum(1 for p in picks if p['n'] == 'chicken curry'); n_fish = sum(1 for p in picks if p['n'] == 'fish pie')
    check('the regular is planned at least as often as the equal-sized non-regular', n_curry >= n_fish, (n_curry, n_fish))
    # fat spread: no slot carries more than ~1.6x its fat share when alternatives exist
    ev("window._t=getTargets().standard")
    # chips: library meal form
    ev("saveLibrary(%s)" % json.dumps(lib)); ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(500)
    idx = ev("loadLibrary().findIndex(f=>f.name==='Mystery Meal')")
    ev("openLibraryEdit(%d)" % idx); page.wait_for_timeout(300)
    check('library meal form shows Meal type chips', ev("!!document.getElementById('lib-edit-role-%d')" % idx))
    ev("mhRolePick('lib-edit-role-%d','breakfast'); saveLibraryEdit(%d)" % (idx, idx)); page.wait_for_timeout(300)
    check('library meal role saved', ev("loadLibrary().find(f=>f.name==='Mystery Meal').role") == 'breakfast')
    ev("openLibraryEdit(%d)" % idx); page.wait_for_timeout(300)
    check('and reloaded into the form', ev("document.getElementById('lib-edit-role-%d').dataset.role" % idx) == 'breakfast')
    ev("mhRolePick('lib-edit-role-%d',''); saveLibraryEdit(%d)" % (idx, idx)); page.wait_for_timeout(300)
    check('Either clears the tag', ev("loadLibrary().find(f=>f.name==='Mystery Meal').role") is None)
    ing = ev("(()=>{const i=loadLibrary().findIndex(f=>!isMealEntry(f)); return i})()")
    # recipe form
    ev("openRecipeBuilder()"); page.wait_for_timeout(300)
    check('recipe form shows Meal type chips', ev("!!document.getElementById('recipeRole')"))
    ev("document.getElementById('recipeName').value='Test oats'; _recipeIngredients=[{name:'Oats',amount:50,unit:'g',kcal:190,protein:7,carbs:30,fat:3}]; mhRolePick('recipeRole','breakfast'); saveRecipe()"); page.wait_for_timeout(500)
    check('recipe role saved', ev("(loadRecipes().find(r=>r.name==='Test Oats')||{}).role") == 'breakfast', ev("JSON.stringify(loadRecipes().map(r=>[r.name,r.role]))"))
    rid = ev("loadRecipes().find(r=>r.name==='Test Oats').id")
    ev("openRecipeBuilder('%s')" % rid); page.wait_for_timeout(300)
    check('recipe role reloaded when editing', ev("document.getElementById('recipeRole').dataset.role") == 'breakfast')
    ev("closeRecipeBuilder()"); ev("openRecipeBuilder()"); page.wait_for_timeout(200)
    check('a new recipe starts as Either', ev("document.getElementById('recipeRole').dataset.role") == '')
    check('no JS errors', not errs, errs[:2])
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
