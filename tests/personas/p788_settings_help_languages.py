"""p788 (18 Dec 2026): twelve more Settings help paragraphs (check-in reminder time, Termux note, Health Connect, spoken answers, mic button, Premium Max switch, Premium voice, badges, incomplete days) show in all eight language packs on the real Settings screen, not English."""
import sys, json, re, html; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
src = open(f'{root_dir}/maxhealth.html', encoding='utf-8').read()
PRE = ['Off by default: an incomplete day', 'Pick the time of day you want the nudge', 'Keeping Termux and the MaxedHealth launcher', 'Opens the MaxedHealth launcher', 'When Max answers a question in the Max conversation',
       'Tap the round microphone button at the bottom', 'Premium is coming soon. Until it opens, this switch', 'The voice Premium Max answers in', 'Badges count days in a row', 'Social mode marks the days', 'Say Max, Hey Max, Okay Max or Hi Max', 'Each line is the average a day']
ITEMS = []
for m in re.finditer(r'data-id="([^"]+)" data-text="([^"]*)"', src):
    t = html.unescape(m.group(2))
    for p in PRE:
        if t.startswith(p): ITEMS.append((m.group(1), t))
if len(ITEMS) != 12: f.add('BUG', f'expected 12 help slots, found {len(ITEMS)}')
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500); ev = page.evaluate
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        ev(f"localStorage.setItem('mh_lang','{code}');0"); page.goto('http://localhost:5757/'); page.wait_for_timeout(3500)
        for hid, t in ITEMS:
            if hid == 'nutrientcover':
                page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3500)
                ev("switchTabById('reports')"); page.wait_for_timeout(1500); ev("renderNutrientCover()"); page.wait_for_timeout(800)
            if t not in d: f.add('BUG', f'{code}: no translation for {t[:45]}'); continue
            got = ev(f"(()=>{{const e=document.getElementById('help-{hid}');return e?e.textContent.trim():null}})()")
            if got is None: f.add('BUG', f'{code}: help-{hid} not on the Settings page')
            elif not got.startswith(d[t]): f.add('BUG', f'{code}: {hid} shows {got[:50]!r}')
            elif re.search(r'Try it first|Watch it on video|Try it in the demo|Read how it works', got): f.add('BUG', f'{code}: {hid} help still has English link text: {got[-60:]!r}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
