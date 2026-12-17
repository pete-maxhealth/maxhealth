"""Persona 766 (v3.10.1856): sync groundwork. Recipes and cupboards (stock) note when an item was last changed and remember deletions, in side keys only.
The items themselves must be byte-for-byte what they were (exports, backups, AI see no change).
NOT covered: any merge or pairing (not built); the shopping list, library, log (no ids yet, step 2 of the plan); real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(2000)
    meta = lambda: ev("JSON.parse(localStorage.getItem('mh_sync_meta')||'{}')"); tomb = lambda: ev("JSON.parse(localStorage.getItem('mh_sync_tomb')||'{}')")
    R = lambda i, n, k=100: {'id': i, 'name': n, 'servings': 2, 'ingredients': [{'name': 'Egg', 'amount': '2', 'kcal': k, 'protein': 12, 'carbs': 1, 'fat': 10}]}
    ev("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    ev("saveRecipes([%s,%s])" % (__import__('json').dumps(R('r1', 'Omelette')), __import__('json').dumps(R('r2', 'Frittata'))))
    m = meta().get('recipes', {})
    chk(set(m) == {'r1', 'r2'} and all(v['ed'] == 0 for v in m.values()), f'1: first save should list both recipes as already-there (ed 0): {m}')
    chk(not tomb().get('recipes'), '2: a first save made tombstones')
    # no change -> nothing changes (same edited-time)
    ev("saveRecipes(JSON.parse(localStorage.getItem('mh_recipes')))"); chk(meta()['recipes']['r1'] == m['r1'], '3: saving unchanged recipes changed their stamps')
    # edit one -> only that one gets an edited-time
    ev("(()=>{const r=JSON.parse(localStorage.getItem('mh_recipes')); r[0].servings=4; saveRecipes(r);})()")
    m2 = meta()['recipes']; chk(m2['r1']['ed'] > 0 and m2['r1']['h'] != m['r1']['h'], f'4: edited recipe not stamped {m2}'); chk(m2['r2'] == m['r2'], '5: untouched recipe was re-stamped')
    # delete -> tombstone; re-add -> tombstone dropped
    ev("(()=>{const r=JSON.parse(localStorage.getItem('mh_recipes')); saveRecipes(r.filter(x=>x.id!=='r2'));})()")
    t = tomb().get('recipes', []); chk(len(t) == 1 and t[0]['id'] == 'r2' and t[0]['at'] > 0, f'6: deleted recipe not remembered {t}'); chk('r2' not in meta()['recipes'], '7: deleted recipe still in meta')
    ev("(()=>{const r=JSON.parse(localStorage.getItem('mh_recipes')); r.push(%s); saveRecipes(r);})()" % __import__('json').dumps(R('r2', 'Frittata')))
    chk(not tomb().get('recipes'), f'8: re-added recipe still has a tombstone {tomb()}'); chk(meta()['recipes']['r2']['ed'] > 0, '9: re-added recipe not stamped as new')
    # the recipes themselves carry no extra fields
    chk(all(set(x) == {'id', 'name', 'servings', 'ingredients'} for x in ev("JSON.parse(localStorage.getItem('mh_recipes'))")), '10: recipe objects gained fields')
    # stock
    ev("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    ev("(()=>{mhStockTrack('Butter',{base:'g',pack:250,serving:10,shop:''}); mhStockTrack('Cheese',{base:'g',pack:200,serving:30,shop:''});})()")
    sm = meta().get('stock', {}); chk(set(sm) >= {'butter', 'cheese'}, f'11: stock not tracked {list(sm)}')
    ev("(()=>{const o=mhStockLoad(); o.items.cheese.level=150; mhStockSave(o);})()"); sm2 = meta()['stock']; chk(sm2['cheese']['h'] != sm['cheese']['h'] and sm2['cheese']['ed'] > 0, '12: stock level change not stamped'); chk(sm2['butter']['h'] == sm['butter']['h'], '13: untouched stock item re-stamped')
    ev("(()=>{const o=mhStockLoad(); delete o.items.butter; mhStockSave(o);})()"); chk(any(x['id'] == 'butter' for x in tomb().get('stock', [])), '14: removed stock item not remembered')
    # a broken store never breaks saving
    ev("localStorage.setItem('mh_sync_meta','not json'); saveRecipes([%s])" % __import__('json').dumps(R('r9', 'X'))); chk(ev("JSON.parse(localStorage.getItem('mh_recipes')).length") == 1, '15: a damaged sync note stopped recipes saving')
    chk(not errs, f'16: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
