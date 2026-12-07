"""Persona 638 (v3.10.1632): the Drinks card on Today. One tap to add another drink or take one back.
No drinks in the library offers the starter drinks; usual drinks can be chosen (or default to the ones logged most); + logs one library portion (ml amount, kcal, units); a second tap is a second entry;
- takes back the latest entry made from the card and never a meal that merely contains the drink; today's drinks and units line; show/hide, reorder, fold and "?" work and survive a reload; an older saved order gets the card after Water."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("switchTab('today', document.getElementById('maintab-today'))"); page.wait_for_timeout(400)
    rows = lambda: ev("document.getElementById('drinksRows').innerText")
    if not ev("!!document.getElementById('dashSection-drinks')"): f.add('BUG', '1: no Drinks card')
    if 'Add starter drinks' not in rows(): f.add('BUG', f'2: no starter offer with an empty library: {rows()}')
    ev("mhPoolDrinksAddNow()"); page.wait_for_timeout(400)
    if 'Choose your usual drinks' not in rows(): f.add('BUG', f'3: nothing logged yet should invite a choice: {rows()}')
    # choose usual
    ev("mhDrinksChoose()"); page.wait_for_timeout(200)
    ev("document.querySelectorAll('.mhDrinkTick').forEach(c=>{const n=c.parentNode.textContent.trim().toLowerCase(); c.checked=(n==='stella artois (pint)'||n.indexOf('gin and tonic (25')===0)})")
    ev("mhDrinksChooseSave()"); page.wait_for_timeout(300)
    r = rows()
    if 'Stella Artois' not in r or 'Gin and Tonic' not in r: f.add('BUG', f'4: chosen drinks shown: {r}')
    if '568ml' not in r or '4.6%' not in r or '2.6 units' not in r: f.add('BUG', f'5: portion, strength and units on the row: {r}')
    # plus
    n0 = ev("state.todayLog.length")
    ev("mhDrinkPlus(0)"); page.wait_for_timeout(300)
    e = ev("state.todayLog[state.todayLog.length-1]")
    if ev("state.todayLog.length") != n0 + 1 or not e or e['kcal'] != 206 or '568' not in (e['items'][0]['amount'] or ''): f.add('BUG', f'6: + logs one pint: {e}')
    ev("mhDrinkPlus(0)"); page.wait_for_timeout(300)
    if ev("mhDrinkEntries('Stella Artois (Pint)').length") != 2: f.add('BUG', '7: second tap makes a second entry')
    t = rows()
    if 'Today: 2 drinks · 5.2 units' not in t: f.add('BUG', f'8: today line: {t}')
    # minus
    ev("mhDrinkMinus(0)"); page.wait_for_timeout(300)
    if ev("mhDrinkEntries('Stella Artois (Pint)').length") != 1 or 'Today: 1 drink · 2.6 units' not in rows(): f.add('BUG', f'9: minus takes one back: {rows()}')
    ev("mhDrinkMinus(0)"); page.wait_for_timeout(300); ev("mhDrinkMinus(0)"); page.wait_for_timeout(300)
    if ev("mhDrinkEntries('Stella Artois (Pint)').length") != 0: f.add('BUG', '10: minus at zero stays at zero')
    # a drink inside a meal is never removed by minus
    ev("logFoods([{name:'Stella Artois (Pint)',amount:'568ml',kcal:206,protein:2,fat:0,carbs:13},{name:'Peanuts',amount:'30g',kcal:170,protein:7,fat:14,carbs:5}], 'pub snack')"); page.wait_for_timeout(300)
    nm = ev("state.todayLog.length"); ev("mhDrinkMinus(0)"); page.wait_for_timeout(300)
    if ev("state.todayLog.length") != nm: f.add('BUG', '11: minus removed a meal')
    ev("state.todayLog = []; saveState(); mhDrinksRender()")
    # card controls
    ev("mhDrinkPlus(1)"); page.wait_for_timeout(300)
    o0 = ev("getDashboardOrder()"); ev("moveDashboardSection('drinks','up')"); o1 = ev("getDashboardOrder()")
    if o1.index('drinks') != o0.index('drinks') - 1: f.add('BUG', f'12: moves up {o0} {o1}')
    ev("toggleDashboardSectionHidden('drinks')")
    if ev("getComputedStyle(document.getElementById('dashSection-drinks')).display") != 'none': f.add('BUG', '13: hides')
    ev("toggleDashboardSectionHidden('drinks')")
    if ev("getComputedStyle(document.getElementById('dashSection-drinks')).display") == 'none': f.add('BUG', '14: shows again')
    ev("mhCardBody('drinks')")
    if ev("getComputedStyle(document.getElementById('drinksBody')).display") != 'none': f.add('BUG', '15: folds')
    ev("mhCardBody('drinks'); mhCardInfo('drinks')"); page.wait_for_timeout(200)
    if ev("getComputedStyle(document.getElementById('drinksDetail')).display") == 'none': f.add('BUG', '16: the ? opens')
    ev("mhCardInfo('drinks')")
    if 'Drinks' not in ev("(DASHBOARD_SECTION_LABELS.drinks||'')"): f.add('BUG', '17: Filter pill label')
    # an older saved order gets the card after Water
    ev("localStorage.setItem('mh_dashboard_order', JSON.stringify(DEFAULT_DASHBOARD_ORDER.filter(k=>k!=='drinks')))")
    o = ev("getDashboardOrder()")
    if o.index('drinks') != o.index('water') + 1: f.add('BUG', f'18: migration {o}')
    # reload keeps the choice and the entry
    page.reload(); page.wait_for_timeout(1500)
    ev("switchTab('today', document.getElementById('maintab-today'))"); page.wait_for_timeout(500)
    r = rows()
    if 'Gin' not in r or 'Today: 1 drink' not in r: f.add('BUG', f'19: after reload: {r}')
    if not ev("(typeof SITE_SEARCH_SETTINGS!=='undefined')&&SITE_SEARCH_SETTINGS.some(x=>x.key==='dash-drinks')"): f.add('BUG', '20: not findable in search')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
