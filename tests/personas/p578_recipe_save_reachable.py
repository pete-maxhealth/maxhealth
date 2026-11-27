"""Persona 578 (v3.10.1536): the recipe builder's Save/Cancel bar stays on screen (sticky) however long the recipe, the name field is full width and takes typing, and saving still works."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in ((360, 600), (390, 844)):
        p = b.new_context(viewport={'width': w, 'height': h}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
        p.goto('http://localhost:5757/'); p.wait_for_timeout(1500); ev = p.evaluate
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); switchTab('log'); switchSubTab('log','library'); openRecipeBuilder()"); p.wait_for_timeout(400)
        nb = ev("(()=>{const r=document.getElementById('recipeName').getBoundingClientRect();return [r.width,innerWidth]})()")
        if nb[0] < nb[1]*0.7: f.add('BUG', f'{w}x{h}: name field too narrow {nb}')
        p.click('#recipeName'); p.keyboard.type('Test stew'); p.wait_for_timeout(200)
        if ev("document.getElementById('recipeName').value") != 'Test stew': f.add('BUG', f'{w}x{h}: typing into name did not stick')
        for n in ('Beef', 'Onion', 'Carrot'):
            ev("recipeAddManual()"); p.fill('#recipeIngName', n); p.fill('#recipeIngKcal', '100'); p.fill('#recipeIngProt', '5'); ev("addRecipeIngredient()")
        vis = ev("(()=>{const r=document.getElementById('saveRecipeBtn').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()")
        if not vis: f.add('BUG', f'{w}x{h}: Save not on screen without scrolling')
        p.click('#saveRecipeBtn'); p.wait_for_timeout(500)
        if ev("document.getElementById('recipeBuilderModal').style.display") != 'none': f.add('BUG', f'{w}x{h}: modal still open after save')
        if 'Test Stew' not in ev("loadRecipes().map(r=>r.name)"): f.add('BUG', f'{w}x{h}: recipe not saved')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
