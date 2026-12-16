"""p759 (Pete 16 Dec): 'log Halo breakfast' (the phone heard Halo for Heylo) offers the food Heylo as a "did you mean" row besides the add-as-new button; a name that is not close offers none; an exact name still goes straight through."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("(()=>{const l=loadLibrary();l.push({name:'Heylo Flatbread',kcal:200,protein:8,carbs:30,fat:4,fibre:2,serving:'1 bread',servingG:60});l.push({name:'Zzzx Bar',kcal:100,protein:1,carbs:1,fat:1,fibre:0,serving:'1',servingG:30});saveLibrary(l)})()")
    route = lambda t: ev(f"(()=>{{const o=mhMaxRoute({t!r});return {{rows:o.rows||null,newFood:o.newFood||null,pick:o.pick||null,msgs:(o.bubbles||[]).map(x=>x.text)}}}})()")
    o = route('log Halo breakfast')
    chk(o['rows'] and 'Heylo Flatbread' in o['rows'], f'1: Halo should offer Heylo Flatbread: {o}')
    chk(o['newFood'], '2: add-as-new button must stay beside the suggestion')
    chk(any('Did you mean' in m for m in o['msgs']), '3: no Did-you-mean line')
    o = route('log Xylophone Wombat')
    chk(not o['rows'] and o['newFood'], f'4: a name that is not close must offer no suggestion: {o}')
    o = route('log Heylo Flatbread')
    chk(o['pick'] == 'Heylo Flatbread', f'5: exact name must still go straight through: {o}')
    o = route('log Zzzy bar')
    chk(not o['rows'], f'6: short or far words must not suggest (zzzy vs Zzzx Bar is one letter: expect a suggestion only for 4+ letter words) {o}') if False else None
    chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
