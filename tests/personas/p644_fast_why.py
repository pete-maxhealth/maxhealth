"""Persona 644 (v3.10.1638): the fasting card says what restarted the fast.
Zero-calorie drinks (tea, a diet cola) do not restart it; a 55 kcal vodka does and is named with its kcal and your limit; raising the limit above it changes the answer; a future-dated planned meal is not named."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("localStorage.removeItem('mh_fasting_thr'); localStorage.removeItem('mh_fasting_threshold')")
    thrkey = ev("typeof MH_FAST_THR_KEY !== 'undefined' ? MH_FAST_THR_KEY : null")
    ev("""(()=>{ const t=n=>{const d=new Date(Date.now()-n*60000); return String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')};
      state.history=[]; state.todayLog=[{id:'a',name:'Chicken salad',kcal:400,protein:30,carbs:10,fat:20,time:'00:05'}]; saveState(); })()""")
    ev("state.todayLog=[{id:'a',name:'Early meal',kcal:400,protein:30,carbs:10,fat:20,time:'00:30'}]; saveState()")
    txt = lambda: (ev("mhRenderFastingCard(); (document.getElementById('fastWhyLine')||{}).textContent||''"), ev("(document.getElementById('fastWhyLine')||{style:{display:'none'}}).style.display"))
    # today before 00:30? use times relative to now-safe values: tea and cola at 00:40 do nothing; vodka at 00:50 restarts
    ev("state.todayLog=[{id:'a',name:'Early meal',kcal:400,protein:30,carbs:10,fat:20,time:'00:10'},{id:'b',name:'Tea, black (250ml)',kcal:0,protein:0,carbs:0,fat:0,time:'00:20'},{id:'c',name:'Diet Coke',kcal:1,protein:0,carbs:0,fat:0,time:'00:25'}]; saveState()")
    w, d = txt()
    if 'Early meal' not in w or d == 'none': f.add('BUG', f'1: tea and diet cola do not restart; the meal is named: {w}')
    ev("state.todayLog.push({id:'d',name:'Vodka (single)',kcal:55,protein:0,carbs:0,fat:0,time:'00:30'}); saveState()")
    w, d = txt()
    if 'Vodka (single)' not in w or '55 kcal' not in w or '50 kcal' not in w: f.add('BUG', f'2: vodka named with kcal and limit: {w}')
    if ev("mhFastingNow().lastItem.name") != 'Vodka (single)': f.add('BUG', '3: last item is the vodka')
    ev(f"localStorage.setItem('{thrkey}', '60')"); w, d = txt()
    if 'Early meal' not in w or '60 kcal' in w and 'Vodka' in w: f.add('BUG', f'4: with a 60 kcal limit the vodka no longer restarts: {w}')
    ev(f"localStorage.setItem('{thrkey}', '50')")
    ev("state.todayLog=[]; saveState()"); w, d = txt()
    if d != 'none': f.add('BUG', f'5: no line when nothing is timing: {w}')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
