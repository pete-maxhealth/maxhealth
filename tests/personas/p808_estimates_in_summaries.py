"""Persona 808 (v3.10.1910): weekly summary and Reports cards say which days are estimates; Print prints the summary."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(()=>{const s=new Date(); s.setDate(s.getDate()-s.getDay()-7); const H=[];
      for(let n=0;n<7;n++){const d=new Date(s); d.setDate(s.getDate()+n); const k=('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2);
        const kc=n===3?3500:2000; H.push({date:k,log:[{id:n+1,time:'12:00',description:'x',kcal:kc,protein:100,carbs:20,fat:150}],totals:{kcal:kc,protein:100,carbs:20,fat:150,fibre:0}});}
      H[3].estimated=true; state.todayLog=[]; state.history=H; saveState&&saveState();
      document.getElementById('weekExportSelector').value='1';})()""")
    def week():
        ev("generateWeeklySummary()")
        return ev("[document.getElementById('exportOutput').textContent.replace(/\\s+/g,' '), window._weeklySummaryText]")
    ev("localStorage.removeItem('mh_est_in_avgs')"); h, t = week()
    chk('1 estimated day included' in h and '6/7 days logged' in h and h.count('est.') == 1, f'1: screen ON: {h[:300]}')
    chk('2214kcal' in t.replace(' ', '') and '(est.)' in t, f'2: copy text ON: {t[:300]}')
    ev("mhEstSet(false)"); h, t = week()
    chk('left out of food figures' in h and '2000kcal' in t.split('Averages:')[1].split('|')[0].replace(' ', ''), f'3: OFF: {t[:300]}')
    ev("mhEstSet(true); window.printHTMLContent=(x)=>{window._printed=x}; printWeeklySummary()")
    chk('Weekly Summary' in (ev("window._printed") or ''), '4: print is empty')
    ev("_rptRange=0; renderReportSummary()")
    chk('1 est.' in ev("document.getElementById('rpt-summary-cards').textContent"), '5: Reports card')
    chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
