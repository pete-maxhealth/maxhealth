"""Persona 662 (8 Dec 2026, Pete: "have we tested multiple receipts in multiple shops for a shopping list?"): a shopping list across two shops, then an Asda receipt and a Tesco receipt, one after the other.
Each receipt reads its own shop from its text, adds on top of stock with that shop's suffix, takes only what was bought off the list and leaves the other shop's list alone, the second receipt does not inherit the first's shop, nothing is duplicated, and it all survives a reload. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("saveLibrary([{id:'l1',name:'Cheddar',kcal:410,protein:25,carbs:0.1,fat:34,portion:'100g',useCount:5}])")
    ev("mhShopOpen()")
    def listimp(shop, text):
        ev("mhOrdDraftClear(); mhOrdOpen('list')"); page.fill('#mhOrdText', text); page.click('#mhOrdRead'); page.wait_for_timeout(300); ev("mhOrdShop('%s')" % shop); page.wait_for_timeout(200); page.click('#mhOrdGo'); page.wait_for_timeout(500)
    listimp('Asda', "Baked beans\nBin bags\nDouble cream\n")
    listimp('Tesco', "Baked beans\nPesto\nOat milk\n")
    L = lambda: sorted(ev("mhShopLoad().items.map(i=>i.name.toLowerCase()+'|'+i.shop)"))
    l0 = L()
    want0 = sorted(['baked beans (asda)|Asda', 'bin bags (asda)|Asda', 'double cream (asda)|Asda', 'baked beans (tesco)|Tesco', 'pesto (tesco)|Tesco', 'oat milk (tesco)|Tesco'])
    if l0 != want0: f.add('BUG', f'0: each shop\'s items on its own list; the same food wanted from both shops is two products, one per shop: {l0}')
    def receipt(text):
        ev("mhOrdDraftClear(); mhOrdOpen('receipt')"); page.fill('#mhOrdText', text); page.click('#mhOrdRead'); page.wait_for_timeout(400)
        return ev("({shop:_shopUi.ord.shop, suffix:_shopUi.ord.suffix, clear:_shopUi.ord.clearList, n:_shopUi.ord.rows.length})")
    d1 = receipt("ASDA\nCHEDDAR 400G 2.50\nBAKED BEANS 410G 0.80\nBIN BAGS 20 PACK 2.00\n17 Oct 2026\n")
    if d1['shop'] != 'Asda' or d1['n'] != 3: f.add('BUG', f'1: first receipt reads Asda and three lines: {d1}')
    page.click('#mhOrdGo'); page.wait_for_timeout(500)
    l1 = L()
    if any(x.startswith(('baked beans', 'bin bags')) for x in l1): f.add('BUG', f'2: bought at Asda comes off the Asda list: {l1}')
    if 'double cream (asda)|Asda' not in l1: f.add('BUG', f'2: what was not bought stays: {l1}')
    if not {'pesto (tesco)|Tesco', 'oat milk (tesco)|Tesco'} <= set(l1): f.add('BUG', f'3: an Asda receipt must not touch the Tesco list: {l1}')
    d2 = receipt("TESCO\nCHEDDAR 400G 2.60\nBAKED BEANS 410G 0.75\nPESTO 190G 1.50\nHOT CROSS BUNS 4 PACK 1.20\n18 Oct 2026\n")
    if d2['shop'] != 'Tesco' or d2['n'] != 4: f.add('BUG', f'4: the second receipt reads Tesco, not the first one\'s shop: {d2}')
    nm = [n.lower() for n in ev("_shopUi.ord.rows.map(r=>mhOrdName(r,_shopUi.ord))")]
    if 'hot cross buns (tesco)' not in nm or any('(asda)' in n for n in nm): f.add('BUG', f'4: a new food bought at Tesco gets the Tesco suffix: {nm}')
    page.click('#mhOrdGo'); page.wait_for_timeout(500)
    l2 = L()
    if any(x.startswith('pesto') for x in l2): f.add('BUG', f'5: bought at Tesco comes off the Tesco list: {l2}')
    if l2 != sorted(['double cream (asda)|Asda', 'oat milk (tesco)|Tesco']): f.add('BUG', f'5: unbought lines stay on both lists, nothing extra appears: {l2}')
    o = ev("mhStockLoad()"); lv = lambda frag: [(k, v.get('level')) for k, v in o['items'].items() if frag in k.lower()]
    if [v for k, v in lv('cheddar')] != [800]: f.add('BUG', f'6: Cheddar is a library food without a shop name, so both receipts add to it, 400 g + 400 g: {lv("cheddar")}')
    if sorted(lv('baked beans')) != [('baked beans (asda)', 410), ('baked beans (tesco)', 410)]: f.add('BUG', f'6: Asda beans and Tesco beans are two products, 410 g each, never merged: {lv("baked beans")}')
    if not lv('bin bags') or not lv('pesto'): f.add('BUG', '6: each shop\'s own items are tracked')
    page.reload(); page.wait_for_timeout(1500); ev("mhShopOpen()")
    if L() != l2: f.add('BUG', f'7: the lists survive a reload: {L()}')
    o2 = ev("mhStockLoad()")
    if [v.get('level') for k, v in o2['items'].items() if 'cheddar' in k.lower()] != [800]: f.add('BUG', '7: stock survives a reload')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
