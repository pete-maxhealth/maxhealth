"""p750 (Pete 14 Dec, A3 wizard): Max 'Guide me' walks four steps (goal, measure, days, condition) and ends in the builder with the right answer, checked against numbers worked out here; a question that needs a number refuses without one; Back works; adding the result to a report offers a reminder that sets the report's schedule."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("""(()=>{const mk=(n,k)=>{const d=new Date();d.setDate(d.getDate()-n);const ds=String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2);return {date:ds,log:[{name:'x',kcal:k,protein:50,carbs:1,fat:1,fibre:0,qty:1}],totals:{kcal:k,protein:50,carbs:1,fat:1}}};
      state.history=[mk(1,1000),mk(2,2000),mk(3,3000)];saveState();})()""")
    ev("switchTab('today');mhMaxOpen()"); pg.wait_for_timeout(400)
    chk(ev("!!document.querySelector('#mhMaxSayings .mh-max-card') && [...document.querySelectorAll('#mhMaxSayings .mh-max-card')].some(c=>/Guide me/.test(c.innerText))"), '1: no Guide me card')
    ev("[...document.querySelectorAll('#mhMaxSayings .mh-max-card')].find(c=>/Guide me/.test(c.innerText)).click()"); pg.wait_for_timeout(400)
    chk(ev("!!document.getElementById('mhMaxWiz')") and 'Step 1' in ev("document.getElementById('mhMaxWiz').innerText"), '2: wizard did not open at step 1')
    # goal 'bad' (needs a number)
    ev("mhMaxWizSet('goal','bad')"); chk('Step 2' in ev("document.getElementById('mhMaxWiz').innerText"), '3: goal did not advance')
    ev("mhMaxWizBack()"); chk('Step 1' in ev("document.getElementById('mhMaxWiz').innerText"), '4: Back did not return to step 1')
    ev("mhMaxWizSet('goal','bad')"); ev("mhMaxWizSet('col','kcal')"); ev("mhMaxWizSet('days',30)")
    chk('Step 4' in ev("document.getElementById('mhMaxWiz').innerText"), '5: did not reach step 4')
    ev("mhMaxWizCondGo()"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhMaxWiz')"), '6: a question that needs a number ran without one')
    ev("mhMaxWizOp('gt')"); ev("document.getElementById('mhWizVal').value='1500'"); ev("mhMaxWizCondGo()"); pg.wait_for_timeout(500)
    t = ev("document.getElementById('mhMaxQRes').innerText"); rows = ev("document.querySelectorAll('#mhMaxQRes table tr').length")
    chk('2 days' in t and rows == 2, f'7: unusual days answer wrong (want 2 days above 1500, 2 list rows, got {rows}): {t[:200]!r}')
    chk(ev("!!document.getElementById('mhMaxQ')"), '8: wizard did not end in the builder')
    # goal avg, no condition
    ev("mhMaxQueryOpen();mhMaxWizOpen()"); ev("mhMaxWizSet('goal','avg')"); ev("mhMaxWizSet('col','kcal')"); ev("mhMaxWizSet('days',30)"); ev("mhMaxWizCondGo()"); pg.wait_for_timeout(500)
    t = ev("document.getElementById('mhMaxQRes').innerText")
    chk('2,000' in t or '2000' in t, f'9: average of 1000/2000/3000 should be 2,000: {t[:160]!r}')
    # add to a report, then reminder
    ev("saveReportProfiles([])"); ev("mhMaxQToReport()"); pg.wait_for_timeout(300)
    chk('Remind me' in ev("document.getElementById('mhMaxQRes').innerText"), '10: no reminder offer after adding to a report')
    ev("mhMaxQRemind(loadReportProfiles()[0].id,'weekly')"); pg.wait_for_timeout(200)
    chk(ev("loadReportProfiles()[0].schedule.frequency")=='weekly', '11: reminder did not set the schedule')
    chk(not errs, f'12: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
