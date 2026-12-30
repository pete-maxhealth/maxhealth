"""Persona 843 (v3.10.1956, roadmap recipe-swaps): "Better swaps" in the recipe builder offers only like-for-like library foods that improve the chosen goal, shows the change per serving, swaps with Undo, and never uses a food without figures per gram."""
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
        {id:'manual_2',name:'Single cream',portion:'100g',kcal:193,protein:3.3,fat:19,carbs:2.2},
        {id:'manual_3',name:'Whipping cream',portion:'1 pot',kcal:50,protein:1,fat:1,carbs:1},
        {id:'manual_4',name:'Banana',portion:'100g',kcal:89,protein:1.1,fat:0.3,carbs:23}])); 0""")
    ev("openRecipeBuilder(); 0"); page.wait_for_timeout(600)
    ev("_recipeIngredients=[_libItemToScalableIngredient(loadLibrary()[0],200)]; renderRecipeIngredients(); updateRecipeTotals(); document.getElementById('recipeServings').value=2; 0")
    page.locator('#recipeBetterBtn').click(); page.wait_for_timeout(500)
    rows = ev("[...document.querySelectorAll('.mh-better-row')].map(r=>r.innerText)")
    if rows: f.add('BUG', f'fewer carbs: single cream has more carbs, nothing should be offered {rows}')
    page.locator('#mhBetterModal [data-goal="fat"]').click(); page.wait_for_timeout(300)
    rows = ev("[...document.querySelectorAll('.mh-better-row')].map(r=>r.innerText)")
    if len(rows) != 1 or 'Single cream' not in rows[0] or '-31g F' not in rows[0] or '-274kcal' not in rows[0]: f.add('BUG', f'less fat: wrong offer {rows}')
    page.locator('.mh-better-row button').click(); page.wait_for_timeout(600)
    got = ev("[_recipeIngredients[0].name, _recipeIngredients[0].amount, Math.round(_recipeIngredients[0].fat), !!document.getElementById('mhBetterModal')]")
    if got != ['Single cream', 200, 38, False]: f.add('BUG', f'swap not applied {got}')
    undo = page.get_by_text('Undo', exact=True)
    if not undo.count(): f.add('BUG', 'no Undo')
    else:
        undo.first.click(); page.wait_for_timeout(500)
        if ev("_recipeIngredients[0].name") != 'Double cream': f.add('BUG', 'Undo did not restore')
    page.locator('#recipeBetterBtn').click(); page.wait_for_timeout(300); page.locator('#mhBetterModal .mh-sheet-back').click(); page.wait_for_timeout(300)
    if ev("!!document.getElementById('mhBetterModal')") or not ev("document.getElementById('recipeBuilderModal').offsetHeight"): f.add('BUG', '← should return to the recipe')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f]; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
