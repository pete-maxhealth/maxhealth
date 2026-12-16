"""Persona 751 (v3.10.1819): Build a question, "different values" and "notes containing". Numbers are checked against an independent count from state.history;
save, reload, run the saved prompt; Statistics refuses a note-text filter; grouped counts carry no unit. NOT covered: the PDF of a saved report."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
# days in range with a protein figure, optionally whose notes contain 'airport': [count, distinct values to 1dp]
CNT = """(has)=>{const t=todayStr(),now=new Date();now.setHours(0,0,0,0);let n=0;const s=new Set();for(const e of state.history||[]){if(e.date===t)continue;const m=e.date.match(/^(\\d+)\\/(\\d+)\\/(\\d+)$/);if(!m)continue;if((now-new Date(2000+ +m[3],m[2]-1,+m[1]))/864e5>365)continue;
 if(has&&!String(e.notes||'').toLowerCase().includes('airport'))continue;const v=parseFloat((e.totals||{}).protein);if(isNaN(v))continue;n++;s.add(Math.round(v*10)/10)}return [n,s.size]}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    ev("""(()=>{state.onboarded=true;const h=[];for(let i=20;i>=1;i--){const x=new Date();x.setDate(x.getDate()-i);const d=String(x.getDate()).padStart(2,'0')+'/'+String(x.getMonth()+1).padStart(2,'0')+'/'+String(x.getFullYear()).slice(2);
      h.push({date:d,log:[],notes:i<=4?'Late AIRPORT meal':(i<=6?'airports, travel':''),totals:{kcal:1500,protein:100+(i%5),carbs:40,fat:60}})}state.history=h;saveState();document.getElementById('onboardingOverlay').style.display='none'})()""")
    ev("mhMaxOpen(); mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    def run(**kw):
        for k, v in kw.items(): ev("([k,v])=>{document.getElementById(k).value=String(v)}", [k, v])
        ev("mhMaxQGo()"); pg.wait_for_timeout(200); return ev("document.getElementById('mhMaxQRes').innerText")
    n, d = ev("(" + CNT + ")(false)"); hn, hd = ev("(" + CNT + ")(true)")
    chk(n == 20 and d == 5 and hn == 6, f'0: seed not as expected {n} {d} {hn}')
    t = run(mhQAgg='distinct', mhQCol='protein', mhQDays=365, mhQAs='number'); chk(f'{d} different values' in t and f'({n} of' in t, f'1: different values {t!r}')
    t = run(mhQAgg='count', mhQHas='Airport'); chk(f'{hn} days' in t and f'({hn} of' in t and 'notes containing "Airport"' in t, f'2: notes containing {t!r}')
    t = run(mhQHas='nothing like this'); chk('No days matched' in t, f'3: no match text {t!r}')
    run(mhQHas='', mhQGroup='month', mhQAs='report'); cells = ev("[...document.querySelectorAll('#mhMaxQRes table tr')].map(r=>r.children[1].innerText)")
    chk(cells and all(c.strip().isdigit() for c in cells), f'4: grouped count shows a unit {cells}')
    run(mhQAgg='distinct', mhQHas='air"port', mhQGroup='day', mhQAs='number'); chk(ev("document.getElementById('mhQHas').value") == 'air"port', '5: quote in text lost')
    run(mhQHas='airport'); ev("mhMaxQToStats()"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhMaxQ')") and 'note text' in ev("document.body.innerText"), '6: Statistics did not refuse the note filter')
    ev("mhMaxQSave()"); pg.reload(); pg.wait_for_timeout(1500)
    p = ev("loadSavedPrompts().find(p=>p.q&&p.q.has==='airport')"); chk(bool(p), '7: saved prompt lost the note text')
    if p:
        ev("runSavedPromptTrackedById(%d)" % p['id']); pg.wait_for_timeout(500)
        t = ev("document.getElementById('mhMaxQRes').innerText"); chk(f'{hd} different values' in t and ev("document.getElementById('mhQHas').value") == 'airport', f'8: saved prompt rerun {t!r}')
    ev("document.querySelector('#mhMaxQ [data-qback]').click()"); pg.wait_for_timeout(300)
    chk(not ev("!!document.getElementById('mhMaxQ')") and ev("document.querySelectorAll('#mhMaxSayings .mh-max-card').length") >= 7, '10: Back did not return to the Max cards')
    ev("mhMaxQueryOpen()"); chk(ev("document.getElementById('mhQHas').value") == 'airport', '10b: Back lost the choices')
    chk(ev("document.querySelectorAll('#mhMaxQ [data-qback]').length") == 2, '10c: Back should be at top and bottom')
    chk(not errs, f'9: page errors {errs[:2]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
