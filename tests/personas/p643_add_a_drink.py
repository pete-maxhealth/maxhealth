"""Persona 643 (v3.10.1636): Add a drink from the Drinks card.
Opens the normal Add to Library form with the same routes plus strength, group and water; needs a group, a size in ml and (for alcohol) a strength; saves as a drink (abv, 'alcohol' and 'drinks: group' categories, optional water flag);
lands straight on the Drinks card; counts units; own group works; alcohol-free needs no strength; a plain Add Food afterwards shows no drink fields; cancelling resets it; the empty card offers it too."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("saveLibrary([{name:'Toast',kcal:300,protein:10,carbs:50,fat:5,portion:'100g'}])"); ev("localStorage.removeItem('mh_drinks_usual'); mhDrinksRender()")
    if 'Add a drink' not in ev("document.getElementById('drinksRows').innerText"): f.add('BUG', '1: empty Drinks card offers Add a drink')
    ev("openAddDrink()"); page.wait_for_timeout(300)
    vis = lambda i: ev(f"getComputedStyle(document.getElementById('{i}')).display !== 'none'")
    if not vis('addDrinkBlock') or 'ADD A DRINK' not in ev("document.querySelector('#addFoodModal .save-modal-title').textContent"): f.add('BUG', '2: drink form shows')
    if not ev("!!document.querySelector('#addFoodRoutes [data-route=scan]') && !!document.querySelector('#addFoodRoutes [data-route=label]') && !!document.querySelector('#addFoodRoutes [data-route=ai]') && !!document.querySelector('#addFoodRoutes [data-route=search]')"): f.add('BUG', '3: same four routes as any new food')
    if ev("getComputedStyle(document.getElementById('addFoodPer')).display !== 'none' && document.getElementById('addFoodPer').parentNode.style.display !== 'none'"): f.add('BUG', '4: per-100g choice hidden for a drink')
    def fill(name, kcal, prot, carbs, portion, abv='', group='', own='', water=''):
        for i, v in [('addFoodName', name), ('addFoodKcal', kcal), ('addFoodProt', prot), ('addFoodCarbs', carbs), ('addFoodFat', '0'), ('addFoodPortion', portion), ('addDrinkAbv', abv)]: ev(f"document.getElementById('{i}').value={json.dumps(v)}")
        ev(f"(()=>{{const g=document.getElementById('addDrinkGroup'); g.value={json.dumps(group)}; g.dispatchEvent(new Event('change'))}})()")
        ev(f"document.getElementById('addDrinkGroupOwn').value={json.dumps(own)}; document.getElementById('addDrinkWater').value={json.dumps(water)}")
    toast = lambda: ev("(document.getElementById('toast')||document.querySelector('.toast')||{innerText:''}).innerText")
    fill('Zzq Hazy Pale', '210', '2', '15', '568ml', '4.2', '')
    ev("confirmAddFood()"); page.wait_for_timeout(300)
    if 'group' not in toast().lower(): f.add('BUG', f'5: needs a group: {toast()}')
    fill('Zzq Hazy Pale', '210', '2', '15', '568ml', '', 'beer'); ev("confirmAddFood()"); page.wait_for_timeout(300)
    if 'strength' not in toast().lower(): f.add('BUG', f'6: alcohol needs a strength: {toast()}')
    fill('Zzq Hazy Pale', '210', '2', '15', 'a pint', '4.2', 'beer'); ev("confirmAddFood()"); page.wait_for_timeout(300)
    if 'ml' not in toast().lower(): f.add('BUG', f'7: needs a size in ml: {toast()}')
    fill('Zzq Hazy Pale', '210', '2', '15', '568ml', '4.2', 'beer'); ev("confirmAddFood()"); page.wait_for_timeout(600)
    if ev("document.getElementById('addFoodComparisonModal')"): ev("document.getElementById('addFoodComparisonModal').querySelector('button')?.click()")
    x = ev("loadLibrary().find(e=>/zzq hazy pale/i.test(e.name))")
    if not x: f.add('BUG', '8: drink saved'); 
    else:
        if x.get('abv') != 4.2 or x.get('categories') != ['alcohol', 'drinks: beer'] or x.get('per100g'): f.add('BUG', f'9: saved as a drink {x}')
        if 'water' in x: f.add('BUG', '10: water stays Automatic')
    rows = ev("document.getElementById('drinksRows').innerText")
    if 'Zzq Hazy Pale' not in rows or '2.4 units' not in rows: f.add('BUG', f'11: on the Drinks card straight away with units: {rows[:200]}')
    ev("mhDrinkPlus(%d)" % max(0, (ev("window._mhDrinkRows||[]")).index(x['name']) if x and x['name'] in ev("window._mhDrinkRows||[]") else 0)); page.wait_for_timeout(300)
    # alcohol-free needs no strength; own group; water Yes
    ev("openAddDrink()"); fill('Zzq Kombucha', '30', '0', '7', '330ml', '', '__own', 'Kombucha', 'yes'); ev("confirmAddFood()"); page.wait_for_timeout(600)
    if ev("document.getElementById('addFoodComparisonModal')"): ev("document.getElementById('addFoodComparisonModal').querySelector('button')?.click()")
    k = ev("loadLibrary().find(e=>/zzq kombucha/i.test(e.name))")
    if not k or k.get('abv') != 0 or k.get('categories') != ['drinks: kombucha'] or k.get('water') != 'yes': f.add('BUG', f'12: alcohol-free own group {k}')
    # plain Add Food afterwards: no drink fields, per visible; cancel resets
    ev("openAddFoodModal()"); page.wait_for_timeout(200)
    if vis('addDrinkBlock') or 'ADD TO LIBRARY' not in ev("document.querySelector('#addFoodModal .save-modal-title').textContent"): f.add('BUG', '13: a plain Add Food shows no drink fields')
    if ev("document.getElementById('addFoodPer').parentNode.style.display === 'none'"): f.add('BUG', '14: per choice is back for foods')
    ev("closeAddFoodModal()"); ev("openAddDrink()"); ev("closeAddFoodModal()"); ev("openAddFoodModal()")
    if vis('addDrinkBlock'): f.add('BUG', '15: cancel resets the drink form')
    ev("closeAddFoodModal()")
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
