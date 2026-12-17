"""Persona 769 (v3.10.1859): sync merge engine (pure functions mhSyncPlan / mhSyncApply). Nothing in the app calls them yet (pairing and the preview screen come next).
Checks the rules: newer edit wins, an unedited (ed 0) item never beats a real edit, a deletion only beats an item it is later than, adds, removes, the plan never touches its inputs.
NOT covered: any screen, pairing, real phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); ev = pg.evaluate; errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    H = lambda o: ev("mhSyncItemHash(%s)" % J(o))
    def side(items, ed=None, tomb=None):
        ed = ed or {}; return {'items': items, 'meta': {k: {'ed': ed.get(k, 0), 'h': H(v)} for k, v in items.items()}, 'tomb': tomb or []}
    plan = lambda a, t: ev("mhSyncPlan(%s,%s)" % (J(a), J(t)))
    # 1 add / same / differs
    A = side({'x': {'n': 'Eggs'}}); T = side({'x': {'n': 'Eggs'}, 'y': {'n': 'Milk'}})
    r = plan(A, T); chk(r['add'] == ['y'] and r['same'] == ['x'], f'1: add/same wrong {r}')
    # 2 newer edit wins, older loses, ties keep mine
    A = side({'x': {'n': 'Eggs', 'q': 1}}, {'x': 100}); T = side({'x': {'n': 'Eggs', 'q': 2}}, {'x': 200}); r = plan(A, T); chk(r['update'] == ['x'], f'2a: newer theirs should update {r}')
    r = plan(T, A); chk(r['update'] == [] and r['differs'] == ['x'], f'2b: older theirs must not update {r}')
    A = side({'x': {'q': 1}}, {'x': 100}); T = side({'x': {'q': 2}}, {'x': 100}); r = plan(A, T); chk(r['update'] == [] and r['differs'] == ['x'], f'2c: a tie must keep mine {r}')
    # 3 an unedited item (ed 0) never beats a real edit, and two unedited differing items are only listed
    A = side({'x': {'q': 1}}, {'x': 50}); T = side({'x': {'q': 2}}, {'x': 0}); r = plan(A, T); chk(r['update'] == [], f'3a: ed 0 beat a real edit {r}')
    A = side({'x': {'q': 1}}); T = side({'x': {'q': 2}}); r = plan(A, T); chk(r['update'] == [] and r['differs'] == ['x'], f'3b: two unedited differing items {r}')
    # 4 deletions: they deleted after my last edit -> remove; before -> keep
    A = side({'x': {'q': 1}}, {'x': 100}); T = side({}, {}, [{'id': 'x', 'at': 300}]); r = plan(A, T); chk(r['remove'] == ['x'], f'4a: later deletion should remove {r}')
    T = side({}, {}, [{'id': 'x', 'at': 50}]); r = plan(A, T); chk(r['remove'] == [], f'4b: earlier deletion must not remove an edited-later item {r}')
    A = side({'x': {'q': 1}}); T = side({}, {}, [{'id': 'x', 'at': 5}]); r = plan(A, T); chk(r['remove'] == ['x'], f'4c: any deletion beats an unedited (ed 0) item {r}')
    # 5 my deletion keeps a returning item away, unless they edited it later
    A = side({}, {}, [{'id': 'y', 'at': 300}]); T = side({'y': {'n': 'Milk'}}, {'y': 200}); r = plan(A, T); chk(r['skipped'] == ['y'] and r['add'] == [], f'5a: my later deletion should skip it {r}')
    T = side({'y': {'n': 'Milk'}}, {'y': 400}); r = plan(A, T); chk(r['add'] == ['y'], f'5b: their later edit should bring it back {r}')
    # 6 apply: result, stamps, tombstones, inputs untouched
    A = side({'x': {'q': 1}, 'z': {'q': 9}}, {'x': 100, 'z': 10}); T = side({'x': {'q': 2}, 'y': {'n': 'Milk'}}, {'x': 200, 'y': 150}, [{'id': 'z', 'at': 500}])
    A0, T0 = J(A), J(T); out = ev("(()=>{const a=%s,t=%s,pl=mhSyncPlan(a,t);return {pl, out: mhSyncApply(a,t,pl), a:JSON.stringify(a), t:JSON.stringify(t)};})()" % (A0, T0))
    o = out['out']; chk(o['items'] == {'x': {'q': 2}, 'y': {'n': 'Milk'}}, f'6a: applied items wrong {o["items"]}')
    chk(o['meta']['x']['ed'] == 200 and o['meta']['y']['ed'] == 150 and 'z' not in o['meta'], f'6b: stamps wrong {o["meta"]}'); chk(any(t['id'] == 'z' and t['at'] == 500 for t in o['tomb']), f'6c: removed item not remembered {o["tomb"]}')
    chk(json.loads(out['a']) == A and json.loads(out['t']) == T, '6d: a plan or apply changed its inputs')
    # 7 applying the same plan twice and re-planning gives nothing left to do
    r = ev("(()=>{const a=%s,t=%s;const o=mhSyncApply(a,t,mhSyncPlan(a,t));const p2=mhSyncPlan(o,t);return p2;})()" % (A0, T0))
    chk(not (r['add'] or r['update'] or r['remove']), f'7: after applying, a second plan still wants changes {r}')
    chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
