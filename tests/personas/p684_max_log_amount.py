"""Persona 684 (v3.10.1697): "Hey Max, add Asda zzqx double cream, 150g for today": wake word ignored, brand word dropped, amount pre-filled, the person still confirms (nothing logged).
NOT covered: a real microphone, units other than g/ml."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(function(){const l=loadLibrary(); l.push({name:'Zzqx Double Cream',kcal:450,protein:2,carbs:2,fat:48,portion:'100g',per100g:true}); try{saveLibrary(l)}catch(e){localStorage.setItem('mh_library',JSON.stringify(l))}})()")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1500)
    n0 = ev("state.todayLog.length")
    say('Hey Max, add Asda zzqx double cream, 150g for today')
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')"), '1: amount panel opened')
    chk('double cream' in ev("document.getElementById('foodAmountName').textContent").lower(), '2: toast chosen: ' + ev("document.getElementById('foodAmountName').textContent"))
    chk(ev("document.getElementById('foodAmountGrams').value") == '150', '3: 150 pre-filled: ' + str(ev("document.getElementById('foodAmountGrams').value")))
    chk(ev("state.todayLog.length") == n0, '4: nothing logged until the person confirms')
    ev("closeFoodSearch && closeFoodSearch()") if ev("typeof closeFoodSearch") == 'function' else None
    say('Max, log zzqx double cream')
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')"), '5: plain log still opens the panel')
    say('hey max open trends'); chk('did not catch' not in ev("document.getElementById('mhMaxOut').innerText").lower(), '7: wake word + screen command works')
    chk(not errs, '8: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
