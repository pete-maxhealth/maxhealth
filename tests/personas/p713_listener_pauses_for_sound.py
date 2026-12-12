"""Persona 713 (12 Dec 2026): Hey Max listening keeps the microphone open and many Androids stay silent while it is. Anything that makes sound (any read-aloud, the Try buttons, Max's answers) must stop the listener first and let it start again once nothing is playing.
NOT covered: the real Android speaker behaviour (needs a phone)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("localStorage.setItem('mh_premium_preview','1'); window._stops=0; window._applies=0; mhMaxListenStop=function(){window._stops++; _mhListenRec=null}; mhMaxListenApply=function(){window._applies++}; localStorage.setItem('mh_max_listen','1')")
    # 1: a read-aloud (any speak) stops an open listener
    ev("_mhListenRec = {fake:1}; speechSynthesis.speak(new SpeechSynthesisUtterance('Hello there'))")
    chk(ev("window._stops") == 1, '1: speaking did not stop the Hey Max listener: ' + str(ev("window._stops")))
    # 2: it starts again once nothing is speaking or playing (timer is 1.5 s)
    ev("speechSynthesis.cancel()"); pg.wait_for_timeout(2600)
    chk(ev("window._applies") >= 1, '2: listener not restarted after the speech ended')
    # 3: cloud audio holds the listener off while it plays
    ev("window._applies=0; _mhListenRec={fake:1}; window._stops=0; mhListenPause(); window._mhCloudPlaying=true"); pg.wait_for_timeout(2600)
    chk(ev("window._applies") == 0, '3: restarted while cloud audio was still playing')
    ev("window._mhCloudPlaying=false"); pg.wait_for_timeout(2600)
    chk(ev("window._applies") >= 1, '4: not restarted after cloud audio ended')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
