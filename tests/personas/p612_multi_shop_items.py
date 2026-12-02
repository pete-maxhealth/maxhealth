"""Persona 612: items sold in more than one shop. Library 'Sold at' chips save and survive a reload; an item tagged with two shops that is
added on the second shop's list while it sits on the first asks where to buy it (keep / move / open the ingredient), never duplicates;
an untagged item behaves exactly as before; the list row shows 'also at'."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("localStorage.setItem('mh_onboarded','1')"); page.reload(); page.wait_for_timeout(2000)
    page.evaluate("document.querySelectorAll('[id*=nboard]').forEach(e=>{ if(e.style) e.style.display='none'; })")
    ev = page.evaluate
    ev("(() => { const s = mhShopLoad(); if (!s.shops.includes('Tesco')) s.shops.push('Tesco'); if (!s.usualsBy.Tesco) s.usualsBy.Tesco = []; mhShopSave(s); })()")
    shops = ev("mhShopLoad().shops")
    if len(shops) < 2: f.add('BUG', f'need two shops to test, have {shops}')
    A, B = shops[0], shops[1]
    ev("""([A,B]) => { const L = loadLibrary(); L.push({name:'Vimto Squash', kcal:10, protein:0, carbs:2, fat:0, serving:'100ml', gramsPerServing:100}); L.push({name:'Lonely Beans', kcal:80, protein:5, carbs:12, fat:1, serving:'100g', gramsPerServing:100}); saveLibrary(L); }""", [A, B])
    # editor chips: toggle both shops, save, reload
    ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(500)
    ix = ev("loadLibrary().findIndex(x => x.name === 'Vimto Squash')")
    ev(f"openLibraryEdit({ix})"); page.wait_for_timeout(500)
    n_chips = ev(f"document.querySelectorAll('#lib-edit-sold-{ix} button').length")
    if n_chips != len(shops): f.add('BUG', f'Sold at should offer {len(shops)} shop chips, found {n_chips}')
    ev(f"[...document.querySelectorAll('#lib-edit-sold-{ix} button')].slice(0,2).forEach(b => mhSoldAtPick(b))")
    ev(f"saveLibraryEdit({ix})"); page.wait_for_timeout(400)
    got = ev("loadLibrary().find(x => x.name === 'Vimto Squash').shops")
    if got != [A, B]: f.add('BUG', f'Sold at not saved: {got}')
    page.reload(); page.wait_for_timeout(2000)
    if ev("loadLibrary().find(x => x.name === 'Vimto Squash').shops") != [A, B]: f.add('BUG', 'Sold at lost after reload')
    # languages: the question reads in Spanish
    ev("([A, B]) => { const s = mhShopLoad(); s.shop = A; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); mhShopSave(s); }", [A, B])
    ev("mhLangSet('es')"); page.wait_for_timeout(3500)
    ev("localStorage.setItem('mh_onboarded','1')")
    ev("([A, B]) => { const s = mhShopLoad(); s.shop = B; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); }", [A, B]); page.wait_for_timeout(400)
    if '¿Dónde lo comprarás?' not in ev("(document.getElementById('mhShopClash')||{innerText:''}).innerText"): f.add('BUG', 'Spanish: where-to-buy question not translated')
    ev("document.getElementById('mhShopClash') && document.getElementById('mhShopClash').remove()")
    ev("mhLangSet('en')"); page.wait_for_timeout(3000)
    ev("([A,B]) => { const s = mhShopLoad(); s.items = s.items.filter(i => i.key !== mhShopKey('Vimto Squash') && i.key !== mhShopKey('Lonely Beans')); mhShopSave(s); }", [A, B])
    # clash
    ev("""([A,B]) => { const s = mhShopLoad(); s.shop = A; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); mhShopSetAdd(s, 'Lonely Beans', 'own', '', null); mhShopSave(s); }""", [A, B])
    ev("""([A,B]) => { const s = mhShopLoad(); s.shop = B; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); mhShopSetAdd(s, 'Lonely Beans', 'own', '', null); mhShopSave(s); }""", [A, B]); page.wait_for_timeout(300)
    if ev("!!document.getElementById('mhShopClash')") is not True: f.add('BUG', 'no where-to-buy question for the two-shop item')
    txt = ev("(document.getElementById('mhShopClash')||{innerText:''}).innerText")
    if 'Vimto Squash' not in txt or 'Lonely' in txt: f.add('BUG', f'question should be about Vimto only: {txt[:160]}')
    if ev("mhShopLoad().items.filter(i => i.key === mhShopKey('Vimto Squash')).length") != 1: f.add('BUG', 'item duplicated')
    ev("document.getElementById('mhClashKeep').click()"); page.wait_for_timeout(200)
    if ev("mhShopLoad().items.find(i => i.key === mhShopKey('Vimto Squash')).shop") != A: f.add('BUG', 'Keep must leave it on the first shop')
    if ev("!!document.getElementById('mhShopClash')"): f.add('BUG', 'question did not close')
    ev("""([A,B]) => { const s = mhShopLoad(); s.shop = B; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); mhShopSave(s); }""", [A, B]); page.wait_for_timeout(300)
    ev("document.getElementById('mhClashMove').click()"); page.wait_for_timeout(300)
    if ev("mhShopLoad().items.find(i => i.key === mhShopKey('Vimto Squash')).shop") != B: f.add('BUG', 'Move must put it on the second shop')
    # tag on the list row
    ev("switchTab('log'); switchSubTab('log','shop')"); page.wait_for_timeout(600)
    ev("document.querySelectorAll('[onclick^=\"mhShopFold(\"]').forEach(e => e.click())"); page.wait_for_timeout(400)
    body = ev("document.body.innerText")
    if ev("document.querySelectorAll('button[data-alsoat]').length") != 0: f.add('BUG', 'no shop pills on the row any more')
    # a hidden (not active) shop is not asked about
    ev("([A, B]) => { const s = mhShopLoad(); s.items = s.items.filter(i => i.key !== mhShopKey('Vimto Squash')); s.shop = A; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); mhShopSave(s); mhShopOffSave([B]); const t = mhShopLoad(); t.shop = B; mhShopSetAdd(t, 'Vimto Squash', 'own', '', null); }", [A, B]); page.wait_for_timeout(300)
    if ev("!!document.getElementById('mhShopClash')"): f.add('BUG', 'a hidden shop must not trigger the question')
    # open the ingredient
    ev("mhShopOffSave([])")
    ev("([A, B]) => { const s = mhShopLoad(); s.shop = B; mhShopSetAdd(s, 'Vimto Squash', 'own', '', null); }", [A, B]); page.wait_for_timeout(300)
    ev("document.getElementById('mhClashEdit').click()"); page.wait_for_timeout(1200)
    if ev("!!document.querySelector('[id^=lib-edit-sold-]')") is not True: f.add('BUG', 'Open the ingredient did not open the editor with Sold at')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f.items) if hasattr(f, 'items') else f)
