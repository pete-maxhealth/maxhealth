"""Persona 577 (v3.10.1534): Library section header rows (Recipes, A-Z, Food, Tools, Ingredients) wrap on narrow phones so "+ New Recipe" and the move arrows never run off the right edge."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w in (320, 360, 390):
        page = b.new_context(viewport={'width': w, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
        page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
        ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
        ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(600)
        r = ev("""(()=>{const out=[];const W=document.documentElement.clientWidth;
          document.querySelectorAll('[id^="lib-pos-"]').forEach(s=>{const row=s.parentElement.parentElement; if(!row.offsetParent) return;
            row.querySelectorAll('button,span').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&r.right>W+1) out.push(s.id+':'+(e.textContent||'').trim().slice(0,12)+' right='+Math.round(r.right))})});
          const nb=[...document.querySelectorAll('button')].find(b=>b.textContent.trim()==='+ New Recipe'); out.push('nb:'+(nb&&nb.offsetParent?'ok':'missing'));
          return out})()""")
        if 'nb:missing' in r: f.add('BUG', f'{w}: New Recipe button not found/visible')
        bad = [x for x in r if not x.startswith('nb:')]
        if bad: f.add('BUG', f'{w}: overflow {bad}')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
