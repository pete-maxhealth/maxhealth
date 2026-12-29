"""Persona 812 (Pete, 29 Dec): select some or all on the shopping list and move them to another shop; select cupboard foods and mark binned or others ate; a link from the list to Use soon. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok):
    print(('  ok  ' if ok else '  [FAIL] ') + n); ok or bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch()
    for scheme in ('light', 'dark'):
        pg = br.new_context(viewport={'width': 360, 'height': 780}, service_workers='block', color_scheme=scheme).new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        asked = []
        def off(route):
            from urllib.parse import urlparse, parse_qs
            q = parse_qs(urlparse(route.request.url).query)['search_terms'][0].lower(); asked.append(q)
            prods = [{'product_name':'Zzqx Oat Biscuits','brands':'Tesco','nutriments':{'energy-kcal_100g':450,'proteins_100g':7,'carbohydrates_100g':62}}] if 'oat' in q else ([{'product_name':'Zzqx Red Leicester','brands':'Tesco','nutriments':{'energy-kcal_100g':400,'proteins_100g':24,'carbohydrates_100g':0.1,'fat_100g':33}}] if 'leicester' in q else [])
            route.fulfill(json={'products': prods}, headers={'access-control-allow-origin':'*'})
        pg.route('**/world.openfoodfacts.org/**', off)
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev = pg.evaluate
        ev("state.onboarded=true; saveState(); applyTheme('%s')" % ('light' if scheme=='light' else 'midnight')); ev("document.getElementById('onboardingOverlay')?.remove()")
        ev("""(()=>{ const day=n=>{const d=new Date(Date.now()+n*86400000);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
          const s=mhShopLoad(); s.shops=['Asda','Butchers']; s.shop='Asda'; s.def='Asda'; s.items=[]; ['Zzqx Apples','Zzqx Bread','Zzqx Milk'].forEach((n,i)=>{mhShopSetAdd(s,n,'own','',null); s.items[s.items.length-1].shop='Asda'; s.items[s.items.length-1].checked=i===2;}); mhShopSave(s);
          ['Zzqx Kimchi','Zzqx Cheddar','Zzqx Ham'].forEach((n,i)=>{mhStockTrack(n,{base:'g',pack:400,shop:'Asda'}); mhStockSetLevel(mhShopKey(n),400); const o=mhStockLoad(); o.items[mhShopKey(n)].useBy=day([1,2,-2][i]); mhStockSave(o);}); })()""")
        ev("applyTheme('%s')" % ('light' if scheme=='light' else 'midnight')); ev("window.mhShopIsShut = () => false"); ev("localStorage.setItem('mh_shop_pane','list'); mhShopOpen()"); pg.wait_for_timeout(500)
        shops = lambda: ev("mhShopLoad().items.filter(i=>i.name.startsWith('Zzqx')).sort((a,b)=>a.name.localeCompare(b.name)).map(i=>i.shop+(i.checked?'*':''))")
        link = ev("document.getElementById('mhShopSoonLink')?.innerText||''")
        check(f'{scheme}: link shows use soon and past use-by ({link!r})', 'Use soon (2)' in link and 'Past use-by (1)' in link)
        pg.click('#mhShopSelLink'); pg.wait_for_timeout(200)
        check(f'{scheme}: From is the shop with the list, all ticked', ev("_shopUi.from+'|'+document.querySelectorAll('[data-selrow] input:checked').length") == 'Asda|2')
        pg.click('[data-selall]'); pg.click('[data-selrow] >> text=Zzqx Apples'); pg.select_option('#mhMoveTo','Butchers'); pg.screenshot(path=f'/tmp/sel_list_{scheme}.png')
        pg.click('#mhMoveGo'); pg.wait_for_timeout(300)
        check(f'{scheme}: one item moved, others stay', shops() == ['Butchers', 'Asda', 'Asda*'])
        pg.click('.toast .toast-undo'); pg.wait_for_timeout(300)
        check(f'{scheme}: undo puts it back', shops() == ['Asda', 'Asda', 'Asda*'])
        pg.click('#mhShopSelLink'); pg.select_option('#mhMoveTo','Butchers'); pg.click('#mhMoveGo'); pg.wait_for_timeout(300)
        got = shops()[:3]
        check(f'{scheme}: select all moves every row, basket ticks kept ({got})', got == ['Butchers', 'Butchers', 'Butchers*'])
        pg.click('#mhShopSoonLink'); pg.wait_for_timeout(500)
        check(f'{scheme}: link opens cupboards with Use soon showing', ev("document.querySelectorAll('[data-soon-row]').length") == 2)
        lv = lambda: ev("['Zzqx Kimchi','Zzqx Cheddar','Zzqx Ham'].map(n=>mhStockLoad().items[mhShopKey(n)].level)")
        pg.click('#mhCbSelBtn'); pg.click('[data-soon-row="Zzqx Kimchi"]'); pg.click('[data-cbselx]'); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/sel_cb_{scheme}.png')
        pg.click('[data-cbbin]'); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/sel_confirm_{scheme}.png')
        check(f'{scheme}: asks first, nothing taken yet', lv() == [400, 400, 400])
        ev("[...document.querySelectorAll('button')].filter(b=>/^(yes|ok|confirm)/i.test(b.innerText.trim())&&b.offsetParent).pop().click()"); pg.wait_for_timeout(400)
        check(f'{scheme}: binned the two chosen only ({lv()})', lv() == [0, 400, 0])
        check(f'{scheme}: recorded as waste', ev("(mhStockLoad().waste||[]).length") == 2)
        pg.click('.toast .toast-undo'); pg.wait_for_timeout(400)
        check(f'{scheme}: undo restores amounts, dates and waste', lv() == [400, 400, 400] and ev("(mhStockLoad().waste||[]).length") == 0 and ev("Object.values(mhStockLoad().items).filter(i=>i.name.startsWith('Zzqx')&&i.useBy).length") == 3)
        pg.click('#mhCbSelBtn'); pg.click('[data-cbselall]'); pg.click('[data-cbothers]'); pg.wait_for_timeout(300)
        ev("[...document.querySelectorAll('button')].filter(b=>/^(yes|ok|confirm)/i.test(b.innerText.trim())&&b.offsetParent).pop().click()"); pg.wait_for_timeout(400)
        check(f'{scheme}: others ate takes all, not counted as waste', lv() == [0, 0, 0] and ev("(mhStockLoad().waste||[]).length") == 0)
        pg.reload(); pg.wait_for_timeout(1500)
        check(f'{scheme}: stays after reload', lv() == [0, 0, 0] and shops()[:3] == ['Butchers', 'Butchers', 'Butchers*'])
        ev("window.mhShopIsShut = () => false")
        ev("""(()=>{ saveLibrary([{id:'a',name:'Asda Zzqx Greek Yoghurt 500g',kcal:90,protein:5,carbs:4,fat:5,portion:'100g'},{id:'t',name:'Tesco Zzqx Greek Yoghurt 450g',kcal:95,protein:5,carbs:4,fat:6,portion:'100g'},{id:'t2',name:'Tesco Zzqx Mature Cheddar',kcal:400,protein:25,carbs:0,fat:34,portion:'100g'}]);
          const s=mhShopLoad(); s.shops=['Asda','Tesco']; s.shop='Asda'; s.items=[]; ['Asda Zzqx Greek Yoghurt 500g','Asda Zzqx Cheddar','Asda Zzqx Oat Biscuits','Zzqx Soap'].forEach(n=>{mhShopSetAdd(s,n,'own','',null); s.items[s.items.length-1].shop='Asda';}); mhShopSave(s); })()""")
        ev("localStorage.setItem('mh_shop_pane','list'); mhShopOpen()"); pg.wait_for_timeout(500)
        names = lambda: ev("mhShopLoad().items.map(i=>i.shop+':'+i.name).sort()")
        before = names()
        pg.click('#mhShopSelLink'); pg.select_option('#mhMoveTo','Tesco'); pg.click('#mhMoveGo'); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/swap_{scheme}.png')
        opts = ev("[...document.querySelectorAll('[data-swap]')].map(e=>e.options[e.selectedIndex].text+'|'+e.options.length)")
        check(f'{scheme}: exact match picked, near match only offered ({opts})', sorted(opts) == sorted(['Tesco Zzqx Greek Yoghurt 450g|2', 'Keep as it is|2', 'Tesco Zzqx Oat Biscuits · public library|2']))
        check(f'{scheme}: library answered first, public library only asked for the others ({asked})', len(asked) == 2 and not any('yoghurt' in q for q in asked))
        row = '[data-swaprow]:has-text("Asda Zzqx Cheddar")'
        pg.click(row + ' [data-swapopen]'); pg.fill(row + ' input', 'leicester'); pg.click(row + ' [data-swapfind]'); pg.wait_for_timeout(600)
        pg.select_option(row + ' select', label='Tesco Zzqx Red Leicester · public library')
        check(f'{scheme}: nothing moves before Move is pressed', names() == before)
        pg.click('#mhShopSwapGo'); pg.wait_for_timeout(300)
        check(f'{scheme}: swapped and moved ({names()})', names() == sorted(['Tesco:Tesco Zzqx Greek Yoghurt 450g', 'Tesco:Tesco Zzqx Red Leicester', 'Tesco:Tesco Zzqx Oat Biscuits', 'Tesco:Zzqx Soap']))
        lib = ev("loadLibrary().filter(f=>/Leicester|Oat/.test(f.name)).map(f=>[f.name,f.kcal,'fat' in f, 'fibre' in f])")
        check(f'{scheme}: public picks saved to the library with only the figures given ({lib})', sorted(lib) == [['Tesco Zzqx Oat Biscuits',450,False,False],['Tesco Zzqx Red Leicester',400,True,False]])
        pg.click('.toast .toast-undo'); pg.wait_for_timeout(300)
        check(f'{scheme}: undo restores names and shop', names() == before)
        ev("(()=>{mhStockTrack('Zzqx Rice',{base:'g',shop:'Asda'}); mhStockSetLevel(mhShopKey('Zzqx Rice'),500); mhShopPaneSet('stock'); mhCbState().tab='all';})()"); pg.wait_for_timeout(300)
        ev("_shopUi.cbSelMode=true; _shopUi.cbSel={[mhShopKey('Zzqx Rice')]:true}; mhShopRender()"); pg.click('[data-cbmove="Tesco"]'); pg.wait_for_timeout(300)
        check(f'{scheme}: cupboard food now bought at Tesco', ev("mhStockLoad().items[mhShopKey('Zzqx Rice')].shop") == 'Tesco')
        check(f'{scheme}: no page errors {errs}', not errs)
print('ALL PASS' if not bad else f'findings {len(bad)}')
