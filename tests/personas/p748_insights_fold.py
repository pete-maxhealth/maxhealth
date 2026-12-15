"""p748 (Pete 14 Dec: "if information is telling us something useful, why do we show it?"): Reports > Insights shows full lines only for what needs a look (each with a link to the tile that holds the detail) and folds what is on track into one line; the link opens and scrolls to that tile."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
SEED = """(good)=>{const mk=(n)=>{const d=new Date();d.setDate(d.getDate()-n-1);const ds=String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2);
  const prot=good?200:50, sleep=good?480:300;
  return {date:ds,log:[{name:'x',kcal:2000,protein:prot,carbs:10,fat:50,fibre:5,qty:1}],totals:{kcal:2000,protein:prot,carbs:10,fat:50},sleep_duration:sleep,weight:75-n*0.1,hrv:50}};
  state.history=Array.from({length:12},(_,i)=>mk(i)); saveState(); setReportRange&&0; renderReportInsights();}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("switchTab('insights');switchSubTab('insights','reports')"); pg.wait_for_timeout(500)
    ev("(g)=>{window._seed=g}", True)
    # all good: no needs-a-look lines, one on-track line
    ev(SEED.replace("setReportRange&&0;", ""), True); pg.wait_for_timeout(300)
    t = ev("document.getElementById('rpt-insights').innerText")
    chk('On track' in t and 'Nothing here needs a look' in t and 'See the detail' not in t, f'1: all-good case wrong: {t!r}')
    # poor sleep + low protein: those two get full lines with links, the rest fold
    ev(SEED.replace("setReportRange&&0;", ""), False); pg.wait_for_timeout(300)
    t = ev("document.getElementById('rpt-insights').innerText")
    chk(t.count('See the detail') >= 1 and 'Sleep' in t and 'Protein' in t and 'Nothing here needs a look' not in t, f'2: needs-a-look lines missing: {t!r}')
    chk(t.count('See the detail') == ev("document.querySelectorAll('#rpt-insights [onclick*=mhRptJump]').length"), '3: link count mismatch')
    # the Sleep link opens and scrolls to the sleep tile even when it is folded
    ev("document.querySelector('#title-rpt-sleepketo').click()"); pg.wait_for_timeout(300)
    wasHidden = ev("document.getElementById('rpt-sleepketo-wrap').style.display==='none'")
    ev("mhRptJump('title-rpt-sleepketo')"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('rpt-sleepketo-wrap').style.display")!='none', '4: jump left the tile folded')
    top = ev("document.getElementById('title-rpt-sleepketo').getBoundingClientRect().top")
    chk(-5 < top < 400, f'5: jump did not scroll to the tile (top {top})')
    chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
