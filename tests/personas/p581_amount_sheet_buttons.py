"""Persona 581 (v3.10.1540): the Enter amount sheet (barcode/search result) keeps Back / Save / Log on screen on a short phone with the long polyol warning and two-photo button showing, and the sheet scrolls."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in ((360, 560), (390, 700)):
        p = b.new_context(viewport={'width': w, 'height': h}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
        p.goto('http://localhost:5757/'); p.wait_for_timeout(1200); ev = p.evaluate
        ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); openFoodSearch()"); p.wait_for_timeout(500)
        ev("""document.getElementById('foodResults').innerHTML='<div class="food-result-item" data-name="Unknown product" data-brand="" data-kcal="455" data-prot="16" data-carb="19" data-fat="58" data-fibre="17" data-sugars="4.2" data-satfat="1" data-salt="0.02" data-polyols="0" data-ing="sugar, sweetener maltitol"></div>'; selectFoodResult(0)""")
        ev("document.getElementById('foodAmountGrams').value='40'; if(typeof updateFoodAmount==='function') updateFoodAmount()"); p.wait_for_timeout(400)
        for sel in ('.food-amount-back', '.food-amount-save', '.food-amount-log'):
            r = ev("(()=>{const r=document.querySelector('%s').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight+1&&r.height>0})()" % sel)
            if not r: f.add('BUG', f'{w}x{h}: {sel} not on screen without scrolling')
        if not ev("(()=>{const p=document.getElementById('foodSearchPanel');return getComputedStyle(p).overflowY==='auto'})()"): f.add('BUG', f'{w}x{h}: sheet does not scroll')
    mod = ev("(()=>{const m=document.querySelector('.modal');if(!m)return null;const c=getComputedStyle(m);return [c.overflowY,c.maxHeight]})()")
    if mod and (mod[0] != 'auto' or mod[1] == 'none'): f.add('BUG', f'generic .modal can overflow the screen {mod}')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
