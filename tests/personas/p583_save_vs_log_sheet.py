"""Persona 583 (v3.10.1543): Enter amount sheet says what Save and Log each do, and after Save says it is saved but not logged; Log is still there; reopening resets; nothing logged by Save."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    p = b.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); p.on('pageerror', lambda e: errs.append(str(e)[:200]))
    p.goto('http://localhost:5757/'); p.wait_for_timeout(1200); ev = p.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
    def open_sheet():
        ev("openFoodSearch()"); p.wait_for_timeout(300)
        ev("""document.getElementById('foodResults').innerHTML='<div class="food-result-item" data-name="Zzz test oats" data-brand="" data-kcal="380" data-prot="11" data-carb="60" data-fat="7" data-fibre="9" data-sugars="1" data-satfat="1" data-salt="0.01" data-polyols="0" data-ing="oats"></div>'; selectFoodResult(0)"""); p.wait_for_timeout(300)
        ev("document.getElementById('foodAmountGrams').value='40'; updateFoodAmountScaled()")
    open_sheet()
    t = lambda s: ev("(document.querySelector('%s')||{}).textContent||''" % s).strip()
    if 'Save to library' not in t('.food-amount-save'): f.add('BUG', 'Save button does not say library: ' + t('.food-amount-save'))
    if 'adds it to today' not in t('#foodAmountBtnHint'): f.add('BUG', 'hint missing')

    before = ev("typeof todayLog!=='undefined' ? todayLog.length : -1")
    ev("saveFoodToLibraryFromPanel()"); p.wait_for_timeout(300)
    if 'Saved' not in t('.food-amount-save'): f.add('BUG', 'button does not confirm save: ' + t('.food-amount-save'))
    if 'Not logged yet' not in t('#foodAmountBtnHint'): f.add('BUG', 'hint does not say not logged')
    if not ev("(()=>{const r=document.querySelector('.food-amount-log').getBoundingClientRect();return r.height>0&&r.bottom<=innerHeight+1})()"): f.add('BUG', 'Log not reachable after Save')
    names = ev("loadLibrary().map(l=>l.name)"); 
    if not any('zzz test oats' in str(n).lower() for n in names): f.add('BUG', 'not in library after Save ' + str(names[-3:]))
    if ev("typeof todayLog!=='undefined' ? todayLog.length : -1") != before: f.add('BUG', 'Save logged something')
    ev("closeFoodSearch()"); p.wait_for_timeout(200); open_sheet()
    if 'Save to library' not in t('.food-amount-save') or 'Not logged yet' in t('#foodAmountBtnHint'): f.add('BUG', 'reopen did not reset')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
