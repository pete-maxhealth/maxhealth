"""Persona 669 (v3.10.1671): protein-goal and water-goal streak badges."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 700}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""(() => { const g = getTargets().standard.protein; state.history = []; for (let i = 1; i <= 8; i++) { const d = new Date(); d.setDate(d.getDate() - i); const ds = String(d.getDate()).padStart(2,'0') + '/' + String(d.getMonth()+1).padStart(2,'0') + '/' + String(d.getFullYear()).slice(2); state.history.push({ date: ds, totals: { kcal: 1500, protein: i === 8 ? 0 : g + 5, carbs: 20, fat: 50 }, water_ml: i <= 4 ? 2100 : 500, mode: 'standard', log: [] }); } saveState(); })()""")
    r = ev("({p: mhBadgeRun(d => { const t = getTargets(); return (d.totals.protein||0) >= t.standard.protein; }, () => false), w: MH_BADGE_DEFS.find(d => d.id === 'water').cur(), pr: MH_BADGE_DEFS.find(d => d.id === 'protein').cur()})")
    if r['pr'] != 7: f.add('BUG', f'1: protein run should be 7 (8th day missed), got {r}')
    if r['w'] != 4: f.add('BUG', f'2: water run should be 4, got {r}')
    ev("mhBadgesSet(true)"); ev("document.getElementById('mhBadgeOverlay')?.remove()")
    it = ev("mhBadgesLoad().items")
    if '7' not in (it.get('protein', {}).get('earned') or {}) or '3' not in (it.get('water', {}).get('earned') or {}): f.add('BUG', f'3: earned levels {it}')
    ev("mhBadgesRefresh(true)"); txt = ev("document.getElementById('badgesRows')?.innerText || ''")
    if 'Protein goal streak' not in txt or 'Water goal streak' not in txt: f.add('BUG', f'4: rows show both ({txt[:200]!r})')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
