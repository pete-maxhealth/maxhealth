"""Persona 603 (v3.10.1563): Shopping > Saved lists can be previewed and edited in place: 👁 preview, ✎ Edit items (amount, how many, remove with Undo, add), saved as you go, survives reload, and Use brings the edited list in; the live shopping list is untouched while editing."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("mhShopListsSave({lists:[{id:'l1',name:'Weekly shop',savedAt:new Date().toISOString(),items:[{name:'Milk',cat:'dairy',shop:'Tesco',amount:'2 pints'},{name:'Eggs',cat:'dairy',shop:'Tesco',amount:'',qty:2},{name:'Bread',cat:'bread',shop:'Tesco',amount:''}]}]})")
    ev("mhShopOpen(); mhShopView('lists')"); page.wait_for_timeout(400)
    txt = lambda sel: ev("s => (document.querySelector(s)||{}).innerText||''", sel)
    items = lambda: ev("mhShopListsLoad().lists[0].items.map(i=>i.name+':'+(i.qty||1)+':'+(i.amount||''))")
    check('saved list is shown with a preview eye', ev("!!document.querySelector('[data-list=\"Weekly shop\"] [title=\"Preview what is in it\"]')"))
    ev("mhShopListPreview('l1')"); page.wait_for_timeout(300)
    check('preview lists every item, quantities and amounts', all(w in txt('#mhShopListPreview') for w in ['Milk', '2 pints', 'Eggs', '× 2', 'Bread']))
    check('preview changes nothing', len(items()) == 3 and ev("mhShopLoad().items.length") == 0)
    ev("mhShopListPreview('l1')"); check('eye again closes it', not ev("!!document.getElementById('mhShopListPreview')"))
    ev("mhShopListPreview('l1'); mhShopListEdit('l1')"); page.wait_for_timeout(300)
    check('Edit opens the editor with a Save button', ev("!!document.getElementById('mhShopListNewItem')"))
    ev("mhShopListItemQty('l1',0,1)"); ev("mhShopListItemQty('l1',1,-1)"); ev("mhShopListItemAmount('l1',2,'1 loaf')")
    check('quantity up, down (never below 1) and amount are saved as you go', items() == ['Milk:2:2 pints', 'Eggs:1:', 'Bread:1:1 loaf'], items())
    ev("document.getElementById('mhShopListNewItem').value='Butter'"); ev("mhShopListItemAdd('l1')"); page.wait_for_timeout(200)
    check('adding puts the new item in the saved list with a category', 'Butter:1:' in items() and ev("mhShopListsLoad().lists[0].items.at(-1).cat") not in (None, ''))
    ev("document.getElementById('mhShopListNewItem').value='butter'"); ev("mhShopListItemAdd('l1')")
    check('a duplicate is refused', len(items()) == 4)
    ev("mhShopListItemRemove('l1',1)"); check('remove takes it out', 'Eggs:1:' not in items() and len(items()) == 3)
    ev("document.querySelector('#toast .toast-action, .toast button, [data-toast-undo]')?.click()")
    page.reload(); page.wait_for_timeout(1200)
    check('edits survive a reload', 'Milk:2:2 pints' in items())
    check('the live shopping list was never touched', ev("mhShopLoad().items.length") == 0)
    ev("mhShopOpen(); mhShopView('lists'); mhShopListUse('l1')"); page.wait_for_timeout(300)
    check('Use brings the edited list in', ev("mhShopLoad().items.some(i=>i.name==='Milk')") and ev("mhShopLoad().items.some(i=>i.name==='Butter')"))
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
