"""Persona 661 (v3.10.1663): a snack that goes over is never blocked; it is green (fits), amber (over but not working against the goal) or red (breaks the primary concern, or a surplus). Pete: crisps that do not breach the carb rule are amber; on a lose goal, over target but under maintenance is amber and above maintenance is red; maintain red only past +5%; gain never red for calories; keto/diabetes carb ceiling breach is red."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def room(**k):
    base = dict(goal='lose', targetKcal=1800, eaten=1700, maintKcal=2300, carbPrimary=True, carbs=40, carbsMatter=True, kcal=100, protein=0, fat=0)
    base.update(k); return base
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    def lvl(kc, cb, **k): return ev("(r)=>mhSnackSeverity(%d,%d,r).level" % (kc, cb), room(**k)) if False else ev("([kc,cb,r])=>mhSnackSeverity(kc,cb,r).level", [kc, cb, room(**k)])
    if lvl(70, 9) != 'green': f.add('BUG', '1: within target should be green')
    if lvl(102, 9) != 'amber': f.add('BUG', '2: 2 kcal over, carbs fine, lose goal, under maintenance should be amber (Pete\'s puft crisps)')
    if lvl(700, 9) != 'red': f.add('BUG', '3: lose goal pushed above maintenance should be red')
    if lvl(70, 60) != 'red': f.add('BUG', '4: keto carb ceiling breach should be red')
    if lvl(70, 60, carbPrimary=False, carbsMatter=False) != 'green': f.add('BUG', '5: carbs are not the primary concern here, so no flag for them')
    if lvl(150, 9, goal='maintain') != 'amber': f.add('BUG', '6: small overshoot on maintain should be amber')
    if lvl(400, 9, goal='maintain') != 'red': f.add('BUG', '7: over +5% on maintain should be red')
    if lvl(900, 9, goal='gain', maintKcal=2300, targetKcal=2300, eaten=2200) != 'amber': f.add('BUG', '8: calories over a gain target are amber, never red')
    if lvl(160, 9, maintKcal=0) != 'amber' or lvl(300, 9, maintKcal=0) != 'red': f.add('BUG', '9: no TDEE known: amber up to 10% of the target, red beyond')
    # real room: reads the goal, targets and TDEE
    ev("localStorage.setItem('mh_goal','lose'); localStorage.setItem('mh_tdee','2400')")
    r = ev("mhTreatRoom()")
    if r['goal'] != 'lose' or r['maintKcal'] < 2400: f.add('BUG', f'10: room should carry the goal and maintenance: {r}')
    # nothing is blocked: an over-target snack still has Log it and logs
    ev("saveLibrary([{name:'Crisps',kcal:71,protein:0.2,carbs:8.7,fat:3.2,portion:'15g',categories:['savoury']}]); state.todayLog=[]; var t=getTargets()[state.dayMode||'standard']||getTargets().standard; logFoods([{name:'Meal',amount:'1',kcal:Math.round(t.kcal-5),protein:0,carbs:0,fat:0,fibre:0}],'Meal'); window._mhSnackRows=[]; startTreatFlow()"); page.wait_for_timeout(300)
    row = ev("(()=>{const e=[...document.querySelectorAll('.mh-treat-row')].pop();return e?[e.dataset.level,!!e.querySelector('.mh-snack-log'),e.innerText]:null})()")
    if not row or row[0] != 'amber' or not row[1] or '🟠' not in row[2]: f.add('BUG', f'11: crisps 2 kcal over should be an amber row with Log it: {row}')
    k0 = ev("calcTotals(state.todayLog).kcal"); ev("mhSnackLog(0)"); page.wait_for_timeout(400)
    if ev("calcTotals(state.todayLog).kcal") - k0 < 15: f.add('BUG', '12: an amber snack must still log')
    ev("state.todayLog=[]; logFoods([{name:'Meal',amount:'1',kcal:99999,protein:0,carbs:0,fat:0,fibre:0}],'Meal'); window._mhSnackRows=[]; startTreatFlow()"); page.wait_for_timeout(300)
    row = ev("(()=>{const e=[...document.querySelectorAll('.mh-treat-row')].pop();return e?[e.dataset.level,!!e.querySelector('.mh-snack-log')]:null})()")
    if not row or row[0] != 'red' or not row[1]: f.add('BUG', f'13: far over should be a red row that can still be logged: {row}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
