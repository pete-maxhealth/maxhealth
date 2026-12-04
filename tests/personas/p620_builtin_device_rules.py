"""Persona 620: every built-in device in Manage devices shows its "Built in:" file-pattern line, including "Zepp/Amazfit" (Pete, 4 Dec 2026). Demo persona, invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    r = ev("({z:mhBuiltinRule('Zepp/Amazfit'), a:mhBuiltinRule('Amazfit'), w:mhBuiltinRule('Withings'), r:mhBuiltinRule('RingConn'), h:mhBuiltinRule('Health Connect'), g:mhBuiltinRule('Garmin'), x:mhBuiltinRule('Unknown Watch')})")
    if 'zip starting with a number' not in r['z']: f.add('BUG', f'1: Zepp/Amazfit has no built-in rule: {r}')
    for k in 'awrhg':
        if not r[k]: f.add('BUG', f'2: rule missing for {k}: {r}')
    if r['x']: f.add('BUG', f'3: an unknown device invented a rule: {r["x"]!r}')
    html = ev("renderDeviceManageList()")
    import re
    for dev, want in [('RingConn', 'zip starting'), ('Withings', 'export_'), ('Zepp/Amazfit', 'zip starting with a number'), ('Garmin', 'Garmin data folder'), ('Health Connect', 'health_connect_export')]:
        m = re.search(re.escape(dev) + r'(.{0,260}?)</span>', html, re.S)
        if not m or 'Built in:' not in m.group(1) or want not in m.group(1): f.add('BUG', f'4: {dev} row has no matching Built in line: {m.group(1)[:120] if m else None!r}')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
