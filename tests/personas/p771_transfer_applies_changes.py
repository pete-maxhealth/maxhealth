"""Persona 771 (v3.10.1861): a phone-to-phone transfer can bring over the other phone's newer edits and removals for the shopping list and recipes, only when the person ticks the box
(default off), links matching items by id, gives them the other phone's edited-time, and Undo puts everything back including the sync notes.
Two separate phones (browser contexts) on one server. NOT covered: the QR / code / file carriers end to end (they carry the same pack; p338 p508 p510 still pass), stock and library
removals (not built), a real phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
REC = lambda i, n, sv: {'id': i, 'name': n, 'servings': sv, 'ingredients': [{'name': n + ' base', 'amount': '2', 'kcal': 100, 'protein': 5, 'carbs': 5, 'fat': 5}]}
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    def phone():
        pg = b.new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); pg.evaluate("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()"); return pg
    A, B = phone(), phone(); a, bb = A.evaluate, B.evaluate
    for q in (a, bb): q("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    # phone A: list Eggs, Milk, Jam; recipes r1, r2
    a("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s); mhShopSetAdd(s,'Eggs','manual'); mhShopSetAdd(s,'Milk','manual'); mhShopSetAdd(s,'Jam','manual'); mhShopSave(s);})()")
    a("saveRecipes(%s)" % J([REC('r1', 'Omelette', 2), REC('r2', 'Frittata', 2)]))
    # phone B: has its own Jam (a different id)
    bb("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s); mhShopSetAdd(s,'Jam','manual'); mhShopSave(s);})()")
    pk1 = a("mhxCollect({list:true, recipes:true})")
    pl1 = bb("mhxPlan(%s)" % J(pk1)); chk(pl1['list']['add'] and len(pl1['list']['add']) == 2, f'1: first transfer should add Eggs and Milk {pl1["list"]["add"]}')
    r1 = bb("mhxApply(%s)" % J(pl1)); chk(not r1.get('failed'), f'2: first apply failed {r1}')
    ids = lambda q: {i['name']: i['id'] for i in q("mhShopLoad().items")}; idA, idB = ids(a), ids(bb)
    chk(idA['Eggs'] == idB['Eggs'] and idA['Jam'] != idB['Jam'], f'3: Eggs should arrive with its id, B\'s own Jam keep its own {idA} {idB}')
    # A edits and deletes
    A.wait_for_timeout(80)
    a("(()=>{const s=mhShopLoad(); s.items.find(i=>i.name==='Eggs').amount='12'; s.items=s.items.filter(i=>i.name!=='Milk'); mhShopSave(s);})()")
    a("saveRecipes(JSON.parse(localStorage.getItem('mh_recipes')).filter(r=>r.id!=='r2').map(r=>r.id==='r1'?Object.assign(r,{servings:4}):r))")
    pk2 = a("mhxCollect({list:true, recipes:true})")
    pl2 = bb("mhxPlan(%s)" % J(pk2)); ls, rs = pl2['list'].get('sync'), pl2['recipes'].get('sync')
    chk(ls and [u['name'] for u in ls['update']] == ['Eggs'] and [x['name'] for x in ls['remove']] == ['Milk'] and len(ls['align']) == 1 and ls['on'] is False, f'4: shopping sync wrong {ls and {k: v for k, v in ls.items() if k != "stamp"}}')
    chk(rs and [u['name'] for u in rs['update']] == ['Omelette'] and [x['name'] for x in rs['remove']] == ['Frittata'] and rs['on'] is False, f'5: recipes sync wrong {rs and {k: v for k, v in rs.items() if k != "stamp"}}')
    # old sender: no notes -> nothing
    old = dict(pk2); old.pop('sync'); plo = bb("mhxPlan(%s)" % J(old)); chk(plo['list'].get('sync') is None and plo['recipes'].get('sync') is None, '6: a pack without notes offered changes')
    # unticked: nothing changes
    before = bb("({l:localStorage.getItem('mh_shopping_v1'), r:localStorage.getItem('mh_recipes'), m:localStorage.getItem('mh_sync_meta'), t:localStorage.getItem('mh_sync_tomb')})")
    bb("mhxApply(%s)" % J(pl2)); after = bb("({l:localStorage.getItem('mh_shopping_v1'), r:localStorage.getItem('mh_recipes')})")
    chk(after['l'] == before['l'] and after['r'] == before['r'], '7: applying without the tick changed the lists')
    # the review screen shows the tick, and ticking sets the flag
    bb("mhxOpenWith(%s)" % J(pl2)); B.wait_for_timeout(200); txt = B.inner_text('#mhXferOverlay')
    chk('Also bring over' in txt and 'Milk' in txt and 'Frittata' in txt and 'Left as yours unless you tick this' in txt, f'8: review lacks the tick line {txt[:300]!r}')
    boxes = B.query_selector_all('#mhXferOverlay input[type=checkbox]'); chk(len(boxes) >= 2, f'9: expected a tick box for each of list and recipes, found {len(boxes)}')
    for bx in boxes: bx.check()
    chk(bb("_mhx.plan.list.sync.on && _mhx.plan.recipes.sync.on"), '10: ticking did not set the flags'); chk(B.query_selector('#mhXferOverlay button:has-text("Add to this phone")') is not None, '11: the apply button is missing')
    # apply ticked
    pl2 = bb("_mhx.plan"); r2 = bb("mhxApply(_mhx.plan)"); chk(not r2.get('failed') and r2['listChanged'] == 1 and r2['listRemoved'] == 1 and r2['recipesChanged'] == 1 and r2['recipesRemoved'] == 1, f'12: apply result {r2}')
    items = bb("mhShopLoad().items"); nm = {i['name']: i for i in items}; chk('Milk' not in nm and nm['Eggs']['amount'] == '12', f'13: B list wrong {[i["name"] for i in items]} {nm.get("Eggs")}')
    chk(nm['Jam']['id'] == idA['Jam'], '14: Jam did not take A\'s id'); rec = {r['id']: r for r in bb("JSON.parse(localStorage.getItem('mh_recipes'))")}; chk(set(rec) == {'r1'} and rec['r1']['servings'] == 4, f'15: B recipes wrong {list(rec)}')
    ma = a("JSON.parse(localStorage.getItem('mh_sync_meta')).shopping"); mb = bb("JSON.parse(localStorage.getItem('mh_sync_meta')).shopping"); chk(mb[idA['Eggs']]['ed'] == ma[idA['Eggs']]['ed'] and mb[idA['Eggs']]['ed'] > 0, f'16: Eggs did not take A\'s edited-time {mb.get(idA["Eggs"])} vs {ma.get(idA["Eggs"])}')
    ta = [t for t in a("JSON.parse(localStorage.getItem('mh_sync_tomb')).shopping") if t['id'] == idA['Milk']]; tb = [t for t in bb("JSON.parse(localStorage.getItem('mh_sync_tomb')).shopping") if t['id'] == idA['Milk']]
    chk(ta and tb and ta[0]['at'] == tb[0]['at'], f'17: Milk deletion not remembered at A\'s time {ta} {tb}'); chk(idB['Jam'] not in [t['id'] for t in bb("JSON.parse(localStorage.getItem('mh_sync_tomb')).shopping")], '18: the replaced Jam id left a deletion behind')
    # nothing left to do, either way round
    pl3 = bb("mhxPlan(%s)" % J(pk2)); chk(pl3['list'].get('sync') is None and pl3['recipes'].get('sync') is None, f'19: after applying, a second transfer still offers changes {pl3["list"].get("sync")}')
    pkB = bb("mhxCollect({list:true, recipes:true})"); pla = a("mhxPlan(%s)" % J(pkB)); chk(pla['list'].get('sync') is None and pla['recipes'].get('sync') is None, f'20: sending B back offered A changes {pla["list"].get("sync")}')
    # undo puts everything back, notes included
    bb("mhxUndo()"); B.wait_for_timeout(300); un = bb("({l:localStorage.getItem('mh_shopping_v1'), r:localStorage.getItem('mh_recipes'), m:localStorage.getItem('mh_sync_meta'), t:localStorage.getItem('mh_sync_tomb')})")
    chk(any(i['name'] == 'Milk' for i in json.loads(un['l'])['items']) and json.loads(un['l'])['items'][0] is not None, '21: undo did not bring Milk back')
    chk(un['m'] == before['m'] and un['t'] == before['t'], '22: undo did not restore the sync notes exactly')
    chk('r2' in [r['id'] for r in json.loads(un['r'])], '23: undo did not bring the removed recipe back')
    chk(not errs, f'24: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
