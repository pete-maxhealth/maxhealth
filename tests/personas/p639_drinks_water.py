"""Persona 639 (v3.10.1633): drinks that count toward the water total.
Tea, coffee, latte and soft drinks from the Library add their ml to today's water; alcohol does not; a Library item can be set to Yes or No (Automatic follows the drink);
taking a drink back removes its water (and Undo puts it back); the older keyword rule still works for a food not in the Library, and a plain Library 'Water' still counts;
the edit form saves the choice; the Drinks card says how much counted."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("saveLibrary([{name:'Water',kcal:0,protein:0,carbs:0,fat:0,portion:'250g'},{name:'Mug of builder\\'s',kcal:20,protein:1,carbs:2,fat:1,portion:'300ml',abv:0,water:'no'}])")
    ev("mhPoolDrinksAddNow()"); page.wait_for_timeout(300)
    names = ['Tea, black (250ml)', 'Latte or flat white (30ml espresso, 200ml semi-skimmed milk)', 'Gin and tonic (25ml gin, 150ml tonic)', "Coca-Cola (330ml can)", 'Stella Artois (pint)']
    ev("localStorage.setItem('mh_drinks_usual', JSON.stringify(" + json.dumps(names) + "))"); ev("state.waterToday=0; state.todayLog=[]; saveState(); switchTab('today', document.getElementById('maintab-today')); mhDrinksRender()"); page.wait_for_timeout(300)
    water = lambda: ev("state.waterToday||0")
    ev("mhDrinkPlus(0)"); page.wait_for_timeout(300)
    if water() != 250: f.add('BUG', f'1: black tea adds its 250ml, water is {water()}')
    e = ev("state.todayLog[state.todayLog.length-1]")
    if e.get('waterMl') != 250: f.add('BUG', f'2: entry remembers the water it added: {e.get("waterMl")}')
    ev("mhDrinkPlus(1)"); page.wait_for_timeout(300)
    if water() != 480: f.add('BUG', f'3: latte adds 230ml: {water()}')
    ev("mhDrinkPlus(2)"); page.wait_for_timeout(300); ev("mhDrinkPlus(4)"); page.wait_for_timeout(300)
    if water() != 480: f.add('BUG', f'4: gin and tonic and beer are alcohol and add nothing: {water()}')
    ev("mhDrinkPlus(3)"); page.wait_for_timeout(300)
    if water() != 810: f.add('BUG', f'5: cola counts as fluid: {water()}')
    t = ev("document.getElementById('drinksRows').innerText")
    if 'counted toward your water' not in t or '810ml' not in t: f.add('BUG', f'6: card says what counted (tea 250 + latte 230 + cola 330 = 810): {t[-160:]}')
    # minus takes the water back
    ev("mhDrinkMinus(3)"); page.wait_for_timeout(300)
    if water() != 480: f.add('BUG', f'7: taking the cola back removes its water: {water()}')
    # undo restores
    ev("mhDrinkMinus(1)"); page.wait_for_timeout(300)
    if water() != 250: f.add('BUG', f'8: latte back: {water()}')
    ev("document.querySelector('.mh-undo-btn, #mhUndoBtn, [onclick*=mhDelUndo]')?.click()")
    # older rule and plain library water
    ev("state.waterToday=0; saveState()")
    ev("logFoods([{name:'Black coffee',amount:'',kcal:2,protein:0,fat:0,carbs:0}], 'Black coffee')"); page.wait_for_timeout(300)
    if water() != 250: f.add('BUG', f'9: older keyword rule still adds 250ml: {water()}')
    ev("logFoods([{name:'Water',amount:'500g',kcal:0,protein:0,fat:0,carbs:0}], 'Water')"); page.wait_for_timeout(300)
    if water() != 500 + 0 and water() != 750: f.add('BUG', f'10: a plain Library water still counts (250 from the older rule): {water()}')
    # No in the Library stops it; Yes makes beer count
    ev("state.waterToday=0; saveState()")
    ev("logFoods([{name:\"Mug Of Builder's\",amount:'300ml',kcal:20,protein:1,fat:1,carbs:2}], 'tea')"); page.wait_for_timeout(300)
    if water() != 0: f.add('BUG', f'11: a drink set to No adds nothing: {water()}')
    i = ev("loadLibrary().findIndex(x=>x.name==='Stella Artois (Pint)')")
    ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(500)
    ev("document.getElementById('librarySearch').value='Stella'; renderLibrary()"); page.wait_for_timeout(500)
    i = ev("loadLibrary().findIndex(x=>x.name==='Stella Artois (Pint)')")
    ev(f"openLibraryEdit({i})"); page.wait_for_timeout(300)
    ev(f"document.getElementById('lib-edit-water-{i}').value='yes'; saveLibraryEdit({i})"); page.wait_for_timeout(300)
    if ev("loadLibrary().find(x=>x.name==='Stella Artois (Pint)').water") != 'yes': f.add('BUG', '12: edit form saves Yes')
    ev("logFoods([{name:'Stella Artois (Pint)',amount:'568ml',kcal:206,protein:2,fat:0,carbs:13}], 'beer')"); page.wait_for_timeout(300)
    if water() != 568: f.add('BUG', f'13: a beer set to Yes counts its ml: {water()}')
    ev(f"openLibraryEdit({i})"); page.wait_for_timeout(300)
    ev(f"document.getElementById('lib-edit-water-{i}').value=''; saveLibraryEdit({i})"); page.wait_for_timeout(300)
    if ev("'water' in loadLibrary().find(x=>x.name==='Stella Artois (Pint)')"): f.add('BUG', '14: Automatic clears the setting')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
