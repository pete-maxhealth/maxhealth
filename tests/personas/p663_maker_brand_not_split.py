"""Persona 663 (v3.10.1665, Pete 7 Dec: "if it wasn't a shop brand, like Kellogg's or Warburtons, where all shops sell the same, it's irrelevant which is used"): a maker's brand is one product in every shop, a shop's own-label line is one product per shop.
Heinz beans bought at Asda and then at Tesco: one stock line, no shop suffix, 820 g. Plain "Baked Beans" bought at both: two products. Unknown makers keep the safe default. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()"); ev("mhShopOpen()")
    for n, e in (('Heinz Baked Beans', True), ('Kellogg\'s Corn Flakes', True), ('Warburtons Toastie Loaf', True), ('Baked Beans', False), ('Tesco Finest Beans', False), ('Whey Protein', False)):
        if ev("n=>mhIsMakerBrand(n)", n) != e: f.add('BUG', f'1: maker brand detection for {n}: expected {e}')
    def receipt(text):
        ev("mhOrdDraftClear(); mhOrdOpen('receipt')"); page.fill('#mhOrdText', text); page.click('#mhOrdRead'); page.wait_for_timeout(400); page.click('#mhOrdGo'); page.wait_for_timeout(500)
    receipt("ASDA\nHEINZ BAKED BEANS 410G 1.00\nBAKED BEANS 410G 0.80\nKELLOGGS CORN FLAKES 500G 2.00\n")
    receipt("TESCO\nHEINZ BAKED BEANS 410G 1.10\nBAKED BEANS 410G 0.75\nKELLOGGS CORN FLAKES 500G 2.10\n")
    o = ev("mhStockLoad()"); lv = lambda frag: sorted((k, v.get('level')) for k, v in o['items'].items() if frag in k.lower())
    h = lv('heinz'); cf = lv('corn flakes')
    if len(h) != 1 or h[0][1] != 820 or '(' in h[0][0]: f.add('BUG', f'2: Heinz beans from two shops are one product, 820 g, no shop suffix: {h}')
    if len(cf) != 1 or cf[0][1] != 1000 or '(' in cf[0][0]: f.add('BUG', f'3: Kellogg\'s corn flakes from two shops are one product, 1000 g: {cf}')
    plain = [(k, v) for k, v in lv('baked beans') if 'heinz' not in k]
    if plain != [('baked beans (asda)', 410), ('baked beans (tesco)', 410)]: f.add('BUG', f'4: plain baked beans stay one product per shop: {plain}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
