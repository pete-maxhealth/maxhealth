"""p788 (18 Dec 2026): sixteen more Settings help paragraphs (check-in reminder time, Termux note, Health Connect, spoken answers, mic button, Premium Max switch, Premium voice, badges, incomplete days) show in all eight language packs on the real Settings screen, not English."""
import sys, json, re, html; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
src = open(f'{root_dir}/maxhealth.html', encoding='utf-8').read()
PRE = ['Off by default: an incomplete day', 'Pick the time of day you want the nudge', 'Keeping Termux and the MaxedHealth launcher', 'Opens the MaxedHealth launcher', 'When Max answers a question in the Max conversation',
       'Tap the round microphone button at the bottom', 'Premium is coming soon. Until it opens, this switch', 'The voice Premium Max answers in', 'Badges count days in a row', 'Social mode marks the days', 'Say Max, Hey Max, Okay Max or Hi Max', 'Each line is the average a day', 'Logs automatically whenever your Activity Level', 'Multiplier derived from your 30-day', 'Walking: 2.8 / 3.5', 'Deliberately does not also subtract fibre']
norm = lambda s: ' '.join(s.split())
ITEMS = []
for m in re.finditer(r'data-id="([^"]+)" data-text="([^"]*)"', src):
    t = html.unescape(m.group(2))
    for p in PRE:
        if t.startswith(p): ITEMS.append((m.group(1), t))
if len(ITEMS) != 16: f.add('BUG', f'expected 16 help slots, found {len(ITEMS)}')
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
            # the app translates one text node (one line, between <br>s) at a time: every line must be in the pack
            segs = [' '.join(html.unescape(s).split()) for s in re.split(r'<br\s*/?>', t)]; segs = [s for s in segs if s]
            miss = [s for s in segs if s not in d]
            if miss: f.add('BUG', f'{code}: no translation for {miss[0][:45]}'); continue
            want = ''.join(''.join(d[s].split()) for s in segs)
            got = ev(f"(()=>{{const e=document.getElementById('help-{hid}');return e?e.textContent.trim():null}})()")
            if got is None: f.add('BUG', f'{code}: help-{hid} not on the Settings page'); continue
            gn = ''.join(got.split())
            if not gn.startswith(want): f.add('BUG', f'{code}: {hid} shows {got[:50]!r}')
            elif re.search(r'Try it first|Watch it on video|Try it in the demo|Read how it works', got): f.add('BUG', f'{code}: {hid} help still has English link text: {got[-60:]!r}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
