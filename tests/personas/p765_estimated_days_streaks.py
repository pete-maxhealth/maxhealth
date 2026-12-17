"""Persona 765 (v3.10.1855): estimated (worked-out) days do not count in, or break, the carb streak, and do not count as logged days.
NOT covered: reports / clinician share / AI context labelling of estimated days (not built yet); real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      state.todayLog=[]; const H=[]; for(let n=1;n<=6;n++){H.push({date:iso(n),mode:'standard',log:[{id:n,time:'12:00',description:'x',kcal:1800,protein:100,carbs:10,fat:120}],totals:{kcal:1800,protein:100,carbs:10,fat:120,fibre:0}});}
      state.history=H; saveState&&saveState(); window._iso=iso;})()""")
    k0 = ev("calcKetosisStreak()"); l0 = ev("calcLoggingStreak()")
    # day 3 becomes an estimate with high carbs: must not break the carb streak, must break the logging run
    ev("(()=>{const d=state.history.find(x=>x.date===_iso(3)); d.estimated=true; d.totals.carbs=500; d.log[0].carbs=500;})()")
    k1 = ev("calcKetosisStreak()"); l1 = ev("calcLoggingStreak()")
    chk(k1 == k0 - 1, f'1: estimated day changed the carb streak wrongly ({k0} -> {k1}, expected one fewer, the skipped day)')
    chk(l1 == 2, f'2: logging streak should stop at the estimated day (got {l1}, was {l0})')
    # the same day as a REAL over-ceiling day does break it
    ev("(()=>{const d=state.history.find(x=>x.date===_iso(3)); delete d.estimated;})()")
    k2 = ev("calcKetosisStreak()"); chk(k2 == k0 - 4 or k2 < k1, f'3: a real over-ceiling day no longer breaks the streak ({k2})')
    chk(not errs, f'4: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
