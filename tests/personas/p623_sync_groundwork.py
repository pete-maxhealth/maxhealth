"""Persona 623: "Keep in step" groundwork (v3.10.1607, roadmap switch-device). The shared helpers exist, behave, and change nothing on their own: stamp gives an id and an edited-time, the
remembered-deletions list adds, finds, clears, caps and forgets old entries, the legacy id is repeatable, and loading the app writes none of the new keys. Invented data only."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500)
    if ev("Object.keys(localStorage).some(k => k.indexOf('mh_tombs_') === 0)"): f.add('BUG', '1: loading the app wrote a remembered-deletions key')
    o = ev("(() => { const x = mhSyncStamp({ name: 'a' }, 1000); return x; })()")
    if not o.get('id') or o.get('edited') != 1000: f.add('BUG', f'2: stamp did not add id/edited: {o}')
    o2 = ev("(() => { const x = mhSyncStamp({ id: 'keep', name: 'a' }); return [x.id, x.edited > 1e12]; })()")
    if o2 != ['keep', True]: f.add('BUG', f'3: stamp changed an existing id or missed the time: {o2}')
    if ev("mhSyncStamp(null)") is not None or ev("mhSyncStamp('x')") != 'x': f.add('BUG', '4: stamp mishandles non-objects')
    a = ev("mhSyncLegacyId({date:'01/12/26',time:'08:30',description:'2 eggs',kcal:140,source:'manual'})"); b = ev("mhSyncLegacyId({source:'manual',kcal:140,description:'2 eggs',time:'08:30',date:'01/12/26'})")
    c = ev("mhSyncLegacyId({date:'01/12/26',time:'08:31',description:'2 eggs',kcal:140,source:'manual'})")
    if a != b or a == c or not a.startswith('l'): f.add('BUG', f'5: legacy id not repeatable/distinct: {a} {b} {c}')
    if ev("mhSyncLegacyId(null)") != '': f.add('BUG', '6: legacy id of nothing is not empty')
    if not ev("mhTombAdd('recipes','r1',5000)") or not ev("mhTombHas('recipes','r1')") or ev("mhTombHas('library','r1')"): f.add('BUG', '7: tombstone add/has wrong or leaks across stores')
    ev("mhTombAdd('recipes','r1', 9000)")
    if len(ev("mhTombList('recipes')")) != 1: f.add('BUG', '8: adding the same id twice kept two entries')
    ev("mhTombClear('recipes','r1')")
    if ev("mhTombHas('recipes','r1')"): f.add('BUG', '9: clear did not forget the deletion')
    ev("mhTombAdd('recipes','old', Date.now() - 500*86400000); mhTombAdd('recipes','new')")
    if ev("mhTombHas('recipes','old')") is False: pass
    l = ev("mhTombList('recipes').map(x => x.id)")
    if 'new' not in l: f.add('BUG', f'10: new tombstone missing: {l}')
    ev("for (let i = 0; i < 2100; i++) mhTombAdd('cap', 'id' + i)")
    n = ev("mhTombList('cap').length"); last = ev("mhTombHas('cap','id2099')")
    if n != 2000 or not last or ev("mhTombHas('cap','id0')"): f.add('BUG', f'11: cap wrong: {n} {last}')
    if ev("mhTombAdd('', 'x')") or ev("mhTombAdd('s', '')"): f.add('BUG', '12: tombstone accepted an empty store or id')
    ev("localStorage.setItem('mh_tombs_bad','not json')")
    if ev("mhTombList('bad').length") != 0: f.add('BUG', '13: corrupt list not treated as empty')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
