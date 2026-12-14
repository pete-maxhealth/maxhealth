"""Persona 720 (one door, step 2, 14 Dec 2026): Compare "Ask AI to read this comparison" and Timing advice hand their question to Ask Max for Premium (preview switch), with the screen's figures as context.
Free: unchanged, the answer is written inline (Reports / the timing box) and the Max sheet stays shut. "Note to a clinician" (forThem) stays inline even for Premium. AI is stubbed. NOT covered: a real AI answer, or a phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._prompts=[]; window.callHealthAI=async (p)=>{window._prompts.push(p); return {ok:true,text:'STUB ANSWER '+window._prompts.length}}})()")
    ev("localStorage.removeItem('mh_ai_coach'); localStorage.setItem('mh_premium_preview','0')")
    ev("switchTab('insights', document.getElementById('maintab-insights'))"); 
    ev("switchSubTab('insights','timing',document.getElementById('insightstab-timing'))" ) if ev("!!document.getElementById('insightstab-timing')") else None
    pg.wait_for_timeout(500)
    chk(ev("typeof mhWhenEatStats==='function' && !!mhWhenEatStats(getReportHistory())"), '0: demo has no timed meals for Timing advice')
    # --- Compare
    ctxt = ev("mhPcmpText()"); chk(ctxt and len(ctxt) > 40, '0b: no comparison text')
    # free: inline through Reports
    ev("mhPcmpAI()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex', '1: free Compare opened the Max sheet')
    chk(any('Compare my recent period' in p for p in ev("window._prompts")), '1b: free Compare did not use its own AI prompt')
    # premium
    ev("localStorage.setItem('mh_premium_preview','1'); window._mhMaxThread=[]; window._prompts=[]")
    ev("mhPcmpAI()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '2: Premium Compare did not open the Max sheet')
    th = ev("window._mhMaxThread"); chk(len(th) == 2 and 'Read this comparison' in th[0]['t'] and th[1]['t'].startswith('STUB ANSWER'), f'3: Compare thread is {th}')
    pr = ev("window._prompts[0]||''"); chk(ctxt[:40] in pr and 'looking at on screen' in pr, '4: Compare prompt does not carry the comparison figures')
    chk(ev("(()=>{const b=document.getElementById('pcmpAiBtn'); return !b || !b.disabled})()"), '5: Compare button left disabled')
    ev("mhMaxClose()")
    # --- Timing advice
    ev("window._mhMaxThread=[]; window._prompts=[]; mhTimingCoach(false)"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '6: Premium Timing advice did not open the Max sheet')
    th = ev("window._mhMaxThread"); chk(len(th) == 2 and 'meal-time pattern' in th[0]['t'], f'7: Timing thread is {th}')
    pr = ev("window._prompts[0]||''"); chk('WHEN THEY EAT' in pr and 'Adviser role' in pr, '8: Timing prompt lacks the meal-timing figures')
    ev("mhMaxClose(); window._mhMaxThread=[]; window._prompts=[]; localStorage.removeItem('mh_ai_coach'); mhTimingCoach(true)"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex', '9: the note to a clinician went to Max (should stay inline)')
    chk(any('ADDRESSED TO' in p for p in ev("window._prompts")), '9b: the clinician note did not use its own prompt')
    # free timing: inline
    ev("localStorage.setItem('mh_premium_preview','0'); window._prompts=[]; localStorage.removeItem('mh_ai_coach'); mhTimingCoach(false)"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex' and 'STUB ANSWER' in (ev("(document.getElementById('wheneatCoachOut')||{}).textContent||''")), '10: free Timing advice is not inline as before')
    chk(not errs, f'11: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
