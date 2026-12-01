"""Persona 606 (v3.10.1569): Plan my week "Cooking for N" must take N portions off stock when the planned meal is ticked as eaten (Pete, 1 Dec 2026:
"If cooking for 4 and eating for 1, stock would be affected"). Before, ticking a planned meal took only your one plate off, never asked how many were
cooked, kept no leftovers and released the N-portion reservation. Covers: a 4-serving recipe planned for 4 takes the whole pot off and keeps 3 as
leftovers while the log stays one serving; deleting the entry gives the serving back; planned for 1 it behaves as before (only the plate); a library meal
stored with a portion only (no amount) planned for 4 takes 4 portions and for 1 takes one; everything survives a reload; the reservation is released."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    def setup(kind):
        ev("localStorage.removeItem('mh_planned_v1'); localStorage.removeItem('mh_shopping_stock_v1'); state.todayLog=[]; saveState()")
        if kind == 'recipe':
            ev("saveLibrary([])")
            ev("localStorage.setItem('mh_recipes', JSON.stringify([{id:'r1',name:'Bolognese bake',servings:4,ingredients:[{name:'Beef mince',amount:800,kcal:1600,protein:160,fat:100,carbs:0}]}]))")
        else:
            ev("localStorage.setItem('mh_recipes', '[]')")
            ev("saveLibrary([{id:'m1',name:'Steak and veg',kcal:600,protein:50,carbs:10,fat:40,portion:'300 g',isMeal:true}])")
        page.reload(); page.wait_for_timeout(1500); ev("mhShopOpen()")
        nm = 'Beef mince' if kind == 'recipe' else 'Steak and veg'
        ev("n=>mhStockTrack(n,{base:'g',pack:1200,serving:300,shop:'Asda'})", nm); k = ev("n=>mhShopKey(n)", nm)
        ev("k=>mhStockSetLevel(k,%d)" % (1000 if kind == 'recipe' else 1500), k); ev("switchTab('today')"); return k
    lv = lambda k: ev("k=>mhStockLoad().items[k].level", k)
    cooked = lambda: ev("mhStockLoad().cooked && mhStockLoad().cooked.r1 || 0")
    def plan_and_eat(people):
        ev("p=>localStorage.setItem('mh_week_opts', JSON.stringify({people:p}))", people)
        ev("window._mhWeek=mhWeekBuild(1)"); ev("mhWeekAdd()"); page.wait_for_timeout(300)
        pl = ev("mhPlanLoad()")
        if not pl: f.add('BUG', 'no planned meal was built'); return None
        if people > 1 and pl[0].get('people') != people: f.add('BUG', f'plan lost people: {pl[0].get("people")}')
        ev("id=>mhPlanEat(id)", pl[0]['id']); page.wait_for_timeout(900)
        if page.query_selector('#appPromptInput'): f.add('BUG', 'a planned meal that already says how many were cooked must not ask again'); page.click('#appModalCancel')
        return pl[0]
    # 1 recipe for 4: whole pot off (1000 - 800), 3 leftovers, log stays one serving, reservation released
    k = setup('recipe'); plan_and_eat(4)
    if lv(k) != 200: f.add('BUG', f'recipe for 4: stock {lv(k)}, expected 200 (whole pot off)')
    if cooked() != 3: f.add('BUG', f'recipe for 4: leftovers {cooked()}, expected 3')
    log = ev("state.todayLog.map(e=>Math.round(e.items.reduce((s,i)=>s+(i.kcal||0),0)))")
    if len(log) != 1: f.add('BUG', f'recipe for 4: {len(log)} log entries, expected 1')
    elif log[0] > 600: f.add('BUG', f'recipe for 4: your own log is {log[0]} kcal; it must stay one serving (about 400)')
    if ev("mhPlanLoad().length") == 0 and ev("Object.keys(mhPlanReserved()).length") != 0: f.add('BUG', 'reservation not released')
    page.reload(); page.wait_for_timeout(1500)
    if lv(k) != 200 or cooked() != 3: f.add('BUG', f'recipe for 4 after reload: {lv(k)} / {cooked()}')
    eid = ev("state.todayLog[0].id"); ev("id=>_doDeleteLogEntry(id)", eid); page.wait_for_timeout(500)
    if cooked() != 4: f.add('BUG', f'recipe for 4: deleting the entry should give the serving back (4 waiting), got {cooked()}')
    # 2 recipe for 1: old behaviour, only the plate (1000 - 200)
    k = setup('recipe'); plan_and_eat(1)
    if lv(k) != 800 or cooked() != 0: f.add('BUG', f'recipe for 1: {lv(k)} / {cooked()}, expected 800 and no leftovers')
    # 3 library meal (portion only) for 4: four portions off; undo gives all back
    k = setup('lib'); plan_and_eat(4)
    if lv(k) != 300: f.add('BUG', f'library meal for 4: stock {lv(k)}, expected 300 (4 x 300 g off 1500)')
    if len(ev("state.todayLog")) != 1: f.add('BUG', 'library meal for 4: expected one log entry')
    if not (400 < ev("Math.round(state.todayLog[0].items[0].kcal)") < 700): f.add('BUG', 'library meal for 4: your own kcal must stay one portion (about 600, never 4x)')
    eid = ev("state.todayLog[0].id"); ev("id=>_doDeleteLogEntry(id)", eid); page.wait_for_timeout(500)
    if lv(k) != 1500: f.add('BUG', f'library meal for 4: deleting the entry should give all back (1500), got {lv(k)}')
    # 4 library meal for 1: one portion
    k = setup('lib'); plan_and_eat(1)
    if lv(k) != 1200: f.add('BUG', f'library meal for 1: stock {lv(k)}, expected 1200 (300 g off 1500)')
    if errs: f.add('BUG', f'page errors {errs[:3]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
