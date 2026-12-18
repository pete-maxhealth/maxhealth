"""p781 (18 Dec 2026): a bare food name with the shop said AFTER it ("double cream Tesco") is found by Max, the same as "log double cream tesco"."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width':390,'height':700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=sam'); pg.wait_for_timeout(3000)
    ev("(()=>{const L=loadLibrary(); if(!L.some(x=>x.name==='Double cream')) L.push({name:'Double cream',kcal:450,protein:2,carbs:2,fat:47,per:100,unit:'ml'}); saveLibrary(L); return 1})()")
    R = lambda t: ev("(t=>{const o=mhMaxRoute(t); return {pick:o.pick||null, rows:o.rows||null, b:o.bubbles.map(x=>x.text).join(' | ')}})(%s)" % repr(t).replace("'", '"'))
    for t in ['double cream Tesco', 'log double cream Tesco', 'double cream']:
        r = R(t)
        if 'did not catch' in r['b'] or 'could not find' in r['b']: f.add('BUG', f'{t!r}: Max did not find Double cream: {r["b"]}')
        elif not (r['pick'] or r['rows']): f.add('BUG', f'{t!r}: found nothing to open: {r}')
    # v3.10.1873: with several double creams in the library, the bare name lists them all (never auto-picks the exact-named one)
    ev("(()=>{const L=loadLibrary(); for(const n of ['Tesco Double Cream 300ml','Asda Double Cream','Waitrose Double Cream']) if(!L.some(x=>x.name===n)) L.push({name:n,kcal:450,protein:2,carbs:2,fat:47,per:100,unit:'ml'}); saveLibrary(L); return 1})()")
    for t in ['double cream', 'log double cream']:
        rows = ev("(t=>{const o=mhMaxRoute(t); return {p:o.pick||null, r:o.rows||[]}})(%s)" % repr(t).replace("'", '"'))
        if rows['p'] or len(rows['r']) < 4: f.add('BUG', f'{t!r}: should list all 4 double creams, got {rows}')
    r = R('purple elephant tesco')
    if r['pick'] or r['rows']: f.add('BUG', f'nonsense phrase matched a food: {r}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
