"""Persona 668 (v3.10.1671): the AI context carries the person's badge streaks only when badges are on (warm, never a target), and the badge store travels in a backup."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
SEED = open(__file__.rsplit('/', 1)[0] + '/p666_badges_slice1.py').read().split('SEED = """')[1].split('"""')[0]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("(" + SEED + ")(40, 0)"); ev("logFoods([{name:'Lunch',amount:'1',kcal:600,protein:40,carbs:20,fat:30,fibre:0}],'Lunch')")
    blk = ev("patientContextBlock(buildPatientContext(_historyIncludingToday()))")
    if 'STREAK BADGES' in blk: f.add('BUG', '1: nothing about badges in the AI context while they are off')
    ev("mhBadgesSet(true)"); ev("document.getElementById('mhBadgeOverlay')?.remove()")
    blk = ev("patientContextBlock(buildPatientContext(_historyIncludingToday()))")
    if 'STREAK BADGES' not in blk or 'Logging streak' not in blk or 'levels earned 7, 14, 30' not in blk: f.add('BUG', f'2: streaks and earned levels in the AI context when on ({blk[blk.find("THEIR STREAK") : blk.find("THEIR STREAK") + 200]!r})')
    if 'never scold' not in blk: f.add('BUG', '3: the line says never to scold a broken streak')
    if 'mh_badges' not in ev("Object.keys(_collectBackupSettings())"): f.add('BUG', '4: the badge store travels in a backup')
    ev("mhBadgesSet(false)")
    blk = ev("patientContextBlock(buildPatientContext(_historyIncludingToday()))")
    if 'STREAK BADGES' in blk: f.add('BUG', '5: switching off removes the line again')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
