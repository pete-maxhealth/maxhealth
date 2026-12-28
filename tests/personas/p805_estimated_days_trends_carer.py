"""Persona 805 (v3.10.1906): Trends says how many estimated days are in view; the carer link marks them est. and, with the switch off, sends no food for them."""
import sys, json, base64; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      const H=[];for(let n=1;n<=8;n++)H.push({date:iso(n),log:[{id:n,time:'12:00',description:'x',kcal:2000,protein:100,carbs:20,fat:150}],totals:{kcal:2000,protein:100,carbs:20,fat:150,fibre:0},steps:6000});
      H[3].estimated=true; state.todayLog=[]; state.history=H; saveState&&saveState();})()""")
    ev("localStorage.removeItem('mh_est_in_avgs'); trendsWindow=30; renderTrends()")
    note = lambda: ev("(()=>{const e=document.getElementById('estTrendsNote'); return e&&!e.hidden?e.textContent:''})()")
    chk('included: 1' in note(), f'1: Trends note: {note()!r}')
    def link():
        ev("generateCarerLink()"); u = ev("window._carerLastUrl"); return u, json.loads(base64.b64decode(u.split('#', 1)[1]).decode())
    u, d = link(); e = [x for x in d['history'] if x.get('est')]
    chk(len(e) == 1 and e[0]['totals']['kcal'] == 2000, f'2: ON link: {e}')
    c = b.new_page(); c.goto(u); c.wait_for_timeout(1500); t = c.inner_text('body')
    chk('est. = a missed day' in t and t.count('· est.') == 1, '3: carer page does not mark the day')
    ev("mhEstSet(false); renderTrends()"); chk('left out of food figures: 1' in note(), f'4: OFF note: {note()!r}')
    u, d = link(); e = [x for x in d['history'] if x.get('est')]
    chk(len(e) == 1 and e[0]['totals']['kcal'] == 0, f'5: OFF link still sends food: {e}')
    ev("state.history.forEach(h=>delete h.estimated); renderTrends()"); chk(note() == '', f'6: note stays with no estimated day: {note()!r}')
    chk(not errs, f'7: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
