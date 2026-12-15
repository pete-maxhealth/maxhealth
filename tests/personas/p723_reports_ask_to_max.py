"""Persona 723 (one door, step 4, 14 Dec 2026): the Reports "Ask AI" box. Premium (preview switch): a typed question goes to Ask Max (sheet opens, question is the first turn, follow-up works), the box is cleared,
and Reports' own answer area is not written. Full Summary (isFullSummary / override question) and free users keep the inline answer as before. Empty question still toasts. The web-search guard still comes first. AI stubbed. NOT covered: a real AI answer, a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._prompts=[]; window.callHealthAI=async (p)=>{window._prompts.push(p); return {ok:true,text:'STUB ANSWER '+window._prompts.length}}; localStorage.setItem('mh_premium_preview','0')})()")
    ev("switchTab('insights', document.getElementById('maintab-insights')); switchSubTab('insights','reports',document.getElementById('insightstab-reports'))"); pg.wait_for_timeout(700)
    # free: inline
    ev("document.getElementById('rptAskInput').value='How am I doing?'; askReportsAI()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex', '1: free question opened Max')
    chk('STUB ANSWER' in ev("document.getElementById('rpt-ask-text').textContent"), '1b: free answer not inline')
    # premium
    ev("localStorage.setItem('mh_premium_preview','1'); window._mhMaxThread=[]; window._prompts=[]; document.getElementById('rpt-ask-text').textContent=''")
    ev("document.getElementById('rptAskInput').value='How am I doing?'; askReportsAI()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '2: Premium question did not open Max')
    th = ev("window._mhMaxThread"); chk(len(th) == 2 and th[0]['t'] == 'How am I doing?' and th[1]['t'].startswith('STUB ANSWER'), f'3: thread {th}')
    chk(ev("document.getElementById('rptAskInput').value") == '', '4: the question box was not cleared')
    chk('STUB ANSWER' not in ev("document.getElementById('rpt-ask-text').textContent"), '5: Premium also wrote an inline answer')
    ev("mhMaxClose(); window._mhMaxThread=[]; window._prompts=[]")
    # full summary keeps its path
    ev("askReportsAI('Give me a full summary of everything.', true)"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex' and 'STUB ANSWER' in ev("document.getElementById('rpt-ask-text').textContent"), '6: Full Summary no longer inline')
    # web-search guard first
    ev("window._mhMaxThread=[]; window._prompts=[]; document.getElementById('rptAskInput').value='Use web search to find trials'; askReportsAI()"); pg.wait_for_timeout(500)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex' and not ev("window._prompts.length"), '7: web-search question was sent somewhere')
    ev("document.getElementById('rptAskInput').value=''; askReportsAI()"); chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex', '8: empty question opened Max')
    ev("localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
