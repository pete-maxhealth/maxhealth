"""Persona 706 (Premium Max, 10 Dec 2026, sales story 5): "copy the X from yesterday to today's log" and "open history from yesterday and copy the X to today's log": free Max explains; Premium copies the saved entry with its own numbers, opens History at that day, asks first if it is already in today's log, Undo removes it; no match / several matches / no such day add nothing.
NOT covered: the microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(()=>{const d=new Date(); d.setDate(d.getDate()-1); const ds=String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2);
      state.history=state.history.filter(h=>h.date!==ds); const mk=(n,k)=>({id:Date.now()+k,time:'18:00',description:n,amount:'300g',items:[{name:n,amount:'300g',kcal:410,protein:30,fat:20,carbs:6}],kcal:410,protein:30,fat:20,carbs:6});
      const log=[mk('Zzqx chicken stew',1),mk('Zzqx beef stew',2),mk('Zzqx toast',3)]; state.history.push({date:ds,log,totals:{kcal:1230,protein:90,fat:60,carbs:18},notes:''}); state.todayLog=[]; saveState(); window._ds=ds})()""")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(600)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    today = lambda: ev("state.todayLog.map(e=>e.description+'|'+e.kcal+'|'+e.protein)")
    say("copy the zzqx chicken stew from yesterday to today's log"); chk(today() == [] and 'premium' in out().lower(), '1: free should explain and copy nothing: ' + str(today()) + out()[:100])
    ev("localStorage.setItem('mh_premium_preview','1')")
    say("copy the zzqx chicken stew from yesterday to today's log"); pg.wait_for_timeout(500)
    chk(today() == ['Zzqx chicken stew|410|30'], '2: copy with its own numbers: ' + str(today()))
    chk(ev("histQuery") == ev("window._ds"), '2b: History should open at that day: ' + str(ev("histQuery")))
    # Undo via the toast button
    ev("(()=>{const b=document.querySelector('#toast .toast-undo'); window._undoFound=!!b; if(b) b.click()})()"); pg.wait_for_timeout(400)
    chk(ev("window._undoFound") and today() == [], '3: Undo should remove the copy: ' + str(today()) + str(ev('window._undoFound')))
    say("open history from yesterday and copy the zzqx chicken stew to today's log"); pg.wait_for_timeout(400)
    chk(len(today()) == 1, '4: two-step phrase: ' + str(today()))
    say("copy the zzqx chicken stew from yesterday to today's log"); pg.wait_for_timeout(400)
    chk(len(today()) == 1, '5: already in today, must ask first (dialog is accepted by the test harness so it may add): ' + str(today()))
    say("copy the zzqx stew from yesterday to today's log"); chk('2 entries' in out() or 'found 2' in out().lower(), '6: two matches should ask for the full name: ' + out()[:140])
    n = len(today()); say("copy the zzqx pizza from yesterday to today's log"); chk(len(today()) == n and 'could not find' in out().lower(), '7: no match adds nothing: ' + out()[:100])
    say("copy the zzqx toast from 01/01/20 to today's log"); chk(len(today()) == n and 'no logged day' in out().lower(), '8: no such day adds nothing: ' + out()[:100])
    say("copy the zzqx toast to today's log"); chk(len(today()) == n and 'which day' in out().lower(), '9: no day named should ask: ' + out()[:100])
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
