"""Persona 844 (v3.10.1957, Pete: better swaps on planned meals too): a planned meal offers like-for-like swaps for the goal, changes only that planned meal, updates the day, can be undone, and the saved recipe is untouched."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("""state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none';
      localStorage.setItem(LIBRARY_KEY, JSON.stringify([
        {id:'manual_1',name:'Double cream',portion:'100g',kcal:467,protein:1.6,fat:50,carbs:1.6},
        {id:'manual_2',name:'Single cream',portion:'100g',kcal:193,protein:3.3,fat:19,carbs:2.2}]));
      saveRecipes([{id:'r1',name:'Creamy sauce',servings:1,role:'main',ingredients:[{name:'Double cream',amount:100,kcal:467,protein:1.6,fat:50,carbs:1.6}]}]);
      localStorage.setItem('mh_week_opts', JSON.stringify({source:'list'})); 0""")
    ev("""window._mhWeek={cands:1,stock:false,t:{kcal:2000,protein:100,carbs:130},left0:{},days:[{date:localISODate(new Date(Date.now()+864e5)),skipped:false,periods:['d'],kcal:467,protein:2,carbs:1.6,
      picks:[{time:'19:00',k:'d',name:'Creamy sauce',kind:'recipe',foods:[{name:'Double cream',amount:'100g',kcal:467,protein:1.6,fat:50,carbs:1.6}],needs:[],kcal:467,protein:2,carbs:1.6,why:''}]}]}; mhWeekDraw(true); 0""")
    page.wait_for_timeout(500)
    btn = page.locator('.mh-week-better')
    if btn.count() != 1: f.add('BUG', f'no Better swaps button on the planned meal ({btn.count()})')
    else:
        btn.click(); page.wait_for_timeout(400)
        page.locator('#mhBetterModal [data-goal="fat"]').click(); page.wait_for_timeout(300)
        rows = ev("[...document.querySelectorAll('.mh-better-row')].map(r=>r.innerText)")
        if len(rows) != 1 or 'Single cream' not in rows[0] or '-31g F' not in rows[0]: f.add('BUG', f'wrong offer {rows}')
        page.locator('.mh-better-row button').click(); page.wait_for_timeout(600)
        got = ev("(()=>{const p=window._mhWeek.days[0].picks[0]; return [p.foods[0].name, p.kcal, window._mhWeek.days[0].kcal, loadRecipes()[0].ingredients[0].name.toLowerCase()]})()")
        if got != ['Single cream', 193, 193, 'double cream']: f.add('BUG', f'swap wrong {got}')
        if not ev("document.getElementById('mhWeekModal').innerText.includes('Single cream for Double cream')"): f.add('BUG', 'the plan does not say what changed')
        u = page.get_by_text('Undo', exact=True)
        if not u.count(): f.add('BUG', 'no Undo')
        else:
            u.first.click(); page.wait_for_timeout(500)
            if ev("window._mhWeek.days[0].picks[0].foods[0].name") != 'Double cream': f.add('BUG', 'Undo did not restore')
    ev("localStorage.removeItem('mh_week_opts'); const t=performance.now(); mhWeekClose(); startDemoMode('doris'); 0"); page.wait_for_timeout(2500)
    ms = ev("(()=>{const t=performance.now(); mhWeekStart(); return Math.round(performance.now()-t)})()")
    ms2 = ev("(()=>{const w=window._mhWeek; let di=0, pi=w.days[0].picks.findIndex(p=>p.alts&&p.alts.length>1); const t=performance.now(); if(pi>=0) mhWeekReroll(di,pi); return Math.round(performance.now()-t)})()")
    print('open week ms', ms, '| another idea ms', ms2)
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
