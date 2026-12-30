"""Persona 842 (v3.10.1955, Pete: "No back button on Ask Max screen"): every pop-up opened from another screen has one ← at the top left, and it goes back."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
SHEETS = [('Ask Max', 'mhMaxOpen()', 'mhMaxModal'), ('calendar', 'openHistoryCalendar()', 'historyCalendarModal'), ('site search', 'openSiteSearch()', 'siteSearchModal'), ('recipe builder', 'openRecipeBuilder()', 'recipeBuilderModal'),
  ('weight', 'openWeightModal()', 'weightModal'), ('categories', 'openManageCategoriesModal()', 'manageCategoriesModal'), ('add food', 'openAddFoodModal()', 'addFoodModal'), ('add drink', 'openAddDrink()', 'addFoodModal'),
  ('snacks', 'mhTreatChoose()', 'mhTreatOverlay'), ('nutrient audit', 'mhNutrientAudit()', 'mhAuditModal'), ('language', 'mhLangOpen()', 'mhLangModal'), ('focus', 'mhFocusOpen()', 'mhFocusModal')]
shown = "(id)=>{const o=document.getElementById(id); return !!(o && getComputedStyle(o).display!=='none' && o.offsetHeight)}"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 360, 'height': 740}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'; startDemoMode('doris')"); page.wait_for_timeout(2200)
    for style in ('smart', 'none'):
        ev(f"setVisualTheme('{style}'); 0")
        for name, js, oid in SHEETS:
            try: ev(js + '; 0')
            except Exception as e: f.add('BUG', f'{name} did not open {str(e)[:80]}'); continue
            page.wait_for_timeout(700)
            btns = page.locator(f'#{oid} .mh-sheet-back')
            if btns.count() != 1: f.add('BUG', f'{style}: {name} has {btns.count()} back arrows'); ev(f"(()=>{{const o=document.getElementById('{oid}'); if(o) o.style.display='none'}})()"); continue
            bb, hb = btns.bounding_box(), page.locator(f'#{oid} > *').first.bounding_box()
            if not bb or bb['x'] > 70 or bb['y'] < 0 or bb['y'] > 740: f.add('BUG', f'{style}: {name} arrow not top left {bb}')
            btns.click(); page.wait_for_timeout(500)
            if ev(shown, oid): f.add('BUG', f'{style}: {name} arrow does not go back')
    ev("mhMaxOpen(); mhMaxWizOpen(); mhMaxWizSet('goal', MH_WIZ_GOALS[0].k); 0"); page.wait_for_timeout(500)
    page.locator('#mhMaxModal .mh-sheet-back').click(); page.wait_for_timeout(400)
    if not ev(shown, 'mhMaxModal') or ev("window._mhMaxWiz && window._mhMaxWiz.step") != 1: f.add('BUG', '← inside Guide me should go back one step')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
