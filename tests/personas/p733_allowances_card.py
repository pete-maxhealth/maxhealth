"""Persona 733 (v3.10.1790): the 'Your allowances' card. A read-only GET /allowance (device + licence headers, nothing spent) fills AI answers left and spoken answers left; a failed check keeps the last known counts and says so; the Ko-fi footer sits inside the card; a 429 triggers a re-check; the problem report and the Health check carry a Credit line; when credit is the reason, the report flow explains it first."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
W = 'https://maxhealth-ai.bogginsuk.workers.dev/'
state = {'mode': 'ok', 'gets': [], 'posts': 0, 'ai': {'tier': 'starter', 'left': 7, 'of': 60, 'resets': 'never'}, 'sp': {'left': 3, 'of': 20, 'resets': 'tomorrow', 'pooled': True}}
cors = {'access-control-allow-origin': '*', 'access-control-allow-headers': 'Content-Type, X-MH-Device, X-MH-Licence', 'access-control-allow-methods': 'GET, POST, OPTIONS', 'access-control-expose-headers': 'X-MH-Remaining, X-MH-Tier'}
def h(route):
    r = route.request
    if r.method == 'OPTIONS': return route.fulfill(status=204, headers=cors)
    if r.method == 'GET' and r.url.split('?')[0].rstrip('/').endswith('/allowance'):
        state['gets'].append(dict(r.headers))
        if state['mode'] == 'down': return route.abort()
        if state['mode'] == 'old': return route.fulfill(status=405, headers=cors, body='Method not allowed')
        return route.fulfill(status=200, content_type='application/json', headers=cors, body=json.dumps({'ok': True, 'counters': True, 'ai': state['ai'], 'speech': state['sp']}))
    if r.method == 'POST':
        state['posts'] += 1
        if state['mode'] == 'limit': return route.fulfill(status=429, content_type='application/json', headers={**cors, 'x-mh-remaining': '0'}, body='{"error":{"message":"used up"}}')
        return route.fulfill(status=200, content_type='application/json', headers=cors, body='{"content":[{"type":"text","text":"hi"}]}')
    return route.fulfill(status=405, headers=cors, body='no')
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block')
    page = ctx.new_page(); errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    ctx.route(W + '**', h); ctx.route(W, h)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("state.onboarded=true; saveState(); localStorage.setItem('mh_licence','tok.sig'); localStorage.removeItem('mh_allow_status')"); page.reload(); page.wait_for_timeout(2600)
    page.evaluate("switchTab('settings'); switchSubTab('settings','manage')"); page.wait_for_timeout(500)
    T = lambda: page.evaluate("(()=>{const g=i=>(document.getElementById(i)||{}).textContent||'';return {line:g('aiAllowanceLine'),rows:g('mhAllowRows'),note:g('mhAllowNote'),card:!!document.getElementById('mhAllowCard'),ko:(document.getElementById('mhDonateCard')||{}).parentElement&&document.getElementById('mhDonateCard').parentElement.id,kotxt:g('mhDonateCard')}})()")
    if state['gets']: f.add('BUG', f"no allowance check may run at launch or when Settings opens (a failed call can flip the app offline), saw {len(state['gets'])}")
    # 1 check now fills everything and spends nothing
    page.evaluate("mhAllowanceCheck(true)"); page.wait_for_timeout(700); t = T()
    if not t['card']: f.add('BUG', 'allowances card missing')
    if 'Free AI answers left: 7' not in t['line']: f.add('BUG', f"AI line wrong {t['line']!r}")
    if 'Spoken answers left today: 3 of 20' not in t['rows']: f.add('BUG', f"spoken line wrong {t['rows']!r}")
    if 'Checked' not in t['note']: f.add('BUG', f"note {t['note']!r}")
    g = state['gets'][-1] if state['gets'] else {}
    if len(g.get('x-mh-device', '')) < 16 or g.get('x-mh-licence') != 'tok.sig': f.add('BUG', f'check did not send device+licence headers {list(g)}')
    if state['posts'] != 0: f.add('BUG', f"the check must not make a spending POST, saw {state['posts']}")
    if t['ko'] != 'mhAllowCard' or 'paid for by me' not in t['kotxt']: f.add('BUG', f"Ko-fi footer should sit inside the card {t['ko']} {t['kotxt'][:60]!r}")
    # 2 paused for everyone
    state['sp']['pooled'] = False; page.evaluate("mhAllowanceCheck(true)"); page.wait_for_timeout(600)
    if 'paused for everyone until next month' not in T()['rows']: f.add('BUG', 'pooled pause not shown')
    state['sp']['pooled'] = True; page.evaluate("mhAllowanceCheck(true)"); page.wait_for_timeout(600)
    # 3 failed check keeps last known and says so
    state['mode'] = 'down'; page.evaluate("mhAllowanceCheck(false)"); page.wait_for_timeout(600); t = T()
    if "last known" not in t['note'] or '3 of 20' not in t['rows']: f.add('BUG', f"failed check should keep last counts and say so {t}")
    state['mode'] = 'ok'
    # 3b an older Worker (405) says why, plainly
    state['mode'] = 'old'; page.evaluate("mhAllowanceCheck(true)"); page.wait_for_timeout(600)
    if 'server update' not in T()['note']: f.add('BUG', f"older Worker should be explained {T()['note']!r}")
    state['mode'] = 'ok'; page.evaluate("mhAllowanceCheck(true)"); page.wait_for_timeout(600)
    # 4 credit gone: report flow explains first, Credit line is in the report text and the health check
    state['ai'] = {'tier': 'topup', 'left': 0, 'of': 5, 'resets': 'tomorrow'}
    page.evaluate("mhReportBug()"); page.wait_for_timeout(900)
    msg = page.evaluate("(document.querySelector('.app-modal-overlay .app-modal-msg')||{}).textContent||''")
    if 'used up' not in msg or 'not a fault' not in msg: f.add('BUG', f'report flow did not explain credit first: {msg!r}')
    page.evaluate("document.querySelectorAll('.app-modal-overlay').forEach(e=>e.remove())")
    rep = page.evaluate("mhBuildBugReportText()")
    if 'Credit: ' not in rep or 'AI answers left 0 of 5' not in rep: f.add('BUG', f'report text lacks the Credit line {rep[-300:]!r}')
    page.evaluate("runAppHealthCheck()"); page.wait_for_timeout(4000)
    hc = page.evaluate("document.getElementById('appHealthCheckOutput').textContent")
    if 'ALLOWANCES' not in hc or 'not a fault' not in hc: f.add('BUG', 'health check lacks the allowances section')
    # 5 a refused request triggers a re-check
    state['mode'] = 'limit'; n = len(state['gets'])
    page.evaluate("fetch('%s',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'}).catch(()=>0)" % W.rstrip('/')); page.wait_for_timeout(1500)
    page.evaluate("fetch('%s',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'}).catch(()=>0)" % W.rstrip('/')); page.wait_for_timeout(1500)
    if not page.evaluate("localStorage.getItem('mh_allow_blocked')"): f.add('BUG', '429 not recorded')
    if len(state['gets']) <= n: f.add('BUG', '429 did not trigger a re-check')
    # 6 own key hides the AI allowance wording
    state['mode'] = 'ok'; page.evaluate("localStorage.setItem('mh_apikey','sk-x'); mhAllowRender(); mhAllowanceRefresh()"); page.wait_for_timeout(300); t = T()
    if 'own AI key' not in t['rows']: f.add('BUG', 'own key note missing')
    if page.evaluate("mhAllowIsCreditStop()"): f.add('BUG', 'own key must never count as a credit stop')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
