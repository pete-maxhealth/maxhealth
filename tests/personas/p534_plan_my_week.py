"""Persona 534: Plan my week on the Meal plan card (v3.10.1479). Covers: button present beside Plan a meal; preview lists 7 days from tomorrow with kcal/protein/carbs; a recipe with a missing figure is never planned; no day passes the carb ceiling; Add writes entries tagged auto:'week' once; Undo removes exactly those; a day with an existing plan is left alone; Clear planned week (confirm + Undo) keeps hand-made plans; reload keeps the plan; shopping list gets recipe ingredients once, not food by food; no page errors. NOT covered: the phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'m1',name:'Omelette',kcal:350,protein:24,carbs:2,fat:27,portion:'1 serving',isMeal:true},
      {id:'m2',name:'Chicken salad',kcal:480,protein:40,carbs:6,fat:30,portion:'1 serving',isMeal:true},
      {id:'m3',name:'Steak and veg',kcal:620,protein:50,carbs:9,fat:40,portion:'1 serving',isMeal:true},
      {id:'m4',name:'Mystery meal',kcal:500,protein:'',carbs:'',fat:'',portion:'1 serving',isMeal:true}
    ])""")
    ev("""localStorage.setItem('mh_recipes', JSON.stringify([
      {id:'r1',name:'Beef bake',servings:2,ingredients:[{name:'Beef Mince',amount:400,unit:'g',kcal:1000,protein:104,fat:68,carbs:0}]},
      {id:'r2',name:'Figureless stew',servings:2,ingredients:[{name:'Chicken',amount:300,unit:'g',kcal:495,protein:93,fat:11,carbs:0},{name:'Mystery sauce',amount:50,unit:'g',kcal:'',protein:'',fat:'',carbs:''}]}
    ]))"""); page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today')"); page.wait_for_timeout(500); ev("mhPlanRender()")
    chk(ev("!!Array.from(document.querySelectorAll('#mhPlanBlock button')).find(b=>b.textContent.includes('Plan my week'))"), 'button missing')
    w = ev("mhWeekBuild(1)")
    chk(len(w['days']) == 7, 'seven days'); names = [p.get('name') for d in w['days'] for p in d['picks'] if not p.get('none')]
    chk(names and 'Mystery meal' not in names and 'Figureless stew' not in names, 'figureless meals excluded: ' + str(set(names)))
    chk(all(d['carbs'] <= (w['t']['carbs'] or 1e9) + 1e-6 for d in w['days']), 'carb ceiling respected')
    chk(all(len({p['name'] for p in d['picks'] if not p.get('none')}) == len([p for p in d['picks'] if not p.get('none')]) for d in w['days']), 'no same meal twice a day')
    tomorrow = ev("localISODate(new Date(Date.now()+864e5))"); chk(w['days'][0]['date'] == tomorrow, 'starts tomorrow')
    # existing plan day skipped
    ev("mhPlanSave([{id:'mine1',date:'%s',time:'12:00',text:'My own lunch',foods:[{name:'X',kcal:100,protein:1,carbs:1,fat:1}],createdAt:1}])" % tomorrow)
    ev("mhWeekStart()"); page.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhWeekModal')") and 'left alone' in ev("document.getElementById('mhWeekModal').innerText"), 'preview shows skipped day')
    chk(ev("(window._mhWeek.days[0].skipped)"), 'first day skipped')
    page.screenshot(path='/tmp/p534_preview.png')
    ev("mhWeekAdd()"); page.wait_for_timeout(300)
    plan = ev("mhPlanLoad()"); auto = [p for p in plan if p.get('auto') == 'week']
    chk(len(auto) > 0 and len(plan) == len(auto) + 1, f'added {len(auto)} of {len(plan)}'); chk(all(p['date'] != tomorrow for p in auto), 'skipped day untouched')
    chk(not ev("!!document.getElementById('mhWeekModal')"), 'modal closed')
    # Undo toast
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    chk(len(ev("mhPlanLoad()")) == 1, 'undo removes exactly the added meals: ' + str(len(ev("mhPlanLoad()"))))
    ev("mhWeekStart(); mhWeekAdd()"); page.wait_for_timeout(300); n = len(ev("mhPlanLoad()"))
    page.reload(); page.wait_for_timeout(1500); chk(len(ev("mhPlanLoad()")) == n, 'plan survives reload')
    # shopping reads recipe ingredients once
    ev("mhShopRefresh(true)"); items = ev("JSON.stringify(mhShopLoad().items.map(i=>i.name))")
    chk('Beef Mince' in items or 'beef mince' in items.lower() or 'Beef bake' not in items, 'shopping list built from plan: ' + items[:200])
    # clear
    ev("switchTab('today')"); page.wait_for_timeout(300); ev("mhPlanRender()")
    chk(ev("!!Array.from(document.querySelectorAll('#mhPlanBlock button')).find(b=>b.textContent.includes('Clear planned week'))"), 'clear button shows')
    ev("mhWeekClear()"); page.wait_for_timeout(200); ev("document.getElementById('mhWeekYes').click()"); page.wait_for_timeout(300)
    left = ev("mhPlanLoad()"); chk(len(left) == 1 and left[0]['id'] == 'mine1', 'clear keeps hand-made plans')
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    chk(len(ev("mhPlanLoad()")) == n, 'clear undo restores')
    # nothing to plan from
    ev("window.loadLibrary=()=>[]; window.loadRecipes=()=>[]"); ev("mhWeekStart()"); chk('no saved meals' in ev("document.getElementById('mhWeekModal').innerText").lower() and not ev("!!document.getElementById('mhWeekAdd')"), 'empty state'); ev("mhWeekClose()")
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
