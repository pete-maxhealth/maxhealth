"""Persona 807 (Pete Spence, 28 Dec 2026): the cloud voice took so long that Max seemed silent. After 4 seconds with nothing playing, the phone voice reads the answer; a quick cloud voice is left alone;
a late cloud reply never talks over the phone voice; Stop speaking cancels the wait. Voice service, audio and speech are stubbed. NOT covered: the real voice service, a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
STUB = """(()=>{
  window._phone=[]; window._cloud=0; window._delay=0;
  speechSynthesis.speak=u=>window._phone.push(u.text); speechSynthesis.cancel=()=>{};
  window.Audio=function(){ return {play(){ window._cloud++; setTimeout(()=>this.onended&&this.onended(),300); return Promise.resolve(); }, pause(){}}; };
  window.mhMaxTtsBlob=()=>new Promise(r=>setTimeout(()=>r(new Blob(['x'],{type:'audio/mpeg'})), window._delay));
  localStorage.setItem('mh_premium_preview','1'); localStorage.setItem('mh_max_speak','1'); localStorage.setItem('mh_max_cloud_voice','Charon'); window._mhMaxLastVoice=false; return 1;
})()"""
SAY = "(()=>{window._phone=[]; window._cloud=0; window._delay=%d; mhMaxSpeakAnswer('You had 210 grams of carbs last week.'); return 1;})()"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000); ev(STUB); ev("mhMaxOpen()")
    ev(SAY % 500); pg.wait_for_timeout(5500); chk(ev("window._cloud") == 1 and ev("window._phone.length") == 0, f"1: quick cloud voice: cloud {ev('window._cloud')}, phone {ev('window._phone')}")
    ev(SAY % 7000); pg.wait_for_timeout(3000); chk(ev("window._phone.length") == 0, '2: phone voice came in too early')
    pg.wait_for_timeout(2000); chk(ev("window._phone.join(' ')").find('210 grams') >= 0, f"3: phone voice did not step in {ev('window._phone')}")
    pg.wait_for_timeout(3500); chk(ev("window._cloud") == 0, '4: the late cloud audio played over the phone voice')
    ev(SAY % 7000); pg.wait_for_timeout(1000); ev("mhMaxStopSpeaking(false)"); pg.wait_for_timeout(7000); chk(ev("window._phone.length") == 0 and ev("window._cloud") == 0, '5: spoke after Stop')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
