"""Persona 649 (v3.10.1643): Drinks line in the exported reports (clinical view on screen and copy text, Weekly summary copy text). Only when drinks were logged; counts only, no drink names; nothing when none."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); page = ctx.new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    def seed(n_pints):
        ev("saveLibrary([{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}])")
        ev("(n => { const f = k => { const d = new Date(); d.setDate(d.getDate() - k); return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); };"
           "state.history = Array.from({length: 6}, (_, i) => ({ date: f(i), totals: {kcal: 2000, protein: 100, carbs: 40, fat: 80}, log: i < n ? [{name:'Pint Of Lager', description:'Pint Of Lager', kcal:200, carbs:12, protein:2, fat:0, amount:'568ml', items:[{name:'Pint Of Lager', amount:'568ml'}]}] : [{name:'Eggs', description:'Eggs', kcal:150, carbs:1, protein:12, fat:10}] })); })(%d)" % n_pints)
    seed(0); ev("generateOncologyView()"); page.wait_for_timeout(300)
    if 'DRINKS' in ev("document.getElementById('exportOutput').innerText").upper(): f.add('BUG', '1: no Drinks section when none logged')
    if 'Drinks:' in (ev("window._oncologyText") or ''): f.add('BUG', '2: no Drinks text when none logged')
    seed(3); ev("generateOncologyView()"); page.wait_for_timeout(300)
    t = ev("document.getElementById('exportOutput').innerText")
    if 'DRINKS' not in t.upper() or '3 of 6 logged days with a drink' not in t: f.add('BUG', f'3: clinical section: {t[-400:]}')
    if '7.2 alcohol units' not in t: f.add('BUG', f'4: units in clinical section: {t[-400:]}')
    tx = ev("window._oncologyText")
    if 'Drinks: 3 of 6 logged days' not in tx: f.add('BUG', f'5: copy text: {tx[-300:]}')
    if 'Lager' in t.split('DRINKS')[-1][:400] or 'Lager' in tx: f.add('BUG', '6: drink names leaked')
    ev("_exportMode='personal'; generateWeeklySummary()"); page.wait_for_timeout(300)
    wt = ev("window._weeklySummaryText || ''")
    if wt and 'Drinks:' not in wt: f.add('BUG', f'7: weekly summary text: {wt[:300]}')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
