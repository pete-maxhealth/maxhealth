"""Persona 775 (v3.10.1865): Pete's Sula sugar-free sweets (label per 100 g: 268 kcal, 4.5 F, 91 C of which 88 polyols, 0 P).
The Atwater consistency check used carbs x 4, so it "corrected" the printed 268 kcal up to 400. With a polyols figure it now counts those at 2.4 kcal/g.
Still corrected: a wrong kcal with polyols; a wrong kcal without polyols. NOT covered: whether the AI reads the polyols line from a dim photo."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    run = lambda it: pg.evaluate("it => { const r = sanitiseFatValues([it])[0]; return {kcal: r.kcal, fixed: !!r._kcalAtwaterCorrected}; }", it)
    base = {'name': 'Sula rhubarb and custard sweets', 'amount': '42g', 'protein': 0, 'fat': 1.9, 'carbs': 38.2}
    r = run({**base, 'kcal': 113, 'polyols': 37}); chk(r['kcal'] == 113 and not r['fixed'], f'1: printed kcal overwritten with polyols present {r}')
    r = run({**base, 'kcal': 400, 'polyols': 37}); chk(r['fixed'] and 100 < r['kcal'] < 130, f'2: a wrong kcal with polyols should still be corrected {r}')
    r = run({**base, 'kcal': 113}); chk(r['fixed'], f'3: without a polyols figure the old check must still apply {r}')
    r = run({'name': 'plain rice', 'amount': '100g', 'protein': 7, 'fat': 1, 'carbs': 78, 'kcal': 350}); chk(not r['fixed'] and r['kcal'] == 350, f'4: ordinary food changed {r}')
    chk(not errs, f'5: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
