"""Persona 632: the 3-AI check says it uses 3 of your AI answers, unless you use your own AI key (then no note)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); page = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    if ev("mhAi3Cost()") != 'Uses 3 of your AI answers': f.add('BUG', 'no note without own key')
    ev("localStorage.setItem('mh_apikey','sk-test')")
    if ev("mhAi3Cost()") != '': f.add('BUG', 'note should be hidden with own key')
    ev("localStorage.removeItem('mh_apikey')")
    for l in ('fr','de','es','it','pt','nl','pl','tr'):
        if 'Uses 3 of your AI answers' not in ev(f"fetch('lang/{l}.json').then(r=>r.text())"): f.add('BUG', f'missing translation {l}')
    for e in errs: f.add('BUG', 'page error ' + e)
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
