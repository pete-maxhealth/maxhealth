"""p789 (18 Dec 2026): the 90-day range buttons (Trends, Reports) and the 'Use N as my TDEE' button show in all eight languages, not English."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500); ev = page.evaluate
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        ev(f"localStorage.setItem('mh_lang','{code}');0"); page.reload(); page.wait_for_timeout(3500)
        for eid in ['trendsBtn90', 'rpt-range-90']:
            t = ev(f"(()=>{{const e=document.getElementById('{eid}');return e?e.textContent.trim():null}})()")
            if t != d.get('90 Days'): f.add('BUG', f'{code}: {eid} shows {t!r}, want {d.get("90 Days")!r}')
        if '90 Days' not in d or 'Use {0} as my TDEE' not in d: f.add('BUG', f'{code}: pack lacks 90 Days or the TDEE button'); continue
        want = d['Use {0} as my TDEE'].replace('{0}', '2310')
        got = ev("mhLangPat('Use 2310 as my TDEE', MH_L.dict)")
        if got != want: f.add('BUG', f'{code}: TDEE button pattern gives {got!r}, want {want!r}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
