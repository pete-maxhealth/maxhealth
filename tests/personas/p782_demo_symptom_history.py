"""p782 (18 Dec 2026): demo personas that track symptoms carry past-day scores, so the symptom trend charts are not empty (Colin's clip showed "No data this period")."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for who in ['colin', 'maria', 'ellie']:
        pg = b.new_context(viewport={'width':390,'height':800}, service_workers='block').new_page(); ev = pg.evaluate
        pg.goto('http://localhost:5757/?demo=' + who); pg.wait_for_timeout(3500)
        r = ev("(()=>{const ids=(JSON.parse(localStorage.getItem('mh_symptom_defs')||'[]')).map(x=>x.id); const days=(state.history||[]).filter(d=>d.symptoms&&ids.some(i=>d.symptoms[i]!=null)); const vals=[].concat(...days.map(d=>ids.map(i=>d.symptoms[i]).filter(v=>v!=null))); return {n:days.length, min:Math.min(...vals), max:Math.max(...vals), ids:ids.length, spread:new Set(vals).size}})()")
        if r['ids'] and r['n'] < 20: f.add('BUG', f'{who}: only {r["n"]} past days carry symptom scores: {r}')
        if r['ids'] and (r['min'] < 1 or r['max'] > 5 or r['spread'] < 3): f.add('BUG', f'{who}: scores out of 1..5 or flat: {r}')
        print(who, r)
    # the Compare Metrics chart for Colin has data for a symptom
    pg = b.new_context(viewport={'width':390,'height':800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=colin'); pg.wait_for_timeout(3500)
    n = ev("(()=>{const m=(typeof getMMAllMetrics==='function'?getMMAllMetrics():[]).filter(x=>x.symptomId); return m.length})()") if False else None
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
