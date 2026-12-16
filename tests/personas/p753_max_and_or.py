"""Persona 753 (v3.10.1823): Build a question, a second condition with AND / OR. Counts are checked against an independent count from state.history; hidden until a first
condition exists; save, reload, rerun; Statistics refuses two conditions. NOT covered: PDF of a saved report."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
CNT = """(join)=>{const t=todayStr();let n=0;for(const e of state.history){if(e.date===t)continue;const a=e.totals.carbs<30,b=e.totals.protein>102;if(join==='and'?a&&b:join==='or'?a||b:a)n++}return n}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 360, 'height': 760}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    ev("""(()=>{state.onboarded=true;const h=[];for(let i=20;i>=1;i--){const x=new Date();x.setDate(x.getDate()-i);const d=String(x.getDate()).padStart(2,'0')+'/'+String(x.getMonth()+1).padStart(2,'0')+'/'+String(x.getFullYear()).slice(2);
      h.push({date:d,log:[],totals:{kcal:1500,protein:100+(i%5),carbs:20+i*2,fat:60}})}state.history=h;saveState();document.getElementById('onboardingOverlay').style.display='none'})()""")
    ev("mhMaxOpen(); mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    vis = lambda i: ev("(i)=>{const e=document.getElementById(i);return !!e&&e.offsetParent!==null}", i)
    def pick(i, v): ev("([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('change'))}", [i, str(v)])
    def run(): ev("mhMaxQGo()"); pg.wait_for_timeout(200); return ev("document.getElementById('mhMaxQRes').innerText")
    chk(not vis('mhQJoin') and not vis('mhQWcol2'), '1: AND/OR shown before there is a first condition')
    pick('mhQAgg', 'count'); pick('mhQDays', 365); pick('mhQWcol', 'carbs'); pick('mhQWop', 'lt'); pick('mhQWval', 30)
    chk(vis('mhQJoin') and not vis('mhQWcol2'), '2: joiner should show, second condition not yet')
    one = ev("(" + CNT + ")('')"); t = run(); chk(f'({one} of' in t, f'3: one condition {t!r} want {one}')
    pick('mhQJoin', 'and'); chk(vis('mhQWcol2') and vis('mhQWval3') and not vis('mhQWval4'), '4: second condition boxes wrong')
    t = run(); chk('number' in t.lower() and 'where' in t.lower(), f'5: empty second value gave no warning {t!r}')
    pick('mhQWcol2', 'protein'); pick('mhQWop2', 'gt'); pick('mhQWval3', 102)
    na, no = ev("(" + CNT + ")('and')"), ev("(" + CNT + ")('or')"); chk(0 < na < one < no, f'0: seed does not separate {na} {one} {no}')
    t = run(); chk(f'({na} of' in t and ' and protein above 102' in t, f'6: AND {t!r} want {na}')
    pick('mhQJoin', 'or'); t = run(); chk(f'({no} of' in t and ' or protein above 102' in t, f'7: OR {t!r} want {no}')
    pick('mhQWop2', 'between'); chk(vis('mhQWval4'), '7b: between needs a second box'); pick('mhQWop2', 'gt')
    ev("mhMaxQToStats()"); pg.wait_for_timeout(300); chk(ev("!!document.getElementById('mhMaxQ')") and 'not two' in ev("document.body.innerText"), '8: Statistics did not refuse two conditions')
    ev("mhMaxQSave()"); chk(ev("mhRangeQueries().length") == 0, '9: a two-condition question is offered to Statistics as one')
    pg.reload(); pg.wait_for_timeout(1500)
    p = ev("loadSavedPrompts().find(p=>p.q&&p.q.join==='or')"); chk(bool(p), '10: saved prompt lost the second condition')
    if p:
        ev("runSavedPromptTrackedById(%d)" % p['id']); pg.wait_for_timeout(500); t = ev("document.getElementById('mhMaxQRes').innerText")
        chk(f'({no} of' in t and vis('mhQWcol2'), f'11: rerun {t!r}')
    pick('mhQWcol', ''); chk(not vis('mhQJoin') and not vis('mhQWcol2'), '12: clearing the first condition should hide the second')
    chk(not errs, f'13: page errors {errs[:2]}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
