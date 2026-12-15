"""Persona 725 (live conversation B7 stage 2, 15 Dec 2026): Max gets a Stop speaking button while it talks, and understands "stop", "be quiet", "thanks", "that's all", "bye" by voice or typing.
Stop quiets the speaker (speechSynthesis.cancel, cloud audio paused) and hides the button; thanks / that's all also end listening (no re-arm) and, in Premium, never call the AI. Longer sentences that merely contain those words are not hijacked.
Speech is stubbed (the test browser has no voice). NOT covered: real speech, the mic, a phone, and barge-in (not possible while many Androids keep the speaker silent with the mic open)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._cancel=0; window._ai=0; speechSynthesis.speak=()=>{}; speechSynthesis.cancel=()=>{window._cancel++}; window.callHealthAI=async()=>{window._ai++; return {ok:true,text:'x'}}; localStorage.setItem('mh_max_speak','1'); localStorage.setItem('mh_premium_preview','0'); mhMaxOpen()})()")
    vis = "(()=>{const b=document.getElementById('mhMaxStop'); return !!b && b.style.display!=='none'})()"
    chk(ev("!!document.getElementById('mhMaxStop')") and not ev(vis), '1: the Stop button is missing or shown when Max is silent')
    ev("mhMaxSpeakAnswer('Hello there. How are you today?')"); pg.wait_for_timeout(300)
    chk(ev(vis), '2: Stop speaking not shown while Max speaks')
    chk('Stop speaking' in ev("document.getElementById('mhMaxStop').textContent"), '2b: label')
    ev("window._cancel=0; document.getElementById('mhMaxStop').click()"); pg.wait_for_timeout(300)
    chk(ev("window._cancel")>0 and not ev(vis), '3: Stop did not quiet Max and hide the button')
    for ph in ['stop', 'Be quiet', 'okay stop', "that's enough", 'Hush Max']:
        chk(ev("mhMaxRoute(%r).handled" % ph), f'4: "{ph}" not handled')
    for ph in ['thanks', 'Thank you Max', "That's all", 'cheers', 'bye', 'nothing else']:
        ev("window._mhMaxLastVoice=true"); chk(ev("mhMaxRoute(%r).handled" % ph) and not ev("window._mhMaxLastVoice"), f'5: "{ph}" not handled as an ending')
    for ph in ['thanks for logging my protein today', 'stop the water card showing', 'what is my protein']:
        chk(not ev("(()=>{const o=mhMaxRoute(%r); return o.handled && o.bubbles.some(x=>/here when you need|^Okay\\.$/.test(x.text))})()" % ph), f'6: "{ph}" was swallowed by stop/thanks')
    chk(ev("mhMaxRoute('open settings').handled"), '7: open settings no longer handled')
    ev("localStorage.setItem('mh_premium_preview','1'); window._ai=0; window._mhMaxThread=[]; document.getElementById('mhMaxInput').value='thanks'; mhMaxSubmit()"); pg.wait_for_timeout(600)
    chk(ev("window._ai")==0 and 'here when you need' in ev("document.getElementById('mhMaxOut').textContent"), '8: Premium thanks cost an AI call or showed no reply')
    chk(not errs, f'9: page errors {errs}'); ev("localStorage.setItem('mh_premium_preview','0')"); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
