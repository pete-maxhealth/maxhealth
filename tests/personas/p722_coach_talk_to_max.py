"""Persona 722 (one door, step 3, 14 Dec 2026): a Coach note has "Talk this through with Max" for Premium (preview switch). It sits in the same button row and class as See meal times / See sleep / See fasting,
opens the Max sheet, and the AI prompt carries the note's own text. Free users and the demo SAMPLE note do not get it. The saved note and its Earlier list are untouched. AI stubbed. NOT covered: a real AI answer, a phone."""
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
    NOTE = "{t:Date.now(),cov:{n:7,meals:6,sleep:5,steps:7},parts:['Your protein is steady ZQX1','Dinner is late ZQX2','Walk after lunch ZQX3','Ask about the gap ZQX4']}"
    ev(f"mhCoachShow({NOTE})")
    chk(not ev("!!document.getElementById('coachTalkMax')"), '1: free user sees Talk this through with Max')
    ev("mhCoachShow({sample:true,t:Date.now(),parts:MH_COACH_SAMPLE})")
    ev("localStorage.setItem('mh_premium_preview','1')"); ev("mhCoachShow({sample:true,t:Date.now(),parts:MH_COACH_SAMPLE})")
    chk(not ev("!!document.getElementById('coachTalkMax')"), '2: the demo SAMPLE note has the button')
    ev(f"mhCoachShow({NOTE})")
    chk(ev("!!document.getElementById('coachTalkMax')"), '3: Premium note has no Talk this through with Max button')
    sib = ev("(()=>{const b=document.getElementById('coachTalkMax'); const o=b.parentElement.querySelector('button:not(#coachTalkMax)'); return {same:b.className===o.className, sty:b.style.cssText===o.style.cssText, n:b.parentElement.children.length}})()")
    chk(sib['same'] and sib['sty'] and sib['n'] == 4, f'4: button not uniform with its neighbours {sib}')
    ev("window._mhMaxThread=[]; window._prompts=[]; document.getElementById('coachTalkMax').click()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '5: the Max sheet did not open')
    pr = ev("window._prompts[0]||''"); chk('ZQX1' in pr and 'ZQX4' in pr and 'Coach note written' in pr, '6: Max prompt lacks the Coach note text')
    th = ev("window._mhMaxThread"); chk(len(th) == 2 and 'Coach note' in th[0]['t'], f'7: thread {th}')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
