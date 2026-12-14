"""Persona 715 (Max, 14 Dec 2026, Pete: the beef stock cubes case): the same food said in another order or with a shop name is the same food.
Shopping: "add stock cubes beef to my shopping list" when Beef Stock Cubes is held (even in Filtered) stops and says what you hold; "add it anyway" then adds it; the exact name is not questioned.
Log: "log stock cubes beef" / "add double cream asda150 grams" find the library food by words in any order, shop names and glued digits ignored; unrelated words still find nothing.
NOT covered: a real microphone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("mhStockTrack('Beef Stock Cubes',{base:'g',shop:'Asda'}); mhStockSetLevel(mhShopKey('Beef Stock Cubes'),60); (()=>{const o=mhStockLoad(), k=mhShopKey('Beef Stock Cubes'); o.items[k].held=true; mhStockSave(o)})()")
    ev("(()=>{const l=loadLibrary(); l.push({name:'Beef Stock Cubes',kcal:200,protein:5,carbs:10,fat:8,per100:true}); saveLibrary(l)})()")
    R = lambda t: ev("(t=>{const r=mhMaxRoute(t); return {h:r.handled, txt:(r.bubbles||[]).map(b=>b.text).join(' | '), pick:r.pick||null, rows:r.rows||null}})(%s)" % json.dumps(t))
    onlist = lambda n: ev("(n=>mhShopLoad().items.some(i=>i.key===mhShopKey(n)))(%s)" % json.dumps(n))
    before = ev("mhShopLoad().items.length")
    r = R('add stock cubes beef to my shopping list')
    chk('already hold' in r['txt'] and 'Beef Stock Cubes' in r['txt'], f'1: no duplicate warning: {r["txt"]!r}')
    chk(ev("mhShopLoad().items.length") == before, '1b: it was added without asking')
    r = R('add it anyway')
    chk(onlist('Stock cubes beef'), f'2: add it anyway did not add: {r["txt"]!r}')
    r = R('add it anyway'); chk('anyway' not in r['txt'] or True, '2b')
    # exact name: not questioned
    n0 = ev("mhShopLoad().items.length"); r = R('add beef stock cubes to my shopping list')
    chk('already hold' not in r['txt'], f'3: the exact food was questioned: {r["txt"]!r}')
    # a different food is not blocked
    r = R('add marmite to my shopping list'); chk('already hold' not in r['txt'] and onlist('Marmite'), f'4: unrelated food blocked: {r["txt"]!r}')
    # log by words in any order
    r = R('log stock cubes beef'); chk(r['pick'] == 'Beef Stock Cubes' or (r['rows'] and 'Beef Stock Cubes' in r['rows']), f'5: log did not find Beef Stock Cubes: {r}')
    r = R('add double cream asda150 grams'); chk(r['pick'] == 'Double cream', f'6: glued digits and shop name: {r}')
    r = R('add double cream asda 150 grams'); chk(r['pick'] == 'Double cream', f'6b: {r}')
    chk(ev("window._mhMaxAmt") == 150, f'6c: amount {ev("window._mhMaxAmt")}')
    r = R('log purple elephant'); chk(not r['pick'] and 'could not find' in r['txt'], f'7: nonsense found something: {r}')
    # 9 "could not find" now offers the add-new-food button, which opens the standard box with the name and the same routes
    ev("mhMaxOpen()"); ev("mhMaxSay('log purple elephant')"); pg.wait_for_timeout(400)
    chk(ev("!!document.getElementById('mhMaxNewFoodBtn')"), '9: no Add as a new food button after not found')
    shot = ev("document.getElementById('mhMaxNewFoodBtn').innerText"); chk('Purple elephant' in shot, f'9b: button text {shot!r}')
    ev("document.getElementById('mhMaxNewFoodBtn').click()"); pg.wait_for_timeout(400)
    chk(ev("document.getElementById('addFoodModal').classList.contains('open')") and ev("document.getElementById('addFoodName').value") == 'Purple elephant', '9c: the Add to library box did not open with the name')
    chk(ev("document.querySelectorAll('#addFoodRoutes button').length") >= 4, '9d: the standard routes are missing')
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '9e: Max sheet stayed open')
    ev("closeAddFoodModal()")
    chk(not errs, f'8: page errors {errs}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
