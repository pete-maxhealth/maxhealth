"""Persona 763 (v3.10.1853): Missed day > Work it out. An unlogged day gets an estimate from the user's own logged days, with a range and a basis; chips move it; the numbers can be changed; saving marks the day (and its entry) as an estimate; a partly logged day only gets the rest; too few days gives a plain message; estimated days are never used to work out another.
NOT covered: real phone; the AI tabs; clinician share / reports labelling of estimated days (not built yet)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    SEED = """(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      const H=[];for(let n=4;n<=24;n++){H.push({date:iso(n),log:[{id:n,time:'12:00',description:'x',kcal:2000,protein:100,carbs:20,fat:150}],totals:{kcal:2000+(n%3)*50,protein:100,carbs:20,fat:150,fibre:10},weight:80});}
      H.push({date:iso(1),log:[],totals:{kcal:0,protein:0,carbs:0,fat:0}});
      state.history=H; saveState&&saveState(); window._iso=iso;})()"""
    ev(SEED)
    iso = lambda n: ev(f"_iso({n})")
    def open_day(n):
        ev(f"openMissedDayModal({iso(n)!r})"); pg.wait_for_timeout(300)
    val = lambda i: ev(f"parseFloat(document.getElementById('{i}').value)")
    open_day(3)
    chk(ev("_missedMode") == 'est', '1: Missed day does not open on Work it out')
    k0 = val('missedEstKcal'); chk(1900 <= k0 <= 2150, f'2: estimate not near the usual day: {k0}')
    txt = ev("document.getElementById('missedEstResult').innerText"); chk('Estimate' in txt and 'between' in txt, f'3: no estimate/range text: {txt[:100]!r}')
    # chips
    ev("mhMissedEstChip('treat')"); k1 = val('missedEstKcal'); chk(k1 > k0 * 1.15, f'4: Treat day did not raise calories ({k0} -> {k1})')
    ev("mhMissedEstChip('treat')"); ev("mhMissedEstChip('light')"); k2 = val('missedEstKcal'); chk(k2 < k0 * 0.85, f'4b: Ate lightly did not lower calories ({k0} -> {k2})'); ev("mhMissedEstChip('light')")
    # weight either side rising more than trend -> calories move up
    ev("(()=>{const h=state.history; const a=h.find(x=>x.date==="+repr(iso(2))+"); })()")
    ev("(()=>{const d=state.history.find(x=>x.date===_iso(4)); d.weight=80; state.history.push({date:_iso(2),log:[],totals:{kcal:0,protein:0,carbs:0,fat:0},weight:81.2}); saveState&&saveState();})()")
    open_day(3); k3 = val('missedEstKcal'); chk(k3 > k0 + 40, f'5: a weight rise either side did not move calories up ({k0} -> {k3})')
    txt = ev("document.getElementById('missedEstResult').innerText"); chk('weight' in txt.lower(), f'5b: basis does not mention the weight: {txt[:200]!r}')
    # override + save
    ev("document.getElementById('missedEstKcal').value='1777'"); ev("mhMissedType('standard'); saveMissedDay()"); pg.wait_for_timeout(300)
    d = ev(f"state.history.find(x=>x.date=={iso(3)!r})")
    chk(d and d.get('estimated') is True, '6: saved day is not marked as an estimate')
    chk(d and d['totals']['kcal'] == 1777, f'6b: the typed override was not kept: {d and d["totals"]}')
    chk(d and d['log'][0].get('estimated') is True and d['log'][0].get('missedDay') is True, '6c: the entry is not marked estimated')
    ev("switchTab('history')"); pg.wait_for_timeout(500); ev("renderHistory()")
    chk('Estimate' in ev("document.getElementById('hist-day-'+%r.replace(/\\//g,'-')).innerText" % iso(3)), '6d: History does not mark the estimated day')
    # an estimated day is not used as a base for another
    ev("(()=>{state.history.forEach(h=>{if(h.estimated)h.totals.kcal=9999});saveState&&saveState();})()")
    open_day(1); k4 = val('missedEstKcal'); chk(k4 < 2300, f'7: an estimated day was used to work out another ({k4})')
    # a partly logged day: only the rest
    ev("(()=>{state.history.push({date:_iso(0),log:[{id:1,time:'08:00',description:'eggs',kcal:500,protein:30,carbs:2,fat:40}],totals:{kcal:500,protein:30,carbs:2,fat:40}});saveState&&saveState();})()")
    open_day(0); k5 = val('missedEstKcal'); chk(1300 <= k5 <= 1750, f'8: partly logged day did not get only the rest ({k5})')
    txt = ev("document.getElementById('missedEstResult').innerText"); chk('only the rest' in txt, f'8b: no "only the rest" note: {txt[:200]!r}')
    # v3.10.1896: the range and the fibre are the rest too, not the whole day on top of what is logged
    rng = ev("(()=>{const m=document.getElementById('missedEstResult').innerText.match(/between (\\d+) and (\\d+)/);return m?[+m[1],+m[2]]:null})()")
    chk(rng and rng[0] - 1 <= k5 <= rng[1] + 1, f'8c: the range does not match the part-day figure ({rng} vs {k5})')
    fib = ev("_missedEstNow.fibre"); chk(fib == 10, f'8d: fibre should be the rest (nothing logged had fibre): {fib}')
    ev("state.history.find(x=>x.date===_iso(0)).log[0].fibre=4"); open_day(0); fib = ev("_missedEstNow.fibre"); chk(fib == 6, f'8e: logged fibre was not taken off: {fib}')
    # too few days
    ev("(()=>{state.history=state.history.slice(-2);saveState&&saveState();})()"); open_day(10)
    txt = ev("document.getElementById('missedEstResult').innerText"); chk('Not enough logged days' in txt, f'9: too few days gives no plain message: {txt[:100]!r}')
    ev("mhMissedType('standard'); saveMissedDay()"); chk(ev(f"!state.history.find(x=>x.date=={iso(10)!r})"), '9b: saved a day with nothing to base it on')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
