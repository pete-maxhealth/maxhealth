# p803 (28 Dec 2026): a second top-level function with the same name silently replaces the first (the Meal plan card went blank that way). Lint the source, then check search finds "Select days" and lands on History.
import sys, re, collections; sys.path.insert(0, 'tests/personas')
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
names = re.findall(r'^(?:async )?function ([A-Za-z0-9_$]+)', open('maxhealth.html', encoding='utf-8').read(), re.M)
for n, c in collections.Counter(names).items():
    if c > 1: f.add('BUG', f'function {n} is defined {c} times')
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200)
    ev("state.onboarded=true; const d=new Date(Date.now()-864e5), p=n=>String(n).padStart(2,'0'); state.history=[{date:p(d.getDate())+'/'+p(d.getMonth()+1)+'/'+String(d.getFullYear()).slice(2),log:[{id:1,description:'Meal',kcal:5,protein:1,carbs:1,fat:1}],totals:{kcal:5,protein:1,carbs:1,fat:1},notes:''}]; saveState()"); page.reload(); page.wait_for_timeout(1200)
    hit = ev("SITE_SEARCH_SETTINGS.find(s => s.keywords.includes('select days'))")
    if not hit: f.add('BUG', 'search has no entry for Select days')
    else:
        ev(f"siteSearchOpenSettings('{hit['key']}','{hit['subtab']}','{hit['tab']}','{hit['wrapId']}')"); page.wait_for_timeout(900)
        if not page.locator('#histSelectRow').get_by_text('Select days').is_visible(): f.add('BUG', 'search result does not show the Select days link')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
