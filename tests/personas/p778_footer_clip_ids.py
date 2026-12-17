"""p778 (17 Dec 2026): the Missed day sheet footer opens the 'Forgot to log a day?' clip and the Statistics footer opens the Compare Metrics clip, not the channel page or the old Statistics intro."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width':390,'height':700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    q = "id=>{const o=document.getElementById(id),f=o&&o.querySelector('.mh-sheet-foot');return f?[...f.querySelectorAll('a')].map(a=>a.getAttribute('href')).join(' '):''}"
    r = ev(q, 'missedDayModal'); 
    if 'Ig6-XUVWVBU' not in r: f.add('BUG', f'missed day footer: {r}')
    r = ev(q, 'view-stats')
    if 'LFpIJBUfGTk' not in r or 'fY2eo6Wta5E' in r: f.add('BUG', f'statistics footer: {r}')
    r = ev(q, 'mhMaxModal')
    if 'NraVi3i75YI' not in r: f.add('BUG', f'max footer changed: {r}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
