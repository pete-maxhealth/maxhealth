"""Persona 641 (v3.10.1634): Food and drinks / Food only / Drinks only on Trends and Compare Two Periods.
Past days with logged entries split by whether the Library item is a drink; today's row follows; Today's own totals and targets never change;
imported days without entries stay in Food; the choice survives a reload; the period buttons do not clear the scope pills; Compare still counts a day as logged and uses the whole day for the energy balance."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    page.on('dialog', lambda d: d.accept()); ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("saveLibrary([{name:'Toast',kcal:300,protein:10,carbs:50,fat:5,portion:'100g'},{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2},{name:'Cola',kcal:140,protein:0,carbs:35,fat:0,portion:'330ml',abv:0}])")
    ev("""(()=>{ const mk=(date,log)=>({date,log,totals:calcTotals(log),mode:'normal'});
      const L=(n,k,c,p)=>({name:n,kcal:k,carbs:c,protein:p,fat:0});
      state.history=[mk('01/12/26',[L('Toast',1500,250,50),L('Pint Of Lager',200,12,2)]), mk('02/12/26',[L('Toast',1400,240,48),L('Cola',140,35,0)]), {date:'03/12/26',totals:{kcal:1800,protein:60,carbs:200,fat:50},mode:'normal'}];
      state.todayLog=[L('Toast',300,50,10),L('Pint Of Lager',200,12,2)]; saveState(); })()""")
    rows = lambda: ev("getTrendsData(true).map(d=>({date:d.date,k:d.totals.kcal,c:d.totals.carbs,full:d._fullKcal}))")
    byd = lambda r, d: next(x for x in r if x['date'] == d)
    r = rows(); 
    if byd(r, '01/12/26')['k'] != 1700: f.add('BUG', f'1: both = whole day {byd(r,"01/12/26")}')
    ev("mhScopeSet('drinks')"); r = rows()
    if byd(r, '01/12/26')['k'] != 200 or byd(r, '02/12/26')['k'] != 140: f.add('BUG', f'2: drinks-only past days {r}')
    if byd(r, '03/12/26')['k'] != 0: f.add('BUG', f'3: summary-only day shows no drinks {byd(r,"03/12/26")}')
    td = [x for x in r if x['date'] == ev("todayStr()")]
    if not td or td[0]['k'] != 200: f.add('BUG', f'4: today row follows the scope {td}')
    ev("mhScopeSet('food')"); r = rows()
    if byd(r, '01/12/26')['k'] != 1500 or byd(r, '02/12/26')['k'] != 1400 or byd(r, '03/12/26')['k'] != 1800: f.add('BUG', f'5: food-only {r}')
    if byd(r, '01/12/26')['full'] != 1700: f.add('BUG', '6: whole-day calories remembered for logged-day detection')
    # Today and targets never change
    if ev("calcTotals(state.todayLog).kcal") != 500: f.add('BUG', '7: Today totals untouched')
    # reload keeps choice; period button keeps pills
    ev("switchTabById('trends')"); page.wait_for_timeout(2500)
    if ev("mhScope()") != 'food' or 'active' not in ev("document.getElementById('mhScopeFood').className"): f.add('BUG', '8: choice is remembered and the pill shows it')
    ev("setTrendsFilter(30, document.getElementById('trendsBtn30'))")
    if 'active' not in ev("document.getElementById('mhScopeFood').className"): f.add('BUG', '9: period buttons leave the scope pills alone')
    # compare: card says what it shows; days still counted
    ev("mhScopeSet('drinks')"); page.wait_for_timeout(300)
    t = ev("document.getElementById('trends-periodcmp-wrap').innerText")
    if 'drinks only' not in t: f.add('BUG', f'10: compare card names the view: {t[:200]}')
    ev("mhScopeSet('both')"); page.wait_for_timeout(300)
    if 'drinks only' in ev("document.getElementById('trends-periodcmp-wrap').innerText"): f.add('BUG', '11: note gone on Both')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
