"""Persona 671 (v3.10.1675): Plan my week (a) can skip whole days and (b) puts the ingredients your cupboards do not cover on the shopping list by itself.
Pete, 8 Dec 2026: "I wanted to miss Saturday and Sunday because we're away, but the planner doesn't let me" (the last meal of a day could never be
switched off) and "nothing added itself to the basket automatically when ingredients weren't in the cupboard" (planned meals only reached the list when
you tapped From my plan). Covers: every day has an Away chip; Away empties just that day (others untouched, no kcal); Away again or tapping a meal chip
brings the day back with the meals it had; the last-meal guard still holds and points to Away; swapping days carries Away; Add plans nothing on away days
and the other days keep three meals; the shopping list gets exactly the ingredients of the meals planned (none from unplanned recipes, none from away
days); the toast says how many; Undo removes the plan AND those items but keeps anything you added by hand meanwhile; a whole week away says so and has
nothing to add; the plan and list survive a reload; adding again does not double the list."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    L = 'ABCDEFGHIJKL'
    rec = [dict(id='r%d' % i, name='Dish ' + c, servings=1, ingredients=[dict(name='Thing ' + c, amount=150, unit='g', kcal=420 + 15 * i, protein=38, fat=25, carbs=4)]) for i, c in enumerate(L)]
    import json
    ev("saveLibrary([])"); ev("localStorage.setItem('mh_recipes', %s)" % json.dumps(json.dumps(rec)))
    ev("localStorage.removeItem('mh_planned_v1'); localStorage.removeItem('mh_week_opts')")
    page.reload(); page.wait_for_timeout(1500); ev("switchTab('today')"); page.wait_for_timeout(300)
    modal = lambda: ev("document.getElementById('mhWeekModal') ? document.getElementById('mhWeekModal').innerText : ''")
    picks = lambda di: ev("window._mhWeek.days[%d].picks.filter(p=>!p.none).map(p=>p.name)" % di)
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    check('seven days built', len(ev("window._mhWeek.days")) == 7)
    check('every day has an Away chip', ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekToggleAway(\"]').length") == 7)
    base = ev("window._mhWeek.days.map(d=>d.picks.filter(p=>!p.none).map(p=>p.name))")
    check('three meals every day to begin with', all(len(b) == 3 for b in base), base)
    # --- Away empties just that day
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekToggleAway(3)\"]').click()"); page.wait_for_timeout(200)
    d3 = ev("window._mhWeek.days[3]")
    check('Away: day has no meals and no calories', d3['away'] and d3['picks'] == [] and d3['kcal'] == 0, d3)
    now = ev("window._mhWeek.days.map(d=>d.picks.filter(p=>!p.none).map(p=>p.name))")
    check('Away: other days untouched', all(now[i] == base[i] for i in range(7) if i != 3))
    check('Away chip shows pressed and the day says so', ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekToggleAway(3)\"]').getAttribute('aria-pressed')") == 'true' and 'Away: no meals planned' in modal())
    check('no meal chip is lit on an away day', ev("[...document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekTogglePeriod(3,\"]')].every(b=>b.getAttribute('aria-pressed')==='false')"))
    # --- Away again brings it back
    ev("mhWeekToggleAway(3)"); check('Away again: the day has three meals again', len(picks(3)) == 3 and not ev("!!window._mhWeek.days[3].away"), picks(3))
    # --- a meal chip on an away day brings it back with the meals it had
    ev("mhWeekTogglePeriod(3,'b')"); per0 = ev("window._mhWeek.days[3].periods"); ev("mhWeekToggleAway(3)")
    ev("mhWeekTogglePeriod(3,'l')"); check('a meal chip on an away day switches Away off and keeps the meals it had', not ev("!!window._mhWeek.days[3].away") and ev("window._mhWeek.days[3].periods") == per0 and len(picks(3)) == len(per0), (per0, picks(3)))
    ev("mhWeekTogglePeriod(3,'b')")   # breakfast back on
    check('back to three meals', len(picks(3)) == 3, picks(3))
    # --- the last-meal guard still holds, and points to Away
    ev("mhWeekTogglePeriod(2,'b'); mhWeekTogglePeriod(2,'l')"); ev("mhWeekTogglePeriod(2,'d')")
    toast = ev("document.getElementById('toast').innerText")
    check('the last meal of a day still cannot be switched off by its chip, and the message points to Away', len(picks(2)) == 1 and 'Away' in toast, toast)
    ev("mhWeekTogglePeriod(2,'b'); mhWeekTogglePeriod(2,'l')")
    # --- swapping days carries Away
    before4 = picks(3)
    ev("mhWeekToggleAway(4)"); ev("mhWeekSwapDay(3,1)")
    check('swapping an away day with the day before moves Away with it', ev("window._mhWeek.days[3].away") is True and ev("window._mhWeek.days[4].away") is not True and picks(3) == [] and len(picks(4)) == 3 and picks(4) == before4)
    ev("mhWeekToggleAway(3)")
    check('Away off again: every day has three meals', all(len(picks(i)) == 3 for i in range(7)), [len(picks(i)) for i in range(7)])
    # --- plan with Saturday and Sunday (here days 5 and 6) away
    ev("mhWeekToggleAway(5); mhWeekToggleAway(6)")
    dates = ev("window._mhWeek.days.map(d=>d.date)")
    ev("localStorage.removeItem('mh_shopping_v1')"); ev("mhShopSave({items:[]})")
    ev("mhWeekAdd()"); page.wait_for_timeout(400)
    plan = ev("mhPlanLoad()")
    check('nothing is planned on the two away days', not [p for p in plan if p['date'] in (dates[5], dates[6])], [p['date'] for p in plan])
    check('every other day has its meals', all(len([p for p in plan if p['date'] == dates[i]]) >= 3 for i in range(5)), [len([p for p in plan if p['date'] == dates[i]]) for i in range(7)])
    # --- shopping list filled by itself
    planned_dishes = {p['text'] for p in plan}; want = {'thing ' + n.split()[1].lower() for n in planned_dishes}
    items = ev("mhShopLoad().items.map(i=>i.name.toLowerCase())")
    check('the shopping list got the planned meals\' ingredients by itself', want and want <= set(items), (sorted(want - set(items)), items))
    check('...and nothing from meals that were not planned', set(items) <= want, sorted(set(items) - want))
    unplanned = {'thing ' + c.lower() for c in L} - want
    toast = ev("document.getElementById('toast').innerText")
    check('the toast says how many went on the list', 'added to your shopping list' in toast and str(len(want)) in toast, toast)
    check('the toast names some of the ingredients, not just how many', any(n.lower() in toast.lower() for n in ['thing ' + c.lower() for c in L]), toast)
    # --- adding the same week again does not double the list
    n0 = len(items); ev("mhShopRefresh(true)"); check('refreshing again changes nothing', len(ev("mhShopLoad().items")) == n0)
    # --- Undo removes the plan AND the items it added, but keeps what you added by hand meanwhile
    ev("(()=>{const s=mhShopLoad(); mhShopSetAdd(s,'Bin bags','own','',null,{nonFood:true}); mhShopSave(s)})()")
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    check('Undo removes the planned meals', len(ev("mhPlanLoad()")) == 0, len(ev("mhPlanLoad()")))
    left = ev("mhShopLoad().items.map(i=>i.name)")
    check('Undo takes the added ingredients off the list and keeps your own item', left == ['Bin bags'], left)
    # --- Undo with an untouched list restores it exactly
    ev("mhShopSave({items:[]})"); ev("mhWeekStart(); mhWeekAdd()"); page.wait_for_timeout(300)
    check('week added again, list filled', len(ev("mhShopLoad().items")) > 0)
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    check('Undo on an untouched list empties it again', len(ev("mhShopLoad().items")) == 0 and len(ev("mhPlanLoad()")) == 0)
    # --- survives a reload
    ev("mhWeekStart(); mhWeekToggleAway(0); mhWeekAdd()"); page.wait_for_timeout(300); np_, ns = len(ev("mhPlanLoad()")), len(ev("mhShopLoad().items"))
    page.reload(); page.wait_for_timeout(1500)
    check('plan and shopping list survive a reload', len(ev("mhPlanLoad()")) == np_ and len(ev("mhShopLoad().items")) == ns and ns > 0, (np_, ns))
    # --- the list says which meal each ingredient is for, and the Why panel groups them by meal
    ev("localStorage.removeItem('mh_planned_v1'); mhShopSave({items:[]})"); ev("switchTab('today')"); ev("mhWeekStart(); mhWeekAdd()"); page.wait_for_timeout(300)
    nwant = len(ev("mhShopLoad().items"))
    ev("mhShopOpen()"); page.wait_for_timeout(500)
    ev("document.querySelector('#mhShopPane .mh-aisle span[onclick]').click()"); page.wait_for_timeout(300)
    rows = ev("[...document.querySelectorAll('[data-planfor]')].map(e=>e.innerText)")
    check('each planned ingredient row says which meal it is for', nwant > 0 and len(rows) == nwant and all(r.startswith('for Dish ') for r in rows), rows)
    ev("_shopUi.whyOpen=true; mhShopRender()"); page.wait_for_timeout(300)
    why = ev("document.getElementById('mhShopWhy') ? document.getElementById('mhShopWhy').innerText : ''")
    check('Why are these on my list groups them under the meal', 'Meal plan: Dish ' in why and 'Other:' not in why, why[:200])
    ev("switchTab('today')"); page.wait_for_timeout(200)
    # --- a whole week away
    ev("localStorage.removeItem('mh_planned_v1'); mhShopSave({items:[]})"); ev("switchTab('today')"); ev("mhWeekStart()"); page.wait_for_timeout(300)
    ev("[0,1,2,3,4,5,6].forEach(i=>mhWeekToggleAway(i))"); page.wait_for_timeout(200)
    check('a whole week away says so and offers nothing to add', 'Every day is away' in modal() and not ev("!!document.getElementById('mhWeekAdd')"), modal()[:200])
    check('the Away chips are still there to bring a day back', ev("document.querySelectorAll('#mhWeekModal [onclick^=\"mhWeekToggleAway(\"]').length") == 7)
    ev("mhWeekToggleAway(2)"); check('bringing one day back offers to add it', ev("!!document.getElementById('mhWeekAdd')") and len(picks(2)) == 3)
    page.screenshot(path='/tmp/p671_away.png')
    check('no page errors', not errs, errs[:3])
print('failures', len(bad)); sys.exit(1 if bad else 0)
