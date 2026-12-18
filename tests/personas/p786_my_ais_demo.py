"""p786 (18 Dec 2026): My AIs in a demo persona: shows its own sample AIs (never the real person's), adding/ticking/removing in the demo never touches real storage, Verify across AIs answers with a labelled sample from the ticked ones, and exiting the demo brings the real list back. Invented AI entry, no key sent anywhere."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
REAL = [{'id': 'aireal1', 'type': 'claude', 'label': 'Zzreal AI', 'key': 'sk-REAL-SECRET', 'model': '', 'base': '', 'on': True}]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2000); ev = page.evaluate
    ev("localStorage.setItem('mh_myais_keys', %s);0" % json.dumps(json.dumps(REAL)))
    page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3500)
    names = ev("mhMyAIs().map(a=>a.label)")
    if names != ['Sample Claude', 'Sample ChatGPT', 'Sample Gemini']: f.add('BUG', f'demo list: {names}')
    ev("mhMyAIsRender()"); page.wait_for_timeout(300)
    st = ev("document.getElementById('myAIsStatus').textContent"); html = ev("document.getElementById('myAIsList').innerText")
    if '2 of your AIs' not in st: f.add('BUG', f'demo status: {st}')
    if 'Zzreal' in html or 'Zzreal' in ev("document.body.innerText"): f.add('BUG', "the real person's AI name shows in the demo")
    if 'sk-REAL' in ev("document.documentElement.outerHTML"): f.add('BUG', 'real key text is in the page during the demo')
    # add, untick and remove inside the demo
    ev("document.getElementById('myAIType').value='openai';document.getElementById('myAIKey').value='sk-typed-in-demo';document.getElementById('myAILabel').value='Zzdemo extra';mhMyAIsAdd()"); page.wait_for_timeout(300)
    if 'Zzdemo extra' not in ev("mhMyAIs().map(a=>a.label)"): f.add('BUG', 'adding in the demo did not show')
    ev("mhMyAIsToggle('aidemo1')"); on = ev("mhMyAIsOn().map(a=>a.label)")
    if 'Sample Claude' in on or 'Zzdemo extra' not in on: f.add('BUG', f'ticks in the demo: {on}')
    real = ev("localStorage.getItem('mh_myais_keys')")
    if json.loads(real) != REAL: f.add('BUG', f'real storage changed during the demo: {real[:120]}')
    # Verify across AIs in the demo uses the ticked sample AIs and says it is a sample
    r = ev("mhRunMultiAI('x').then(r=>({own:r.own,names:r.providers.map(p=>p.name),txt:r.providers.map(p=>p.result.text)}))")
    if not r['own'] or 'Sample ChatGPT' not in r['names'] or any('Sample answer' not in t for t in r['txt']): f.add('BUG', f'multi-AI in demo: {r}')
    # leave the demo: the real list is back
    ev("exitDemoMode()"); page.wait_for_timeout(2500)
    back = ev("mhMyAIs().map(a=>a.label)")
    if back != ['Zzreal AI']: f.add('BUG', f'after exit: {back}')
    if ev("window._demoMyAIs") not in (None,): f.add('BUG', 'demo list not cleared on exit')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
