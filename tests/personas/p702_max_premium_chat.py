"""Persona 702 (Premium Max step 1, 10 Dec 2026): typed Premium conversation in the Max sheet. Premium: an open question is answered IN the sheet (no jump to Reports), the follow-up carries the earlier turns and the person's own data to the AI, short follow-ups are not "did not catch that", fixed phrases still use the free route (no AI call). Free: the old hand-off to the Ask AI box, no AI call. The AI is replaced by a stub; no real AI call, no key.
NOT covered: the proxy cap, the microphone, the live model's wording."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
tok = base64.urlsafe_b64encode(json.dumps({'exp': int(time.time()) + 86400 * 30}).encode()).decode().rstrip('=') + '.sig'
STUB = "(()=>{window._aiCalls=[]; window.callHealthAI=async function(p,o){window._aiCalls.push(p); return {ok:true,text:'Stub reply '+window._aiCalls.length}}})()"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev(STUB)
    ev("(()=>{const rf=window.fetch; window.fetch=function(u,o){ if(String(u).includes('/tts')){window._ttsCalls=(window._ttsCalls||0)+1; return Promise.reject(new Error('offline'))} return rf.apply(this,arguments)}})()")
    ev("window._spoken=[]; speechSynthesis.speak=function(x){window._spoken.push(x.text)}; speechSynthesis.cancel=function(){}")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(700)
    # FREE first
    say('Could my sleep be connected to what I eat?')
    chk(ev("window._aiCalls.length") == 0, '1: free Max must not call the AI: ' + str(ev("window._aiCalls.length")))
    chk(ev("document.getElementById('rptAskInput').value").startswith('Could my sleep'), '2: free hand-off did not fill the Ask AI box')
    # PREMIUM
    ev(f"localStorage.setItem('mh_licence','{tok}')"); ev("window._mhMaxThread=[]")
    chk(ev("mhMaxIsPremium()"), '3: test licence not seen as Premium')
    say('Why might I be waking so early lately?')
    out = ev("document.getElementById('mhMaxOut').innerText")
    chk('Stub reply 1' in out, '4: Premium answer not shown in the sheet: ' + out[:120])
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") != 'none', '5: sheet closed on a Premium answer')
    p1 = ev("window._aiCalls[0]||''")
    chk('date,kcal,protein_g' in p1 and 'sleep' in p1.lower(), '6: prompt lacks the data block')
    say('and the month before?')
    chk(ev("window._aiCalls.length") == 2, '7: short follow-up did not reach the AI: ' + str(ev("window._aiCalls.length")))
    p2 = ev("window._aiCalls[1]||''")
    chk('Stub reply 1' in p2 and 'Why might I be waking' in p2, '8: follow-up lacks the earlier turns')
    out = ev("document.getElementById('mhMaxOut').innerText")
    chk('Stub reply 2' in out and 'Stub reply 1' in out, '9: sheet should show the whole conversation')
    say('what do i have remaining today')
    chk(ev("window._aiCalls.length") == 2, '10: a fixed phrase must use the free route, no AI call')
    chk(ev("window._ttsCalls||0") >= 1, '14b: Premium did not ask the cloud voice (/tts) first')
    # SPOKEN (12 Dec 2026): the answer is also read aloud unless switched off
    chk(any('Stub reply 1' in x for x in ev("window._spoken")), '15: Max did not speak the Premium answer: ' + str(ev("window._spoken")))
    ev("window._spoken=[]; localStorage.setItem('mh_max_speak','0')"); say('and the year before?')
    chk(ev("window._spoken.length") == 0, '16: spoke an answer with the setting off')
    ev("localStorage.removeItem('mh_max_speak')")
    # spoken chunks are flagged so the Android nudge does not cut them; a spoken question ends in listening again
    ev("window._spoken=[]; window._utt=[]; speechSynthesis.speak=function(x){window._utt.push(x)}; window._micCalls=0; window.mhMaxMic=function(){window._micCalls++}")
    ev("window._mhMaxVoiceQ=true"); say('tell me about my protein')
    chk(ev("window._utt.length") > 0 and ev("window._utt.every(x=>x._mhNoKeepAlive)"), '18: spoken chunks not flagged no-keep-alive')
    ev("window._utt[window._utt.length-1].onend()"); pg.wait_for_timeout(900)
    chk(ev("window._micCalls") >= 1, '19: no listen-again after a spoken question: ' + str(ev("window._micCalls")))
    ev("window._utt=[]; window._micCalls=0"); say('and carbs?')
    ev("window._utt.length && window._utt[window._utt.length-1].onend()"); pg.wait_for_timeout(900)
    chk(ev("window._micCalls") == 0, '20: listened again after a TYPED question')
    chk(ev("!!document.getElementById('settingMaxSpeak')"), '17: no Settings switch for spoken answers')
    ev("switchTabById('reports'); renderReports()"); pg.wait_for_timeout(400)
    chk(ev("getComputedStyle(document.getElementById('rptAskInput')).display") == 'none' and ev("getComputedStyle(document.getElementById('rptAskBtn')).display") == 'none', '11: Premium still shows the Ask AI box')
    chk(ev("getComputedStyle(document.getElementById('rptAskMaxBtn')).display") != 'none', '12: no Ask Max button for Premium')
    n = ev("window._aiCalls.length"); ev("setAskStarter('Summarise my week')"); pg.wait_for_timeout(700)
    chk(ev("window._aiCalls.length") == n + 1, '13: a saved prompt did not go to Max for Premium')
    ev("localStorage.removeItem('mh_licence'); renderReports()")
    chk(ev("getComputedStyle(document.getElementById('rptAskBtn')).display") != 'none' and ev("getComputedStyle(document.getElementById('rptAskMaxBtn')).display") == 'none', '14: free lost the Ask AI box')
    # cloud voice happy path: an audio answer from /tts is played, not the phone voice
    ev("window._utt=[]; window._played=0; window.Audio=function(){this.play=()=>{window._played++; return Promise.resolve()}}; window.fetch=function(u,o){ if(String(u).includes('/tts')) return Promise.resolve(new Response(new Blob([new Uint8Array(50)],{type:'audio/wav'}),{status:200,headers:{'Content-Type':'audio/wav'}})); return Promise.reject(new Error('x'))}; window.URL.createObjectURL=()=>'blob:x'")
    ev(f"localStorage.setItem('mh_licence','{tok}')"); ev('window._mhMaxThread=[]'); say('how was my fibre?')
    chk(ev("window._played") == 1 and ev("window._utt.length") == 0, '21: cloud voice not played (played=%s, phone chunks=%s)' % (ev("window._played"), ev("window._utt.length")))
    # latency: a long answer goes to the voice service in short pieces, first piece short, all asked at once
    ev("window._tts=[]; window._played=0; window.fetch=function(u,o){ if(String(u).includes('/tts')){window._tts.push(JSON.parse(o.body).text.length); return Promise.resolve(new Response(new Blob([new Uint8Array(50)],{type:'audio/wav'}),{status:200,headers:{'Content-Type':'audio/wav'}}))} return Promise.reject(new Error('x'))}; window.callHealthAI=async function(){return {ok:true,text:'First sentence is short enough here. '+'Another sentence that carries some words along with it. '.repeat(12)}}")
    ev("window._mhMaxThread=[]"); say('Why might my sleep be so variable lately?')
    chk(ev("window._tts.length") >= 2 and ev("window._tts[0]") <= 160, '22: long answer not sent in pieces with a short first piece: ' + str(ev("window._tts")))
    # settings: the read-aloud voice card sits with the Max settings; the chosen Max voice is the one asked for
    chk(ev("!!document.querySelector('#set-maxfab-wrap #mhVoiceCard')"), '23: read-aloud voice card not under the Max settings')
    ev("localStorage.setItem('mh_max_cloud_voice','Kore'); window._tts=[]; window._voices=[]; window.fetch=function(u,o){ if(String(u).includes('/tts')){window._voices.push(JSON.parse(o.body).voice); return Promise.resolve(new Response(new Blob([new Uint8Array(50)],{type:'audio/wav'}),{status:200,headers:{'Content-Type':'audio/wav'}}))} return Promise.reject(new Error('x'))}; window._mhMaxThread=[]")
    say('Why might my weight be creeping up lately?')
    chk(ev("window._voices[0]") == 'Kore', '24: chosen Max voice not sent: ' + str(ev("window._voices")))
    # the Max voice row: Try plays a sample and reports timing; layout is a block (no squeezed column)
    chk(ev("!!document.getElementById('maxCloudVoiceStatus') && !!document.querySelector('#set-maxfab-wrap #settingMaxCloudVoice')"), '25: Max voice picker/status missing')
    ev("window.fetch=function(u,o){ return Promise.resolve(new Response(new Blob([new Uint8Array(50)],{type:'audio/wav'}),{status:200,headers:{'Content-Type':'audio/wav'}}))}; window.Audio=function(){this.play=()=>Promise.resolve()}"); ev("mhMaxCloudVoiceTry()"); pg.wait_for_timeout(500)
    chk('ready after' in ev("document.getElementById('maxCloudVoiceStatus').textContent"), '26: Try did not report timing: ' + ev("document.getElementById('maxCloudVoiceStatus').textContent"))
    ev("window.fetch=function(){return Promise.resolve(new Response(JSON.stringify({error:{message:'Spoken answers are not set up on the server yet.'}}),{status:503,headers:{'Content-Type':'application/json'}}))}"); ev("mhMaxCloudVoiceTry()"); pg.wait_for_timeout(500)
    chk('not set up' in ev("document.getElementById('maxCloudVoiceStatus').textContent"), '27: Try did not show the server reason')
    ev("window._mhMaxTrying=false; localStorage.setItem('mh_licence','%s'); mhMaxVoiceWhich()" % tok)
    chk('Premium voice' in ev("document.getElementById('maxCloudVoiceStatus').textContent"), '28: voice line does not say Max uses the Premium voice when Premium')
    ev("localStorage.removeItem('mh_licence'); localStorage.setItem('mh_premium_preview','0'); window._mhMaxTrying=false; mhMaxVoiceWhich()")
    chk('Read-aloud voice' in ev("document.getElementById('maxCloudVoiceStatus').textContent") and 'free' in ev("document.getElementById('maxCloudVoiceStatus').textContent"), '29: voice line does not say Max uses the Read-aloud voice when free')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
