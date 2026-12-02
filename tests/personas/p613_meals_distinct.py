"""Persona 613: Insights > Trends > Meals by calorie contribution lists each food once per day (x2, calories added, every time shown)."""
import sys, re; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("localStorage.setItem('mh_onboarded','1')"); page.reload(); page.wait_for_timeout(1500)
    page.evaluate("switchTab('insights'); switchSubTab('insights','trends')"); page.wait_for_timeout(500)
    log = [{'id': 1, 'time': '09:58', 'description': 'Double Cream (Asda)', 'kcal': 700, 'protein': 3, 'fat': 75, 'carbs': 3},
           {'id': 2, 'time': '13:58', 'description': 'Seeded Bread', 'kcal': 300, 'protein': 10, 'fat': 5, 'carbs': 50},
           {'id': 3, 'time': '20:56', 'description': 'double cream (Asda)', 'kcal': 700, 'protein': 3, 'fat': 75, 'carbs': 3}]
    t = page.evaluate("""(log) => { state.todayLog = []; state.history = []; saveState();
      renderDailyView([{date: todayStr(), mode:'standard', log, totals:{kcal:1700,protein:16,fat:155,carbs:56}}]);
      const w = document.getElementById('dv-meals-wrap'); return w ? w.innerText : null; }""", log)
    if not t: f.add('BUG', 'no Meals card')
    else:
        if len(re.findall(r'double cream', t, re.I)) != 1: f.add('BUG', f'Double Cream should appear once: {t}')
        if '×2' not in t or '1400kcal' not in t or '82%' not in t: f.add('BUG', f'x2, 1400kcal and 82% expected: {t}')
        if '09:58' not in t or '20:56' not in t: f.add('BUG', f'both times should be shown: {t}')
        if t.index('Double') > t.index('Seeded'): f.add('BUG', 'ranking should put the 1400 kcal food first')
        if 'Seeded Bread' not in t or '300kcal' not in t or '18%' not in t: f.add('BUG', f'single entry should stay as it was: {t}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', f.items if hasattr(f, 'items') else f)
