# p795 (21 Dec 2026): iron, B12, folate and red-cell markers can be logged with the lab's own In range / Out of range flag, survive reload and edit, drive the trend chip colour, and are translated. Figures are made-up test values, not anyone's results.
import sys; sys.path.insert(0, 'tests/personas')
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
def chk(c, m):
    if not c: f.add('BUG', m)
V = {'ferritin': 100, 'folate': 8, 'hb': 141, 'iron_sat': 30, 'mch': 33.5, 'mchc': 333, 'mcv': 101.5, 'rbc': 4.2, 'b12': 280, 'wbc': 4.5, 'potassium': 4.6, 'urea': 6.0, 'bilirubin': 11, 'ft4': 24.0}
FL = {'ferritin': 'in', 'folate': 'in', 'iron_sat': 'in', 'mch': 'out', 'mchc': 'in', 'mcv': 'out', 'rbc': 'out', 'b12': 'in', 'potassium': 'in', 'urea': 'in', 'bilirubin': 'in', 'ft4': 'out'}
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200)
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay').style.display='none'"); page.reload(); page.wait_for_timeout(1200)
    ev("logLabPanel('01/06/26', {mcv: 99.0, b12: 300}, [], 'Earlier', {mcv: 'in', b12: 'in'})")   # an earlier panel so trends have 2 points
    ev("switchTabById('settings')"); page.wait_for_timeout(400)
    ev("openLabPanelModal()"); page.wait_for_timeout(400)
    ev("document.getElementById('labPanelDate').value='2026-11-10'; document.getElementById('labPanelName').value='Test lab'")
    for k, v in V.items(): ev(f"document.getElementById('labMarker_{k}').value='{v}'")
    for k, v in FL.items(): ev(f"document.getElementById('labFlag_{k}').value='{v}'")
    chk(ev("!document.getElementById('labFlag_hb') && !document.getElementById('labFlag_wbc')"), 'markers with their own range got a lab flag choice')
    ev("confirmLabPanel()"); page.wait_for_timeout(500)
    page.reload(); page.wait_for_timeout(1200)
    p = ev("loadLabResults().find(e => e.labName === 'Test lab')")
    chk(p and all(abs(p['values'].get(k, -1) - v) < 1e-9 for k, v in V.items()), f'values not saved: {p and p["values"]}')
    chk(p and p.get('flags') == FL, f'flags not saved: {p and p.get("flags")}')
    ev("switchTabById('settings'); renderLabResultsSettings()"); page.wait_for_timeout(300)
    chk('(14 markers)' in ev("document.getElementById('labResultsListInner').textContent"), 'list does not say 14 markers')
    ev("openLabPanelModal(loadLabResults().find(e => e.labName === 'Test lab').id)"); page.wait_for_timeout(400)
    chk(ev("document.getElementById('labFlag_mcv').value") == 'out' and ev("document.getElementById('labMarker_b12').value") == '280', 'edit form did not show saved value and flag')
    ev("document.getElementById('labFlag_mcv').value='in'"); ev("confirmLabPanel()"); page.wait_for_timeout(300)
    chk(ev("loadLabResults().find(e => e.labName === 'Test lab').flags.mcv") == 'in', 'editing the flag did not save')
    ev("openLabPanelModal(loadLabResults().find(e => e.labName === 'Test lab').id); document.getElementById('labFlag_mcv').value='out'; confirmLabPanel()"); page.wait_for_timeout(300)
    ev("renderLabTrendChips()")
    chips = ev("[...document.querySelectorAll('#labTrendChips button')].map(b => ({t: b.textContent.trim(), c: b.style.borderColor}))")
    mcv = [c for c in chips if c['t'].startswith('MCV')]; b12 = [c for c in chips if c['t'].startswith('Vitamin B12')]
    chk(mcv and '⚠' in mcv[0]['t'], f'MCV chip not marked out of range though the lab flagged it out: {mcv}')
    chk(b12 and '⚠' not in b12[0]['t'], f'B12 chip marked out of range though flagged in range: {b12}')
    chk(ev("labIsOut({ref:null}, 5, 'out') && !labIsOut({ref:null}, 5, 'in') && !labIsOut({ref:null}, 5, null) && labIsOut({ref:[1,3]}, 5, null) && !labIsOut({ref:[1,3]}, 5, 'in')"), 'labIsOut logic wrong')
    # German
    import json; de = json.load(open('lang/de.json', encoding='utf-8'))
    ev("localStorage.setItem('mh_lang','de')"); page.reload(); page.wait_for_timeout(2500)
    ev("openLabPanelModal()"); page.wait_for_timeout(800)
    t = ev("document.getElementById('labPanelModalBody').textContent")
    for k in ('Iron, B12 & Folate', 'Ferritin', 'Vitamin B12', 'Iron Saturation', 'Thyroid', 'Potassium', 'Urea', 'Total Bilirubin', 'Free T4'):
        chk(de[k] in t, f'not translated in German: {k}')
    chk('Laborhinweis' in t and 'Lab flag' not in t, 'lab flag choice not translated in German')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
