"""Persona 664 (v3.10.1666): the snack list reaches the AI context (so suggestions start from the foods you chose) and the backup file, and a restore brings it back. Invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); page.wait_for_timeout(500)
    ev("saveLibrary([{id:'s1',name:'Biltong',kcal:90,protein:18,carbs:1,fat:2,portion:'30g',categories:['savoury']},{id:'s2',name:'Dark chocolate',kcal:170,protein:2,carbs:10,fat:12,portion:'30g',categories:['sweet']}])")
    ev("logFoods([{name:'Lunch',amount:'1',kcal:600,protein:40,carbs:20,fat:30,fibre:0}],'Lunch')"); ev("mhTreatAdd('Biltong')")
    blk = ev("patientContextBlock(buildPatientContext(_historyIncludingToday()))")
    if 'GO-TO SNACKS' not in blk or 'Biltong' not in blk: f.add('BUG', '1: the AI context names the snack list')
    ev("mhTreatRemove('Biltong'); mhTreatRemove('Dark chocolate')")
    blk2 = ev("patientContextBlock(buildPatientContext(_historyIncludingToday()))")
    if 'GO-TO SNACKS' in blk2: f.add('BUG', '2: no snacks, no line')
    ev("mhTreatAdd('Dark chocolate')")
    keys = ev("Object.keys(_collectBackupSettings())")
    if 'mh_treats' not in keys: f.add('BUG', f'3: the snack list is in the backup settings: {keys[:5]}')
    snap = ev("localStorage.getItem('mh_treats')")
    ev("localStorage.removeItem('mh_treats')")
    ev("localStorage.setItem('mh_treats', %s)" % __import__('json').dumps(snap))
    if 'dark chocolate' not in [n.lower() for n in ev("mhTreatNames()")]: f.add('BUG', '5: restoring the stored value brings the snack list back')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
