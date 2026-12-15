"""Persona 724 (one door, step 5, 14 Dec 2026): Monthly Summary has "Talk this through with Max" after it is written, for Premium (preview switch) only. It sits in the same row and class as Copy all text,
opens the Max sheet, and the AI prompt carries the summary text. Free users never see it; before a summary exists it is hidden. The summary itself and its Copy / read-aloud buttons are unchanged. AI stubbed. NOT covered: a real AI answer, a phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def day(n): return {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'weight': 0, 'steps': 7000, 'log': [{'id': n*10+1, 'time': '12:00', 'description': 'Meal', 'kcal': 1800, 'protein': 90, 'carbs': 30, 'fat': 80}]}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("state.history = " + json.dumps([day(n) for n in range(1, 40)]) + "; saveState()")
    ev("switchTab('insights'); try{switchSubTab('insights','reports')}catch(e){}"); pg.wait_for_timeout(800)
    ev("window._prompts=[]; callHealthAI=async(p)=>{window._prompts.push(p); return {ok:true,text:'SUMMARY ZQX9 text'}}; localStorage.setItem('mh_premium_preview','0')")
    vis = "(()=>{const b=document.getElementById('gbmTalkMax'); return !!b && b.style.display!=='none'})()"
    chk(not ev(vis), '1: button visible before any summary')
    ev("generateGBMSummary()"); pg.wait_for_timeout(900)
    chk('ZQX9' in ev("document.getElementById('gbm-summary-text').textContent"), '2: the summary was not written')
    chk(not ev(vis), '3: free user sees the button')
    ev("localStorage.setItem('mh_premium_preview','1'); window._prompts=[]; generateGBMSummary()"); pg.wait_for_timeout(900)
    chk(ev(vis), '4: Premium does not see the button after a summary')
    sib = ev("(()=>{const b=document.getElementById('gbmTalkMax'); const o=b.parentElement.querySelector('button:not(#gbmTalkMax)'); return {same:b.className===document.querySelector('#gbm-summary-output .copy-btn').className, n:b.parentElement.querySelectorAll('#gbmTalkMax').length}})()")
    chk(sib['same'] and sib['n'] == 1, f'5: not uniform with neighbours {sib}')
    # v3.10.1787: Copy all text and the speaker button share one row; the speaker must stay small (it used to stretch to 249 px and squeeze Copy to 59 px at 390 px wide).
    rw = ev("(()=>{const r=document.querySelector('#gbm-summary-output div[style*=\"display:flex\"]'); return [...r.children].map(c=>Math.round(c.getBoundingClientRect().width))})()")
    chk(len(rw) == 2 and rw[0] >= 150 and rw[1] <= 80, f'5b: Copy / speaker row squeezed, widths {rw}')
    ev("window._mhMaxThread=[]; window._prompts=[]; document.getElementById('gbmTalkMax').click()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '6: Max sheet did not open')
    chk('ZQX9' in ev("window._prompts[0]||''") and 'Monthly summary shown' in ev("window._prompts[0]||''"), '7: Max prompt lacks the summary text')
    chk('SUMMARY ZQX9' in ev("document.getElementById('gbm-summary-text').textContent"), '8: the summary itself changed')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
