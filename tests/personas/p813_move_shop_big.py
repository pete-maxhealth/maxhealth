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
    ev("localStorage.setItem('mh_shop_pane','list'); mhShopOpen()"); pg.wait_for_timeout(800)
    cdp = pg.context.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})   # about a mid-range phone
    pg.click('#mhShopSelLink')
    ms = ev("(()=>{const t=performance.now(); mhShopSelMoveGo(); return performance.now()-t;})()")
    check(f'the Move button answers within 3 seconds on a slowed processor ({ms:.0f} ms)', ms < 3000)
    if ev("!!document.getElementById('mhShopSwapGo')"):
        ms2 = ev("(()=>{const t=performance.now(); mhShopSwapGo(); return performance.now()-t;})()")
        check(f'confirming the move answers within 3 seconds ({ms2:.0f} ms)', ms2 < 3000)
    check('all 42 moved', ev("mhShopLoad().items.filter(i=>i.shop==='Tesco').length") == 42)
    check(f'no page errors {errs}', not errs)
print('ALL PASS' if not bad else f'findings {len(bad)}')
