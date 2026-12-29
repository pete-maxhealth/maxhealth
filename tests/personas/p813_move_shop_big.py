"""Persona 813 (Pete, 29 Dec: "it appears to be frozen"): 42 items and a real-sized library. Moving shop must answer quickly. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok):
    print(('  ok  ' if ok else '  [FAIL] ') + n); ok or bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 360, 'height': 780}, service_workers='block').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route('**/world.openfoodfacts.org/**', lambda r: r.fulfill(json={'products': []}, headers={'access-control-allow-origin': '*'}))
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev = pg.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""(()=>{ const w=['oat','rice','bean','milk','kale','plum','pork','beef','cod','leek']; const lib=[];
      for(let i=0;i<900;i++) lib.push({id:'x'+i,name:(i%9===0?'Tesco ':'')+'Zzqx '+w[i%10]+' '+w[(i*7)%10]+' '+String.fromCharCode(97+i%26)+String.fromCharCode(97+(i/26|0)%26),kcal:100,protein:5,carbs:5,fat:5,portion:'100g'});
      saveLibrary(lib); const s=mhShopLoad(); s.shops=['Asda','Tesco']; s.shop='Asda'; s.items=[];
      for(let i=0;i<42;i++){ mhShopSetAdd(s,(i%2?'Asda ':'')+lib[i*3+1].name,'own','',null); s.items[s.items.length-1].shop='Asda'; } mhShopSave(s); })()""")
    # twelve foods that are running low and saved as bought at Asda: the real list had these, and they jumped back after a move
    ev("""(()=>{ for(let i=0;i<12;i++){ mhStockTrack('Zzqx Low '+String.fromCharCode(97+i),{base:'g',shop:'Asda'}); mhStockSetReorder(mhShopKey('Zzqx Low '+String.fromCharCode(97+i)),100); mhStockSetLevel(mhShopKey('Zzqx Low '+String.fromCharCode(97+i)),0);} mhStockSweep(); })()""")
    n_all = ev("mhShopLoad().items.length")
    check(f'running-low foods are on the Asda list too ({n_all})', n_all >= 50 and ev("mhShopLoad().items.filter(i=>i.from==='running low' && i.shop==='Asda').length") >= 12)
    ev("localStorage.setItem('mh_shop_pane','list'); mhShopOpen()"); pg.wait_for_timeout(800)
    cdp = pg.context.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})   # about a mid-range phone
    pg.click('#mhShopSelLink')
    ms = ev("(()=>{const t=performance.now(); mhShopSelMoveGo(); return performance.now()-t;})()")
    check(f'the Move button answers within 3 seconds on a slowed processor ({ms:.0f} ms)', ms < 3000)
    if ev("!!document.getElementById('mhShopSwapGo')"):
        ms2 = ev("(()=>{const t=performance.now(); mhShopSwapGo(); return performance.now()-t;})()")
        check(f'confirming the move answers within 3 seconds ({ms2:.0f} ms)', ms2 < 3000)
    where = lambda: ev("[mhShopLoad().items.filter(i=>i.shop==='Tesco').length, mhShopLoad().items.filter(i=>i.shop==='Asda').length]")
    check(f'everything moved, running-low ones included ({where()})', where() == [n_all, 0])
    ev("mhShopRender(); mhStockSweep(); mhShopRender()"); pg.reload(); pg.wait_for_timeout(1500); ev("mhShopOpen()"); pg.wait_for_timeout(500)
    check(f'they stay moved after redraws and a reload ({where()})', where() == [n_all, 0])
    check('where the food is usually bought is not changed', ev("mhStockLoad().items[mhShopKey('Zzqx Low a')].shop") == 'Asda')
    check(f'no page errors {errs}', not errs)
print('ALL PASS' if not bad else f'findings {len(bad)}')
