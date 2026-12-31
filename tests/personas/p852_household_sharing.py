"""Persona 852 (v3.10.1967, hidden preview: household sharing). Two phones join with a ten-minute code and keep cupboards, shopping list, recipes and food library in step; no health data is
sent; deletions travel and do not come back; newest edit wins; nothing ping-pongs or duplicates; Undo, remove phone and leave work. The Worker is an in-test stand-in with the same rules
as licence-worker.js (the real one is tested in tests/worker/household_worker_test.mjs). Invented data. NOT covered: real phones, the deployed Worker."""
import sys, re, json, base64; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
HH, INV, SENT = {}, {}, []; N = [0]
def worker(route):
    b = json.loads(route.request.post_data or '{}'); a = b.get('action')
    def ans(code, o): route.fulfill(status=code, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(o))
    def nid(): N[0] += 1; return 'm%d' % N[0]
    if a == 'hh_create':
        if not b.get('token'): return ans(403, {'ok': False, 'error': 'Licence not valid'})
        hid, mid = 'h1', nid(); HH[hid] = {'owner': mid, 'm': {mid: {'name': b['name'], 'auth': b['auth']}}}; return ans(200, {'ok': True, 'hid': hid, 'mid': mid})
    if a == 'hh_join':
        inv = INV.pop(b.get('code'), None)
        if not inv: return ans(404, {'ok': False, 'error': 'No invite with that code. It may have timed out.'})
        mid = nid(); HH[inv['hid']]['m'][mid] = {'name': b['name'], 'auth': b['auth']}; return ans(200, {'ok': True, 'hid': inv['hid'], 'mid': mid, 'sealed': inv['sealed']})
    h = HH.get(b.get('hid')); me = h and h['m'].get(b.get('mid'))
    if not me or me['auth'] != b.get('auth'): return ans(403, {'ok': False, 'code': 'not_member', 'error': 'This phone is no longer in that household.'})
    if a == 'hh_invite':
        code = 'ABCD%04d' % (2222 + len(INV)); code = code.replace('0', '2').replace('1', '3'); INV[code] = {'hid': b['hid'], 'sealed': b['sealed']}; return ans(200, {'ok': True, 'code': code, 'ttl': 600})
    if a == 'hh_sync':
        if 'blob' in b: N[0] += 1; me['blob'] = b['blob']; me['rev'] = 'r%d' % N[0]; SENT.append(b['blob'])
        out = []
        for k, m in h['m'].items():
            o = {'id': k, 'name': m['name'], 'owner': k == h['owner'], 'me': k == b['mid']}
            if 'rev' in m:
                o['rev'] = m['rev']; o['at'] = 1
                if k != b['mid'] and b.get('seen', {}).get(k) != m['rev']: o['blob'] = m['blob']
            out.append(o)
        return ans(200, {'ok': True, 'members': out})
    if a == 'hh_leave':
        h['m'].pop(b.get('target'), None); return ans(200, {'ok': True})
    ans(400, {'ok': False})
