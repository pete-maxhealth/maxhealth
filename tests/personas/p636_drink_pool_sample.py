"""Persona 636 (v3.10.1629): starter drinks pool, their groups, and Clear sample data when cupboards are turned on.
Drinks add to the library once (idempotent) with strength, source starter and a drinks group; foods untouched; the alcohol card counts a logged starter drink; remove drinks leaves foods and own items;
editing a starter drink makes it yours; turning cupboards on asks once (auto clears only the unused, never the used; choose lets you tick; keep makes them yours); never asked again; Settings can reopen it; reload."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("saveLibrary([{name:'My own food',kcal:100,protein:1,carbs:1,fat:1,portion:'100g'}])")
    r = ev("mhPoolApply('med', {drinks:true})")
    nd = ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter'&&typeof x.abv==='number').length")
    if r['drinks'] < 60 or nd != r['drinks']: f.add('BUG', f'1: drinks added {r} lib {nd}')
    if r['foods'] < 100: f.add('BUG', f'2: foods still added {r}')
    r2 = ev("mhPoolApply('med', {drinks:true})")
    if r2['drinks'] or r2['foods']: f.add('BUG', f'3: second apply not idempotent {r2}')
    cats = ev("(()=>{const o={};mhPackLoadCurrent('library').filter(x=>typeof x.abv==='number'&&x.source==='starter').forEach(x=>(x.categories||[]).filter(c=>c.startsWith('drinks: ')).forEach(c=>o[c]=(o[c]||0)+1));return o})()")
    for g in ['shorts', 'beer', 'wine', 'cocktails', '0% alcohol', 'soft']:
        if not cats.get('drinks: ' + g): f.add('BUG', f'4: no drinks in group {g}: {cats}')
    bad = ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter'&&typeof x.abv==='number'&&(!x.portion||!(x.kcal>=0)||x.carbs==null)).map(x=>x.name)")
    if bad: f.add('BUG', f'5: drinks missing portion or figures {bad[:3]}')
    g = ev("(()=>{const x=mhPackLoadCurrent('library').find(i=>i.name.toLowerCase()==='gordon\\'s london dry gin');return x&&[x.abv,x.portion,x.kcal,x.carbs,x.categories.join()]})()")
    if g != [37.5, '25ml', 52, 0, 'alcohol,drinks: shorts']: f.add('BUG', f'6: gin {g}')
    zero = ev("mhPackLoadCurrent('library').find(i=>i.name.toLowerCase()==='coca-cola (330ml can)')")
    if not zero or zero['abv'] != 0 or 'alcohol' in zero['categories']: f.add('BUG', f'7: cola {zero}')
    # a logged starter drink counts as units
    ev("state.history=[{date:new Date().toLocaleDateString('en-GB',{day:'2-digit',month:'2-digit',year:'2-digit'}),log:[{id:1,description:'Stella Artois (pint)',items:[{name:'Stella Artois (pint)',amount:'568ml',kcal:206,protein:2,carbs:13,fat:0}],kcal:206,protein:2,carbs:13,fat:0}],totals:{kcal:206,protein:2,carbs:13,fat:0}}]; saveState()")
    u = ev("mhAlcoholLog(state.history[0].log)")
    if abs(u['units'] - 2.6) > 0.05: f.add('BUG', f'8: pint of 4.6% should be 2.6 units, got {u}')
    # remove only drinks
    rm = ev("mhPoolRemove('drinks')")
    if rm['drinks'] != nd or rm['foods'] != 0: f.add('BUG', f'9: remove drinks {rm}')
    if ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter').length") < 100: f.add('BUG', '10: foods gone with the drinks')
    if not ev("mhPackLoadCurrent('library').some(x=>x.name.toLowerCase()==='my own food')"): f.add('BUG', '11: own food removed')
    ev("mhPoolApply('med', {drinks:true, drinksOnly:true})")
    # edit makes it yours
    i = ev("mhPackLoadCurrent('library').findIndex(x=>x.name.toLowerCase()==='carling (pint)')")
    ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(500)
    ev("document.getElementById('librarySearch').value='Carling'; renderLibrary()"); page.wait_for_timeout(500)
    i = ev("loadLibrary().findIndex(x=>x.name.toLowerCase()==='carling (pint)')")
    ev(f"openLibraryEdit({i})"); page.wait_for_timeout(300)
    ev(f"document.getElementById('lib-edit-kcal-{i}').value = '199'; saveLibraryEdit({i})"); page.wait_for_timeout(300)
    ed = ev("loadLibrary().find(x=>x.name.toLowerCase()==='carling (pint)')")
    if not ed or ed.get('source') == 'starter' or ed['kcal'] != 199: f.add('BUG', f'11b: an edited starter drink is yours now: {ed}')
    # Cupboards on asks once
    ev("localStorage.removeItem('mh_sample_asked'); mhStockSetOn(false)")
    ev("mhStockSetOn(true)"); page.wait_for_timeout(1000)
    if not ev("!!document.getElementById('mhSampleOverlay')"): f.add('BUG', '12: no sample question when cupboards turned on')
    ev("document.getElementById('mhSampleOverlay')?.remove()")
    # used items are not cleared automatically
    ev("state.history=[{date:'01/01/26',log:[{id:1,description:'Gin',items:[{name:'Gordon\\'s London Dry Gin',amount:'25ml',kcal:52,protein:2,carbs:13,fat:0},{name:'Mackerel, grilled',amount:'120g',kcal:300,protein:20,carbs:0,fat:20}],kcal:500,protein:22,carbs:13,fat:20}],totals:{kcal:500,protein:22,carbs:13,fat:20}}]; saveState()")
    before = ev("mhSampleItems().length")
    ev("mhSampleAsk(true)"); page.wait_for_timeout(300)
    ev("mhSampleAuto()"); page.wait_for_timeout(300)
    left = ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter').map(x=>x.name)")
    if sorted(x.lower() for x in left) != ["gordon's london dry gin", 'mackerel, grilled']: f.add('BUG', f'13: auto clear should keep only the used ones, kept {left}, before {before}')
    if ev("mhPackLoadCurrent('recipes').some(x=>x.source==='starter')"): f.add('BUG', '14: unused sample recipes left after auto clear')
    if not ev("mhPackLoadCurrent('library').some(x=>x.name.toLowerCase()==='my own food')"): f.add('BUG', '15: own food cleared')
    if ev("!!document.getElementById('mhSampleOverlay')"): f.add('BUG', '16: dialog still open')
    # asked once only
    ev("mhStockSetOn(false)"); ev("mhStockSetOn(true)"); page.wait_for_timeout(1000)
    if ev("!!document.getElementById('mhSampleOverlay')"): f.add('BUG', '17: asked a second time')
    # manual
    ev("mhPoolApply('med', {drinks:true})"); ev("mhSampleAsk(true)"); ev("mhSampleManual()"); page.wait_for_timeout(200)
    ticks = ev("document.querySelectorAll('.mhSampleTick').length"); on = ev("document.querySelectorAll('.mhSampleTick:checked').length")
    if not ticks or on != ticks - 2: f.add('BUG', f'18: manual list {ticks} ticks, {on} ticked (the 2 used ones start unticked)')
    ev("document.querySelectorAll('.mhSampleTick').forEach(c=>{if(c.checked&&c.closest('label').textContent.indexOf('Bombay')<0)c.checked=false})")
    ev("mhSampleManualApply()"); page.wait_for_timeout(300)
    gone = ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter'&&/Bombay/.test(x.name)).length")
    if gone: f.add('BUG', f'19: ticked Bombay not removed ({gone} left)')
    if ev("mhPackLoadCurrent('library').filter(x=>x.source==='starter').length") < 50: f.add('BUG', '20: unticked items were removed too')
    # keep
    ev("mhSampleAsk(true)"); ev("mhSampleKeepAsk()"); page.wait_for_timeout(200)
    if ev("mhPackLoadCurrent('library').some(x=>x.source==='starter')") or ev("mhPackLoadCurrent('recipes').some(x=>x.source==='starter')"): f.add('BUG', '21: kept items still tagged starter')
    n = ev("mhPackLoadCurrent('library').length")
    ev("mhPoolRemove()")
    if ev("mhPackLoadCurrent('library').length") != n: f.add('BUG', '22: removing starters took kept items')
    if ev("mhSampleItems().length") != 0 or ev("(mhSampleAsk(true), !!document.getElementById('mhSampleOverlay'))"): f.add('BUG', '23: asks with nothing to clear')
    # settings row
    ev("mhPoolApply('med',{drinks:true})"); ev("switchTab('settings')"); page.wait_for_timeout(300)
    html = ev("(mhPoolRender(), (document.getElementById('mhPoolRow')||{innerText:''}).innerText)")
    for w in ['Add starter foods and recipes', 'Remove starter drinks', 'Clear sample data']:
        if w not in html: f.add('BUG', f'24: settings row lacks "{w}": {html[:200]}')
    # reload keeps things
    page.reload(); page.wait_for_timeout(1500)
    if ev("mhPackLoadCurrent('library').filter(x=>typeof x.abv==='number').length") < 30: f.add('BUG', '25: drinks not kept after reload')
    if errs: f.add('BUG', 'page errors: ' + '; '.join(errs[:3]))
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
