"""Persona 605 (v3.10.1569): pick your own AIs for the food check. Add Claude / ChatGPT / Gemini / any OpenAI-style address with your own key, tick which ones answer, test, reorder, remove (confirm), reload; the check asks exactly those, straight from the device; one failing AI does not stop the others; with none ticked the shared three are used; the keys never reach a backup, a transfer, or the page text; no horizontal overflow."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
ANS = 'KCAL: 400\nPROTEIN: 30\nFAT: 20\nCARBS: 25\nPORTION_G: 150\nPORTION_KCAL: 400'
CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}
calls = []
def handler(route, req):
    u = req.url
    if req.method == 'OPTIONS': return route.fulfill(status=204, headers=CORS)
    calls.append({'url': u, 'h': dict(req.headers), 'b': req.post_data or ''})
    if 'api.anthropic.com' in u: body = {'content': [{'type': 'text', 'text': ANS}]}
    elif 'generativelanguage' in u: body = {'candidates': [{'content': {'parts': [{'text': ANS.replace('400', '420', 1)}]}}]}
    elif 'api.openai.com' in u: return route.fulfill(status=401, headers=CORS, content_type='application/json', body=json.dumps({'error': {'message': 'Incorrect API key provided: sk-OPENAIKEY9999'}}))
    elif 'llm.example.test' in u: body = {'choices': [{'message': {'content': ANS.replace('400', '380', 1)}}]}
    elif 'workers.dev' in u: body = {'claude': {'ok': True, 'text': ANS}, 'gemini': {'ok': True, 'text': ANS}, 'openai': {'ok': True, 'text': ANS}}
    else: return route.abort()
    route.fulfill(status=200, headers=CORS, content_type='application/json', body=json.dumps(body))
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), handler)
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev("localStorage.setItem('mh_topic_manage','ai')"); ev("switchTab && switchTab('manage')"); page.wait_for_timeout(600)
    ev("toggleSection && document.getElementById('set-aiprovider-wrap').style.display==='none' && toggleSection('set-aiprovider','set-aiprovider-wrap','set-aiprovider-icon')")
    check('the card is on the AI Provider screen', ev("!!document.getElementById('myAIsCard') && document.getElementById('set-aiprovider-wrap').contains(document.getElementById('myAIsCard'))"))
    check('with nothing added it says the shared check is used', 'shared' in ev("document.getElementById('myAIsStatus').textContent"))
    # shared path first
    r = ev("mhRunMultiAI('x').then(m=>({own:m.own,names:m.providers.map(p=>p.name)}))")
    check('none ticked: the shared three are used', r['own'] is False and r['names'] == ['Claude', 'Gemini', 'ChatGPT'], r)
    check('the asking line names the shared three', ev("mhMultiAIAsking()") == 'Asking Claude, Gemini and ChatGPT independently')
    # validation
    ev("document.getElementById('myAIKey').value=''; mhMyAIsAdd()"); check('a key is required', 'key' in ev("document.getElementById('myAIHint').textContent").lower() and ev("mhMyAIs().length") == 0)
    ev("document.getElementById('myAIType').value='custom'; mhMyAIsFormType()"); check('Other shows the address box', ev("document.getElementById('myAIBase').offsetParent!==null"))
    ev("document.getElementById('myAIBase').value='not a url'; document.getElementById('myAIModel').value='m'; mhMyAIsAdd()"); check('a bad address is refused', ev("mhMyAIs().length") == 0)
    def add(t, key, label='', base='', model=''):
        ev("(a)=>{document.getElementById('myAIType').value=a[0];mhMyAIsFormType();document.getElementById('myAIKey').value=a[1];document.getElementById('myAILabel').value=a[2];document.getElementById('myAIBase').value=a[3];document.getElementById('myAIModel').value=a[4];mhMyAIsAdd();}" if False else "0")
        page.evaluate("""(a)=>{document.getElementById('myAIType').value=a[0];mhMyAIsFormType();document.getElementById('myAIKey').value=a[1];document.getElementById('myAILabel').value=a[2];document.getElementById('myAIBase').value=a[3];document.getElementById('myAIModel').value=a[4];mhMyAIsAdd();}""", [t, key, label, base, model])
    add('claude', 'sk-ant-CLAUDEKEY1111'); add('gemini', 'GEMINIKEY2222'); add('openai', 'sk-OPENAIKEY9999'); add('custom', 'CUSTOMKEY3333', 'Groq', 'https://llm.example.test/v1/', 'llama-x')
    check('four AIs listed, all ticked', ev("mhMyAIs().length") == 4 and ev("document.querySelectorAll('#myAIsList [data-myai] input[type=checkbox]:checked').length") == 4)
    check('the list shows only the last four characters of each key', '1111' in ev("document.getElementById('myAIsList').innerText") and 'CLAUDEKEY' not in ev("document.getElementById('myAIsList').innerText"))
    check('the status says 4 will be used', '4 of your AIs' in ev("document.getElementById('myAIsStatus').textContent"))
    page.reload(); page.wait_for_timeout(1200); check('they survive a reload', ev("mhMyAIs().length") == 4)
    # the check
    calls.clear()
    r = ev("estimateNutritionViaTripleAI('150g chicken').then(m=>({n:m.providers.length,names:m.providers.map(p=>p.name),parsed:m.providers.map(p=>!!p.parsed),err:m.providers.map(p=>p.result&&p.result.error||'')}))")
    check('four answers come back, named as added (custom uses its own name)', r['n'] == 4 and r['names'] == ['Claude', 'Gemini', 'ChatGPT', 'Groq'], r)
    check('the three that answered are parsed; the failing one is not', r['parsed'] == [True, True, False, True], r['parsed'])
    check('the failing AI says why, without showing its key', 'Incorrect API key' in r['err'][2] and 'OPENAIKEY9999' not in r['err'][2], r['err'][2])
    calls[:] = [c for c in calls if 'gstatic' not in c['url']]
    urls = [c['url'] for c in calls]
    check('every call went straight to its provider; the shared worker was not used', len(calls) == 4 and not any('workers.dev' in u for u in urls), urls)
    cl = next(c for c in calls if 'anthropic' in c['url']); ge = next(c for c in calls if 'generativelanguage' in c['url']); cu = next(c for c in calls if 'example.test' in c['url'])
    check('Claude call carries its key and the browser-access header', cl['h'].get('x-api-key') == 'sk-ant-CLAUDEKEY1111' and cl['h'].get('anthropic-dangerous-direct-browser-access') == 'true')
    check('Gemini key is in a header, not the address', ge['h'].get('x-goog-api-key') == 'GEMINIKEY2222' and 'GEMINIKEY' not in ge['url'] and 'gemini-2.5-flash' in ge['url'])
    check('the other address is used with its model and /chat/completions', cu['url'] == 'https://llm.example.test/v1/chat/completions' and json.loads(cu['b'])['model'] == 'llama-x' and cu['h'].get('authorization') == 'Bearer CUSTOMKEY3333', cu['url'])
    check('the asking line names them', ev("mhMultiAIAsking()") == 'Asking Claude, Gemini, ChatGPT and Groq independently' or 'Groq' in ev("mhMultiAIAsking()"))
    # compare card works with 4
    ev("(()=>{const c=document.createElement('div');c.id='tcmp';document.body.appendChild(c);return estimateNutritionViaTripleAI('150g chicken').then(m=>renderTripleAICompare(c,'150g chicken',m.providers,m.agreementNote));})()")
    check('the compare card counts four', '4 independent estimates' in ev("document.getElementById('tcmp').innerText"))
    # toggle, reorder, test, remove
    first = ev("mhMyAIs()[0].id"); ev(f"mhMyAIsToggle('{first}')"); check('unticking leaves three', ev("mhMyAIsOn().length") == 3 and 'Claude' not in ev("mhMultiAIAsking()"))
    ev(f"mhMyAIsToggle('{first}')"); ev(f"mhMyAIsMove('{first}',1)"); check('move down reorders', ev("mhMyAIs()[1].id") == first); ev(f"mhMyAIsMove('{first}',-1)"); check('move up restores', ev("mhMyAIs()[0].id") == first)
    ev(f"mhMyAIsTest('{first}')"); page.wait_for_timeout(600); check('Test says it answered', 'answered' in ev("document.getElementById('myAIsStatus').textContent"), ev("document.getElementById('myAIsStatus').textContent"))
    oid = ev("mhMyAIs()[2].id"); ev(f"mhMyAIsTest('{oid}')"); page.wait_for_timeout(600); st = ev("document.getElementById('myAIsStatus').textContent"); check('a failing Test says why, without the key', 'Incorrect API key' in st and 'OPENAIKEY' not in st, st)
    # keys never leave
    full = ev("JSON.stringify(buildFullBackupPayload())"); x = ev("JSON.stringify(mhxCollect({settings:true, library:true, recipes:true, history:true, routines:true, supplements:true}))")
    check('no key in the full backup', not re.search('CLAUDEKEY|GEMINIKEY|OPENAIKEY|CUSTOMKEY', full))
    check('no key in a transfer payload', not re.search('CLAUDEKEY|GEMINIKEY|OPENAIKEY|CUSTOMKEY', x))
    # layout
    ev("document.getElementById('myAIsCard').scrollIntoView()"); page.wait_for_timeout(200)
    check('no sideways overflow in the card', ev("(()=>{const c=document.getElementById('myAIsCard').getBoundingClientRect();return c.right<=window.innerWidth+1 && document.documentElement.scrollWidth<=window.innerWidth+1})()"))
    page.screenshot(path='/tmp/claude-0/-home-claude-maxhealth/f4493aaf-30bf-5abb-b8b7-bc1b15c5e32b/scratchpad/p605.png')
    # remove with confirm
    ev(f"mhMyAIsRemove('{oid}')"); page.wait_for_timeout(300); check('Remove asks first', ev("!!document.querySelector('.app-modal-overlay')") and ev("mhMyAIs().length") == 4)
    ev("document.querySelector('.app-modal-overlay #appModalConfirm, .app-modal-overlay .app-modal-confirm, .app-modal-overlay button:last-of-type').click()"); page.wait_for_timeout(300)
    check('confirming removes it and its key', ev("mhMyAIs().length") == 3 and 'OPENAIKEY' not in ev("localStorage.getItem('mh_myais_keys')"))
    # demo mode never spends
    calls.clear(); ev("localStorage.setItem('mh_demo_active','1')"); r = ev("mhRunMultiAI('x').then(m=>m.providers.map(p=>p.result.ok))"); ev("localStorage.removeItem('mh_demo_active')")
    check('demo mode answers with a sample and makes no call', all(r) and not calls, calls)
    # all removed -> shared again
    for i in ev("mhMyAIs().map(a=>a.id)"): ev(f"mhMyAIsSave(mhMyAIs().filter(x=>x.id!=='{i}'))")
    r = ev("mhRunMultiAI('x').then(m=>m.own)"); check('with none left the shared check returns', r is False)
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