tok = base64.urlsafe_b64encode(json.dumps({'id': 'x', 'tier': 'premium', 'exp': 4102444800}).encode()).decode().rstrip('=') + '.sig'
FOOD = lambda i, n, **k: dict({'id': i, 'name': n, 'kcal': 100, 'protein': 5, 'carbs': 5, 'fat': 5, 'portion': '100g'}, **k)
with fresh_server(), sync_playwright() as p:
    br = p.chromium.launch(); errs = []
    def phone(premium):
        pg = br.new_context(viewport={'width': 360, 'height': 780}, service_workers='block').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
        pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort()); pg.route(re.compile(r'workers\.dev/licence'), worker)
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(2500)
        pg.evaluate("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb'); window._mhLibQuiet=true; window.appConfirm=function(m,y){y&&y();}")
        if premium: pg.evaluate("localStorage.setItem('mh_licence', %s)" % J(tok))
        return pg
    A, B = phone(True), phone(False); a, bb = A.evaluate, B.evaluate
    a("mhxOpen()"); A.wait_for_timeout(300); chk('Household sharing' not in A.inner_text('#mhXferOverlay'), '1: visible without the preview switch')
    for q in (a, bb): q("localStorage.setItem('mh_household_on','1')")
    # each phone has its own things, and one they both added separately
    a("(()=>{saveLibrary(%s); mhStockTrack('Rice',{base:'each',shop:'Tesco'}); {const s=mhShopLoad(); mhShopSetAdd(s,'Milk','quick','',''); mhShopSave(s);};})()" % J([FOOD('a1', 'Alpha Loaf')]))
    bb("(()=>{saveLibrary(%s); mhStockTrack('Beans',{base:'each',shop:'Asda'}); {const s=mhShopLoad(); mhShopSetAdd(s,'Jam','quick','',''); mhShopSave(s);}; {const s=mhShopLoad(); mhShopSetAdd(s,'Milk','quick','',''); mhShopSave(s);};})()" % J([FOOD('b1', 'Bravo Soup')]))
    a("state.weightLog=[{date:'2026-01-01',kg:81.234}]; saveState()")
    names = lambda q: q("({lib:loadLibrary().map(x=>x.name).sort().join(), stock:Object.values(mhStockLoad().items).map(x=>x.name+':'+x.shop).sort().join(), list:mhShopLoad().items.map(x=>x.name).sort().join()})")
    a("mhxOpen(); mhHhOpen()"); A.fill('#mhHhName', 'Alex phone'); a("mhHhDo('create')"); A.wait_for_function("_mhx.hhMsg && _mhx.hhMsg!=='Working…'", timeout=30000)
    a("mhHhDo('invite')"); A.wait_for_function("!!_mhx.hhCode", timeout=30000); code = A.inner_text('#mhHhCode'); chk(re.fullmatch(r'[A-Z2-9]{4}(-[A-Z2-9]{4}){3}', code), f'2: code {code}')
    A.screenshot(path='/tmp/lay/hh_a.png')
    bb("mhxOpen(); mhHhOpen()"); B.fill('#mhHhName', 'Sam phone'); B.fill('#mhHhCodeIn', code.lower()); bb("mhHhDo('join')"); B.wait_for_function("_mhx.hhMsg && _mhx.hhMsg!=='Working…'", timeout=30000)
    chk(bb("!!mhHhLoad()"), '3: join failed ' + str(bb("_mhx.hhMsg")))
    def sync(q): r = q("mhHhSync()"); chk(r.get('ok'), f'sync failed {r}'); return r
    sync(a); sync(bb); sync(a)
    na, nb = names(a), names(bb)
    chk(na == nb, f'4: phones differ {na} {nb}')
    chk(na['lib'] == 'Alpha Loaf,Bravo Soup' and na['stock'] == 'Beans:Asda,Rice:Tesco' and na['list'].count('Jam') == 1 and na['list'].count('Milk') == 1, f'5: merged {na}')
    chk(not any(w in J([a("mhxCollect(MH_HH_SEL)")]) for w in ('81.234', 'weightLog')), '6: health data in the pack')
    chk(not any(x in b for b in SENT for x in ('Alpha', 'Bravo', 'Jam')), '7: plain text reached the server')
    n = len(SENT); r = [sync(a), sync(bb), sync(a), sync(bb)]; chk(sum(x['changes'] for x in r) == 0 and len(SENT) - n <= 2, f'8: ping-pong {[x["changes"] for x in r]} sends {len(SENT)-n}')
    # deletions travel and stay gone
    A.wait_for_timeout(50); a("(()=>{mhStockUntrack(mhShopKey('Beans')); saveLibrary(loadLibrary().filter(x=>x.name!=='Bravo Soup')); const s=mhShopLoad(); s.items=s.items.filter(x=>x.name!=='Jam'); mhShopSave(s);})()")
    sync(a); sync(bb); sync(a); sync(bb); na, nb = names(a), names(bb)
    chk(na == nb and 'Beans' not in na['stock'] and 'Bravo' not in na['lib'] and 'Jam' not in na['list'], f'9: deletions {na} {nb}')
    # newest edit wins, both directions
    B.wait_for_timeout(50); bb("saveLibrary(loadLibrary().map(x=>x.name==='Alpha Loaf'?Object.assign({},x,{kcal:222}):x)); mhStockTrack('Rice',{base:'each',shop:'Aldi'})")
    sync(bb); sync(a); sync(bb)
    for q, who in ((a, 'A'), (bb, 'B')):
        chk(q("loadLibrary().find(x=>x.name==='Alpha Loaf').kcal") == 222 and 'Rice:Aldi' in names(q)['stock'], f'10: newest edit not on {who} {names(q)}')
    # undo on A puts the last sync back and it does not spring back
    B.wait_for_timeout(50); bb("(()=>{const s=mhShopLoad(); mhShopSetAdd(s,'Kippers','quick','',''); mhShopSave(s);})()"); sync(bb); sync(a); chk('Kippers' in names(a)['list'], '11: add did not arrive')
    a("mhxUndo()"); A.wait_for_timeout(500); chk('Kippers' not in names(a)['list'], '12: undo'); sync(a); sync(bb); sync(a)
    chk('Kippers' not in names(a)['list'] and 'Kippers' in names(bb)['list'], f'13: after undo {names(a)} {names(bb)}')
    # screen, remove, reload
    a("mhxOpen(); mhHhOpen()"); A.wait_for_timeout(300); t = A.inner_text('#mhXferOverlay'); chk('Sam phone' in t and '(this phone)' in t and 'Sync now' in t and 'never shared' in t, f'14: screen {t[:400]!r}')
    A.screenshot(path='/tmp/lay/hh_a2.png')
    A.reload(); A.wait_for_timeout(2500); a("window.appConfirm=function(m,y){y&&y();}"); chk(a("!!mhHhLoad() && mhHhFlag()"), '15: lost on reload')
    a("mhxOpen(); mhHhOpen()"); A.wait_for_timeout(300); A.click('#mhXferOverlay .mh-hh-row button:has-text("Remove")'); A.wait_for_timeout(800)
    before = names(bb); r = bb("mhHhSync()"); chk(r.get('out') and bb("!mhHhLoad()") and names(bb) == before, f'16: removed phone keeps its copy and stops {r}')
    a("mhHhDo('leave')"); A.wait_for_timeout(800); chk(a("!mhHhLoad()") and 'Start a household' in A.inner_text('#mhXferOverlay'), '17: leave')
    chk(not errs, f'18: page errors {errs}'); br.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
