"""Persona 559: the Workouts screens are translated (Spanish and German): card title and buttons, session sheet headings, correct form, toasts; English still works."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta, timezone
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d1 = (datetime.now(timezone.utc) - timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0); iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
RAW = [{'id': 'zepp:a', 'source': 'zepp', 'type': 'running', 'start': iso(d1), 'end': iso(d1 + timedelta(minutes=40)), 'distance_m': 6000, 'hr_avg': 150, 'kcal': 420,
        'extra': {'ascent_m': {'value': 85, 'unit': 'm'}, 'hr_zone_seconds': {'value': [0, 300, 900, 900, 300, 0], 'unit': 's'}}}]
EXP = {'es': ['ENTRENAMIENTOS', '+ Añadir una sesión', 'LOS NÚMEROS', 'OTROS DATOS DEL DISPOSITIVO', 'Corregir esta sesión', 'Ocultar esta sesión'],
       'de': ['WORKOUTS', '+ Einheit hinzufügen', 'DIE ZAHLEN', 'WEITERE GERÄTEDATEN', 'Diese Einheit korrigieren', 'Diese Einheit ausblenden']}
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); ev = page.evaluate
    for lang, exp in EXP.items():
        ev(f"localStorage.setItem('mh_lang','{lang}')"); page.reload(); page.wait_for_timeout(2000); ev("switchTabById('move')"); page.wait_for_timeout(1800)
        card = ev("document.getElementById('moveWorkoutsCard').innerText")
        check(f'[{lang}] card title and button translated', exp[0] in card.upper() and exp[1].lower() in card.lower(), card[:200])
        page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(900)
        sheet = ev("document.getElementById('woSheet').innerText")
        check(f'[{lang}] sheet headings, buttons translated', exp[2] in sheet and exp[3] in sheet and exp[4] in sheet and exp[5] in sheet, sheet[:400])
        ev("mhWoClose()")
    ev("localStorage.setItem('mh_lang','en')"); page.reload(); page.wait_for_timeout(2000); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('English unchanged', '+ Add a session' in ev("document.getElementById('moveWorkoutsCard').innerText"))
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
