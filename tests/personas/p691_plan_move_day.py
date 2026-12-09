"""Persona 691 (v3.10.1712): a planned meal can be moved to any of the next 14 days (Monday to Sunday twice over), not only Today/Tomorrow. Keeps its time, survives a reload, and the planning-from-chat modal gets the same list."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    ev("mhPlanSave([{id:'ptest1', date: localISODate(new Date(Date.now()+864e5)), time:'19:00', text:'Keto Beef Wraps', foods:[{name:'Keto Beef Wraps', kcal:714}], createdAt: Date.now()}]); mhPlanRender()")
    chk('Day / time' in ev("document.getElementById('mhPlanBlock').innerText"), '1: button reads Day / time')
    ev("mhPlanEdit('ptest1')"); pg.wait_for_timeout(200)
    opts = ev("[...document.querySelectorAll('#mhPlanDay option')].map(o=>[o.value,o.textContent,o.selected])")
    chk(len(opts) == 14, '2: 14 days listed: ' + str(len(opts)))
    chk(opts[0][1] == 'Today' and opts[1][1] == 'Tomorrow' and opts[1][2], '3: Today, Tomorrow first and tomorrow selected: ' + str(opts[:2]))
    chk(any(w in opts[5][1] for w in ('Mon','Tue','Wed','Thu','Fri','Sat','Sun')), '4: later days carry a weekday: ' + opts[5][1])
    target = opts[5][0]
    ev(f"document.getElementById('mhPlanDay').value={target!r}; document.getElementById('mhPlanOk').click()"); pg.wait_for_timeout(300)
    p = ev("mhPlanLoad()[0]"); chk(p['date'] == target and p['time'] == '19:00', '5: moved, time kept: ' + str(p))
    pg.reload(); pg.wait_for_timeout(2500); chk(ev("mhPlanLoad()[0].date") == target, '6: survives a reload')
    ev("mhPlanEdit('ptest1')"); pg.wait_for_timeout(200)
    chk(ev("document.getElementById('mhPlanDay').value") == target, '7: reopening shows the chosen day: ' + ev("document.getElementById('mhPlanDay').value"))
    ev("document.getElementById('mhPlanNo').click()")
    ev("mhPlanSave([{id:'pfar', date: localISODate(new Date(Date.now()+20*864e5)), time:'12:00', text:'Far', foods:[], createdAt: Date.now()}]); mhPlanEdit('pfar')"); pg.wait_for_timeout(200)
    chk(ev("document.querySelectorAll('#mhPlanDay option').length") == 15 and ev("document.getElementById('mhPlanDay').value") == ev("mhPlanLoad()[0].date"), '8: a meal further out keeps its own day')
    ev("document.getElementById('mhPlanNo').click()")
    ev("window._pendingMealFoods=[{name:'x',kcal:1}]; mhPlanFromPreview()"); pg.wait_for_timeout(200)
    chk(ev("document.querySelectorAll('#mhPlanDay option').length") == 14, '9: planning from chat gets the same list')
    chk(not errs, '10: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
