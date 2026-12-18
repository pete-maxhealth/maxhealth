"""p792 (18 Dec 2026): the photo-estimate card's 'Margin of error' line and its help panel translate in all eight packs (all four panel variants: with/without the 'gap is inside the noise' sentence, with/without the steps adjustment). Strings are the exact ones the card builds (source checked below)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
src = open(f'{root_dir}/maxhealth.html', encoding='utf-8').read()
for frag in ['Margin of error about ±${noise} kcal/day.', 'The gap is inside the noise, so the photo estimates cannot be shown to be off. ', 'Burn implied by the later period: ${f0(A.implied)} vs ${f0(B.implied)} kcal/day in the baseline', '(adjusted ${actAdj > 0', 'kcal/day for the steps difference)']:
    if frag not in src: f.add('BUG', f'card source changed, test strings stale: {frag[:40]}')
G = 'The gap is inside the noise, so the photo estimates cannot be shown to be off. '
B = 'Burn implied by the later period: 2310 vs 2200 kcal/day in the baseline'
A = ' (adjusted -50 kcal/day for the steps difference)'
CASES = ['Margin of error about ±350 kcal/day.', G + B + '.', G + B + A + '.', B + '.', B + A + '.']
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(service_workers='block').new_page()
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500)
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        page.evaluate(f"localStorage.setItem('mh_lang','{code}');0"); page.goto('http://localhost:5757/'); page.wait_for_timeout(3000)
        for c in CASES:
            r = page.evaluate("c=>mhLangPat(c, MH_L.dict)", c)
            if not r or r == c: f.add('BUG', f'{code}: not translated: {c[:45]}'); continue
            if '{' in r or 'kcal' not in r: f.add('BUG', f'{code}: bad result {r[:60]!r}')
            if '2310' in c and not ('2310' in r and '2200' in r): f.add('BUG', f'{code}: numbers lost {r[:60]!r}')
            if '-50' in c and '-50' not in r: f.add('BUG', f'{code}: adjustment lost {r[:60]!r}')
            if '350' in c and '350' not in r: f.add('BUG', f'{code}: margin lost {r[:60]!r}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
