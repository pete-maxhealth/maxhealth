"""Persona 596 (v3.10.1556): the 'can't physically fit' check reads only real weights, and its buttons say what they do (Save anyway / Go back), never Delete."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    dlg = lambda: ev("document.querySelectorAll('.app-modal-overlay').length")
    def run(name, portion, **kw):
        ev("document.querySelectorAll('.app-modal-overlay').forEach(x => x.remove())")
        e = dict(name=name, kcal=18, protein=1.1, carbs=0.9, fat=1, portion=portion); e.update(kw)
        ev("e => validateAndSaveLibraryEntry(e)", e); page.wait_for_timeout(300); return dlg()
    check('Dijon mustard "1 tablespoon (15g)" (3 g of macros in 15 g) raises no warning', run('Zzq Dijon', '1 tablespoon (15g)') == 0)
    check('a plain "30g" portion with 3 g of macros raises no warning', run('Zzq Plain', '30g') == 0)
    check('"1 slice" (no weight known) raises no warning', run('Zzq Slice', '1 slice') == 0)
    check('a real impossibility still warns (90 g of macros in 30g)', run('Zzq Bad', '30g', protein=40, carbs=30, fat=20) == 1)
    bt = ev("[...document.querySelectorAll('.app-modal-overlay .app-modal-btn')].map(b => b.innerText.trim())")
    check('the warning offers Save anyway and Go back and check, and no Delete button', bt == ['Go back and check', 'Save anyway'], bt)
    check('per-100g food with 120 g of macros still warns', run('Zzq P100', '100g', per100g=True, protein=60, carbs=40, fat=20) == 1)
    check('portion in brackets only: "1 pot (125g)" with 20 g of macros is fine', run('Zzq Pot', '1 pot (125g)', protein=10, carbs=8, fat=2) == 0)
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
