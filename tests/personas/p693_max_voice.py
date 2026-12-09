"""Persona 693 (v3.10.1716): Max's recorded voice. Plays only with Easter eggs on AND 'Max speaks' on, only for the exact recorded line (name Pete), never for another name; files are served; the switch saves and reloads."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    ev("window._pl = []; window.Audio = function(src) { this.src = src; this.play = () => { window._pl.push(src); return Promise.resolve(); }; this.pause = () => {}; }")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500); return ev("document.getElementById('mhMaxOut').innerText")
    pl = lambda: [x.split('?')[0] for x in ev("window._pl")]
    ev("localStorage.setItem('mh_max_eggs','1'); localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_name','Pete'); window._mhMaxRand = () => 0; window._mhMaxHear = 0")
    say('do you hear me'); say('do you hear me'); say('do you hear me'); chk(pl() == [], '1: voice switch off: nothing plays: ' + str(pl()))
    ev("localStorage.setItem('mh_max_voice','1'); window._mhMaxHear = 0"); say('do you hear me'); say('do you read me'); chk(pl() == [], '2: asks 1 and 2 are silent')
    say('do you hear me'); chk(pl() == ['audio/max/hear3.mp3'], '3: ask 3 plays hear3: ' + str(pl()))
    ev("window._pl = []; window._mhMaxRand = () => 0.5; window._mhMaxHear = 0"); [say('do you hear me') for _ in range(3)]; chk(pl() == ['audio/max/hear4.mp3'], '4: another variant: ' + str(pl()))
    ev("window._pl = []; window._mhMaxSeen = {}"); say('find whey in my ingredients'); say('why not Max'); say('Max, open my ingredients')
    chk(pl() == ['audio/max/cant.mp3', 'audio/max/frank.mp3', 'audio/max/monitor.mp3'], '5: whey exchange plays three lines: ' + str(pl()))
    ev("window._pl = []; mhMaxClose(); localStorage.removeItem('mh_max_intro'); mhMaxOpen()"); chk(pl() == ['audio/max/intro.mp3'], '6: intro plays: ' + str(pl()))
    ev("window._pl = []; mhMaxCloseUser()"); chk(pl() == ['audio/max/bye.mp3'], '7: bye plays: ' + str(pl()))
    ev("localStorage.setItem('mh_name','Alex'); window._pl = []; window._mhMaxSeen = {}"); o = say('open the multi metric creator'); chk('Sorry, Alex' in o and pl() == [], '8: another name: no recording, silent: ' + str(pl()))
    ev("localStorage.setItem('mh_name','Pete'); localStorage.setItem('mh_max_eggs','0'); window._pl = []; window._mhMaxHear = 5"); say('do you hear me'); chk(pl() == [], '9: eggs off: silent')
    ev("localStorage.setItem('mh_max_eggs','1'); mhMaxPrefLoad()"); ev("document.getElementById('settingMaxVoice').checked = false; mhMaxPrefSave()"); chk(ev("localStorage.getItem('mh_max_voice')") == '0', '10: the switch saves off')
    ev("document.getElementById('settingMaxVoice').checked = true; mhMaxPrefSave()"); chk(ev("localStorage.getItem('mh_max_voice')") == '1', '11: and on')
    pg.reload(); pg.wait_for_timeout(2500); ev("mhMaxPrefLoad()"); chk(ev("document.getElementById('settingMaxVoice').checked") is True, '12: stays on after reload')
    import urllib.request
    for k in ['hear3', 'hear4', 'hear5', 'cant', 'frank', 'monitor', 'refuse', 'overheard', 'relent', 'settings', 'reports', 'intro', 'evening', 'bye', 'fade']:
        try: r = urllib.request.urlopen('http://localhost:5757/audio/max/%s.mp3' % k); ok = r.status == 200 and len(r.read()) > 5000
        except Exception as e: ok = False
        chk(ok, '13: file served: ' + k)
    chk(not errs, '14: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
