"""Persona 825 (v3.10.1939): "open my keto breakfast recipe" opens the saved recipe with no AI call; several or no matches list recipes to tap; asking for an idea or the recipe builder is left alone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def rec(i, n): return {'id': i, 'name': n, 'servings': 1, 'ingredients': [], 'steps': [], 'total': {'kcal': 100, 'protein': 1, 'carbs': 1, 'fat': 1}}
R = [rec('r1', 'Keto Breakfast'), rec('r2', 'Chicken soup'), rec('r3', 'Lentil soup')]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = page.evaluate; errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay').style.display='none'")
    ev(f"localStorage.setItem('mh_recipes', JSON.stringify({json.dumps(R)})); localStorage.setItem('mh_premium_preview','1'); window._ai=0; window.mhMaxConverse=()=>{{window._ai++}}; window.mhMaxAskAi=()=>{{window._ai++}}; 0")
    def say(t):
        ev("switchTabById('dash'); mhMaxOpen()"); page.wait_for_timeout(300)
        ev(f"document.getElementById('mhMaxInput').value={json.dumps(t)}; mhMaxSubmit()"); page.wait_for_timeout(700)
    shown = lambda i: ev(f"(()=>{{const e=document.getElementById('recipe-row-{i}'); if(!e) return false; const r=e.getBoundingClientRect(); return r.height>0 && r.top>=0 && r.bottom<=innerHeight && !document.getElementById('mhMaxModal').classList.contains('open')}})()")
    for t in ('open my keto breakfast recipe', 'show me the recipe for keto breakfast', 'Max, open my key to breakfast recipe'):
        say(t)
        if not shown('r1'): f.add('BUG', f'{t!r} did not show the recipe')
    ev("toggleSection('lib-recipes','lib-recipes-wrap','lib-recipes-icon')"); say('open my keto breakfast recipe')
    if not shown('r1'): f.add('BUG', 'folded Recipes section was not opened')
    say('open my soup recipe')
    n = ev("[...document.querySelectorAll('.mh-max-recipe')].map(e=>e.textContent)")
    if len(n) != 2: f.add('BUG', f'two soups expected: {n}')
    else:
        ev("document.querySelectorAll('.mh-max-recipe')[0].click()"); page.wait_for_timeout(700)
        if not (shown('r2') or shown('r3')): f.add('BUG', 'tapping a row did not show the recipe')
    say('open my fish pie recipe')
    if ev("document.querySelectorAll('.mh-max-recipe').length") != 3: f.add('BUG', 'no-match should list all recipes')
    if ev("window._ai"): f.add('BUG', 'AI was called for a recipe to open')
    for t in ('show me a keto recipe', 'open the recipe builder'):
        if ev(f"mhMaxRecipeOpen({json.dumps(t.lower())}, [], {{}})"): f.add('BUG', f'{t!r} should not be treated as a saved recipe')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
