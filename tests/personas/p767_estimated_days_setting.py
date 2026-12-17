"""Persona 767 (v3.10.1857): Settings > Estimated days. ON (default): estimated days keep their food totals in the Trends data; OFF: their food totals are left out (other data on the day stays), History still lists them; the switch is findable and persists.
NOT covered: the reports / clinician share / AI labelling of estimated days (next release); a real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      const H=[];for(let n=2;n<=8;n++){H.push({date:iso(n),log:[{id:n,time:'12:00',description:'x',kcal:2000,protein:100,carbs:20,fat:150}],totals:{kcal:2000,protein:100,carbs:20,fat:150,fibre:0},steps:6000});}
      H.find(h=>h.date===iso(4)).estimated=true; state.todayLog=[]; state.history=H; saveState&&saveState(); window._iso=iso;})()""")
    row = lambda: ev("(()=>{const r=getTrendsData(true).find(x=>x.date===_iso(4)); return r?{k:r.totals.kcal,s:r.steps,left:!!r._estimatedLeftOut}:null})()")
    try: ev("localStorage.removeItem('mh_est_in_avgs')")
    except Exception: pass
    chk(ev("mhEstInAvgs()") is True, '1: default should be ON')
    r = row(); chk(r and r['k'] == 2000 and not r['left'], f'2: ON should keep the estimated day food totals: {r}')
    ev("mhEstSet(false)"); r = row()
    chk(r and r['k'] == 0 and r['left'], f'3: OFF should leave the estimated day food out: {r}'); chk(r and r['s'] == 6000, f'4: OFF removed the day\'s steps too: {r}')
    other = ev("(()=>{const r=getTrendsData(true).find(x=>x.date===_iso(3)); return r.totals.kcal})()"); chk(other == 2000, f'5: OFF changed a real day: {other}')
    chk(ev("state.history.find(h=>h.date===_iso(4)).totals.kcal") == 2000, '6: OFF changed the stored day (History must keep it)')
    ev("switchTab('log', document.getElementById('maintab-log')); _activeSubTab.log='hist'; switchTab('log', document.getElementById('maintab-log')); renderHistory()"); pg.wait_for_timeout(400)
    chk('Estimate' in ev("document.getElementById('hist-day-'+_iso(4).replace(/\\//g,'-')).innerText"), '7: History lost the Estimate marker when OFF')
    # persists and the checkbox follows
    pg.reload(); pg.wait_for_timeout(3000)
    chk(ev("mhEstInAvgs()") is False, '8: the switch did not persist after reload')
    ev("switchTabById('settings')"); pg.wait_for_timeout(500); ev("mhEstSyncSettings()")
    chk(ev("document.getElementById('settingEstInAvgs').checked") is False, '9: the Settings box does not show OFF')
    ev("document.getElementById('settingEstInAvgs').click()"); chk(ev("mhEstInAvgs()") is True, '10: clicking the Settings box did not switch it ON')
    chk(any('set-estdays' in str(x) for x in [ev("SETTINGS_SEARCH_LIST? 1:0") if False else ev("JSON.stringify((typeof MH_SEARCH_ITEMS!=='undefined'?MH_SEARCH_ITEMS:[]).concat(typeof SETTINGS_SEARCH!=='undefined'?SETTINGS_SEARCH:[]))") ]) or ev("document.documentElement.innerHTML.indexOf(\"key: 'set-estdays'\")>-1"), '11: not in the search list')
    chk(not errs, f'12: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
