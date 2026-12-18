"""p785 (18 Dec 2026): My AIs for the food check shows in all eight language packs (label, form, buttons, status lines, test and remove wording). Invented AI entry, no key sent anywhere."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(2500); ev = page.evaluate
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        ev(f"localStorage.setItem('mh_lang','{code}');localStorage.setItem('mh_myais_keys', JSON.stringify([{{id:'aiqq1',type:'claude',label:'Zzqx',key:'sk-test',model:'',base:'',on:true}}]));0")
        page.reload(); page.wait_for_timeout(3500)
        ev("mhMyAIsRender()"); page.wait_for_timeout(600)
        got = ev("""(()=>{const g=id=>document.getElementById(id);const lab=[...document.querySelectorAll('.settings-label')].find(e=>e.querySelector('[onclick*="help-myais"]'));const hp=document.getElementById('help-myais');
          return {help: hp?hp.textContent.trim():null, label: lab?lab.firstChild.textContent.trim():null, add: g('myAIAddBtn').textContent.trim(), namePh: g('myAILabel').placeholder, keyPh: g('myAIKey').placeholder,
                  test: [...document.querySelectorAll('#myAIsList button')].map(x=>x.textContent.trim()), status: g('myAIsStatus').textContent.trim(), hint: g('myAIHint').textContent.trim()}})()""")
        want = lambda k: d[k] if k in d else (f.add('BUG', f'{code}: no translation for {k[:40]}') or k)
        if got['label'] != want('My AIs for the food check'): f.add('BUG', f"{code}: label {got['label']!r}")
        hk = [k for k in d if k.startswith('Add any AI you trust with your own key')][0]
        if got['help'] != d[hk]: f.add('BUG', f"{code}: help text {(got['help'] or '')[:60]!r}")
        if got['add'] != want('Add this AI'): f.add('BUG', f"{code}: add button {got['add']!r}")
        if got['namePh'] != want('Name (optional)'): f.add('BUG', f"{code}: name placeholder {got['namePh']!r}")
        if want('Test') not in got['test'] or want('Remove') not in got['test']: f.add('BUG', f"{code}: row buttons {got['test']}")
        if got['status'] != want('{0} of your AIs will check foods, instead of the shared three.').replace('{0}', '1'): f.add('BUG', f"{code}: status {got['status']!r}")
        if got['hint'] != want('Get your key at console.anthropic.com'): f.add('BUG', f"{code}: hint {got['hint']!r}")
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
