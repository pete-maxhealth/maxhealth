"""Persona 622: one-off recipe variation (Pete, 4 Dec 2026). Log 1 serving opens the review screen; changing an amount there changes only the pending log entry, and the saved recipe is untouched.
The review prompt says so. Test profile with an invented recipe."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500)
    rid = ev("(loadRecipes()||[]).find(r=>r&&(r.ingredients||[]).length>1)?.id")
    if not rid: f.add('BUG', '0: demo has no multi-ingredient recipe'); print(f); sys.exit(1)
    before = ev(f"JSON.stringify(loadRecipes().find(r=>r.id==='{rid}'))")
    ev(f"reviewRecipeBeforeLogging('{rid}', 1)"); page.wait_for_timeout(1500)
    txt = ev("document.body.innerText")
    if 'one-off variation' not in txt or 'saved recipe stays as it is' not in txt: f.add('BUG', '1: review prompt lacks the variation wording')
    base_kcal = ev("window._pendingLibraryCombos[window._pendingLibraryCombos.length-1].items[0].kcal")
    ci = ev("window._pendingLibraryCombos.length-1")
    ev(f"scaleComboItem({ci},0,'30')"); page.wait_for_timeout(300)
    new_amt = ev(f"window._pendingLibraryCombos[{ci}].items[0].amount")
    if str(new_amt) != '30': f.add('BUG', f'2: amount not changed in the review ({new_amt})')
    n = ev(f"window._pendingLibraryCombos[{ci}].items.length")
    ev(f"removeComboItem({ci},{n-1})"); page.wait_for_timeout(300)
    after = ev(f"JSON.stringify(loadRecipes().find(r=>r.id==='{rid}'))")
    if before != after: f.add('BUG', '3: the saved recipe changed while varying it before logging')
    ev("switchTabById('chat')"); page.reload(); page.wait_for_timeout(2500)
    after2 = ev(f"JSON.stringify((loadRecipes()||[]).find(r=>r.id==='{rid}'))")
    if after2 not in (None, 'null') and before != after2 and 'doris' not in after2: f.add('BUG', '4: recipe differs after reload')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
