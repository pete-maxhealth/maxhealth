"""Persona 770 (v3.10.1860): the transfer pack carries the edited-time and deleted notes (sync) for the pantry stores that are sent, and the receiving side keeps only a cleaned copy (plan.sync).
Old senders (no sync field) and a hostile pack must not break anything; the visible review (plan.stock/list/recipes/library) is unchanged.
NOT covered: using the notes to merge (next piece), the QR / code / file carriers end to end, real phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); ev = pg.evaluate; errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(2000)
    ev("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    ev("saveRecipes([{id:'r1',name:'Omelette',servings:2,ingredients:[{name:'Egg',amount:'2',kcal:100,protein:12,carbs:1,fat:10}]},{id:'r2',name:'Frittata',servings:2,ingredients:[{name:'Egg',amount:'3',kcal:150,protein:18,carbs:1,fat:15}]}])")
    ev("saveRecipes(JSON.parse(localStorage.getItem('mh_recipes')).filter(r=>r.id!=='r2'))")   # r2 deleted -> remembered
    ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s); mhShopSetAdd(s,'Eggs','manual'); mhShopSave(s);})()")
    pk = ev("mhxCollect({recipes:true, list:true})")
    chk(set(pk.get('sync', {})) == {'recipes', 'shopping'}, f'1: pack should carry notes for the stores sent only: {list(pk.get("sync", {}))}')
    chk('r1' in pk['sync']['recipes']['meta'] and any(t['id'] == 'r2' for t in pk['sync']['recipes']['tomb']), f'2: recipe stamp or deletion missing {pk["sync"]["recipes"]}')
    chk(len(pk['sync']['shopping']['meta']) == 1, f'3: shopping stamp missing {pk["sync"]["shopping"]}')
    chk('sync' not in ev("mhxCollect({history:true})"), '4: a pack with no pantry store carried notes')
    # receiving: cleaned copy on the plan, visible review unchanged
    pl = ev("mhxPlan(%s)" % J(pk)); chk(pl is not None and pl['sync']['recipes']['meta'].get('r1', {}).get('ed') is not None and pl['sync']['recipes']['tomb'][0]['id'] == 'r2', f'5: plan.sync not built {pl and pl.get("sync")}')
    old = dict(pk); old.pop('sync'); pl2 = ev("mhxPlan(%s)" % J(old)); chk(pl2 is not None and pl2['sync'] == {}, f'6: a pack from an older app should give an empty plan.sync {pl2 and pl2.get("sync")}')
    chk(all(pl[k] == pl2[k] for k in ('stock', 'list', 'recipes', 'library')), '7: the notes changed the visible review')
    # hostile
    bad = dict(pk); bad['sync'] = {'recipes': {'meta': {'__proto__': {'ed': 1, 'h': 'x'}, 'a' * 500: {'ed': 5, 'h': 'y' * 100}, 'ok': {'ed': -3, 'h': 7}, 'z': 'str'}, 'tomb': [{'id': 'q', 'at': 'now'}, {'id': 'w', 'at': 99}, 'junk', None]}, 'evil': {'meta': {'a': {'ed': 1}}}, 'shopping': 'nope', 'library': {'meta': [], 'tomb': {}}}
    pl3 = ev("(()=>{const r=mhxPlan(%s); return {s: r && r.sync, proto: ({}).ed, keys: r && Object.keys(r.sync)};})()" % J(bad))
    s3 = pl3['s']; chk(s3 is not None and 'evil' not in s3 and 'shopping' not in s3, f'8: unknown store or a non-object store was kept {list(s3 or {})}')
    rm = s3['recipes']['meta'] if s3 and 'recipes' in s3 else {}
    chk(len(rm) == 2 and 'ok' in rm and rm['ok'] == {'ed': 0, 'h': '7'} and ('a' * 80) in rm and all(len(k) <= 80 for k in rm), f'9: meta not cleaned {list(rm)[:4]}')
    chk(s3 and s3['recipes']['tomb'] == [{'id': 'w', 'at': 99}], f'10: tombs not cleaned {s3 and s3["recipes"]["tomb"]}'); chk(pl3['proto'] is None, '11: a hostile __proto__ key polluted Object')
    chk(s3 and s3['library'] == {'meta': {}, 'tomb': []}, f'12: bad library notes not emptied {s3 and s3.get("library")}')
    # a nonsense sync value never breaks the plan
    for v in ('"x"', '5', 'null', '[]'): chk(ev("mhxPlan(Object.assign(%s,{sync:%s}))" % (J(old), v)) is not None, f'13: sync={v} broke the plan')
    chk(not errs, f'14: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
