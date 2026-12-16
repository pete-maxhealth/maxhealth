"""Persona 752 (v3.10.1821): Build a question > Show in Statistics. Grouped and ungrouped, with no condition and with one: Statistics must give the same figures as Max
over the same days; what Statistics cannot show says so and leaves Max open. NOT covered: month labels, other languages' wording."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def build(**kw):
        ev("mhMaxOpen(); window._mhMaxQ=null; mhMaxQueryOpen()"); pg.wait_for_timeout(200)
        for k, v in kw.items(): ev("([k,v])=>{document.getElementById(k).value=String(v)}", [k, v])
    opened = lambda: ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none'
    for name, kw in (('weekly avg', dict(mhQGroup='week', mhQDays=90)), ('weekly total 60d', dict(mhQGroup='week', mhQDays=60, mhQAgg='total')), ('weekday max', dict(mhQGroup='weekday', mhQDays=90, mhQAgg='highest')),
                     ('days, no condition', dict(mhQGroup='day', mhQDays=14)), ('weekly with condition', dict(mhQGroup='week', mhQDays=90, mhQWcol='carbs', mhQWop='gt', mhQWval=50))):
        build(**kw); want = ev("mhMaxQRun(mhMaxQRead()).groups.map(g=>Math.round(g.v*10)/10).sort((a,b)=>a-b)")
        ev("mhMaxQToStats()"); pg.wait_for_timeout(700)
        got = ev("mhStatRun(_stDraft).rows.map(r=>Math.round(r.value*10)/10).sort((a,b)=>a-b)")
        chk(opened() and len(want) > 1 and want == got, f'1 {name}: Max {want} vs Statistics {got} (opened {opened()})')
    for name, kw, word in (('note text', dict(mhQHas='x'), 'note text'), ('having', dict(mhQGroup='week', mhQHval=5), 'HAVING'), ('count by week', dict(mhQGroup='week', mhQAgg='count'), 'by group'),
                           ('measure', dict(mhQCol='bmi'), 'this measure'), ('tag and where', dict(mhQTag='travel', mhQWcol='carbs', mhQWval=5), 'not both'), ('empty where', dict(mhQWcol='carbs', mhQWval=''), 'number')):
        build(**kw); ev("mhMaxQToStats()"); pg.wait_for_timeout(300)
        chk(not opened() and word in ev("document.body.innerText"), f'2 {name}: no explanation')
    chk(not errs, f'3: page errors {errs[:2]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
