"""p779 (18 Dec 2026): polyols uniform in more places: the insight 'in ceiling' tests, goal badge carbs, Max's today readout and the AI/share carb wording all follow the carb method (Net = total minus polyols)."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
src = open(__file__.rsplit('/tests/', 1)[0] + '/maxhealth.html').read()
bad = re.findall(r'\(d\.totals\??\.carbs ?\|\| ?0\) ?(?:<=|>) ?carbCeilFor', src)
if bad: f.add('BUG', f'{len(bad)} insight ceiling test(s) still use raw carbs against the ceiling')
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width':390,'height':700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    T = "{kcal:1000,protein:50,fat:10,carbs:40,polyols:30}"
    ev("localStorage.setItem('mh_carb_method','net');0")
    r = ev(f"carbsPhrase({T})")
    if '10g net carbs' not in r or '40g total minus 30g polyols' not in r: f.add('BUG', f'net phrase: {r}')
    r = ev("carbsPhrase({carbs:40,polyols:0})")
    if 'no polyols' not in r: f.add('BUG', f'net phrase without polyols: {r}')
    r = ev(f"MH_BADGE_MEASURES.carbs.day({{totals:{T}}})")
    if r != 10: f.add('BUG', f'goal badge carbs under Net = {r}, want 10')
    got = ev(f"(()=>{{let t='';const o=window.addBubble;window.addBubble=(x)=>{{t+=x}};try{{handleTodaySummaryQuery('how am i doing today',{T},{{kcal:2000,protein:100,carbs:20}})}}finally{{window.addBubble=o}};return t}})()")
    if 'Carbs: 10g net' not in got: f.add('BUG', f"Max today readout under Net: {got[:120]}")
    ev("localStorage.setItem('mh_carb_method','gross');0")
    r = ev(f"carbsPhrase({T})")
    if r != '40g carbs': f.add('BUG', f'total phrase: {r}')
    r = ev(f"MH_BADGE_MEASURES.carbs.day({{totals:{T}}})")
    if r != 40: f.add('BUG', f'goal badge carbs under Total = {r}, want 40')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
