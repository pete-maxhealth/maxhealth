"""Persona 703 (Premium Max: "Hey Max" listening, 10 Dec 2026): wake words are recognised (Max, Hey/Hi/Okay Max, a few mishearings only after Hey/Hi/Okay), ordinary speech and words like "maximum" are ignored; a bare "Hey Max" waits for the next phrase; free users cannot switch it on; Premium: switch on starts listening with a visible Listening note, a heard command goes to the Max router, hiding the page stops it, switching off or a refused microphone stops it and unticks the switch. The speech recogniser is replaced by a stub; no microphone is used.
NOT covered: a real microphone, the phone beeping on restart, screen-off listening (not possible in a web page)."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
tok = base64.urlsafe_b64encode(json.dumps({'exp': int(time.time()) + 86400 * 30}).encode()).decode().rstrip('=') + '.sig'
FAKE = "(()=>{window._srs=[]; window.SpeechRecognition=window.webkitSpeechRecognition=class{constructor(){this.started=false;window._srs.push(this)} start(){this.started=true} stop(){this.started=false; if(this.onend)this.onend()}}; window._heard=[]; window.mhMaxHandsFree=function(t){window._heard.push(t)}})()"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev(FAKE)
    # 1 wake parsing
    cases = [('hey max open history', 'open history'), ('Okay Max, what do I have remaining today?', 'what do I have remaining today?'), ('max add milk to my shopping list', 'add milk to my shopping list'), ('Hi Max', ''), ('hey marks add milk', 'add milk'), ('hey mac open reports', 'open reports'), ('hay mix open history', 'open history'), ('High Max open history', 'open history'), ('Hello Max open history', 'open history'), ('hello there max', None), ('hi mats add milk', 'add milk'), ("hi Mac's open reports", 'open reports'), ('hey mum open history', None), ('hey there max', None), ('maximum protein for today', None), ('marks and spencer list', None), ('mix it up', None), ('I said hey to max yesterday', None)]
    for said, want in cases:
        got = ev("(t=>{const w=mhMaxWakeParse(t); return w?w.cmd:null})(%s)" % json.dumps(said))
        chk(got == want, f'1: wake parse of {said!r}: got {got!r} want {want!r}')
    # 2 free users cannot switch it on
    ev("switchTabById('manage')"); pg.wait_for_timeout(400)
    ev("(()=>{const c=document.getElementById('settingMaxListen'); c.checked=true; mhMaxListenPrefSave()})()")
    chk(ev("document.getElementById('settingMaxListen').checked") is False, '2: free user switched Hey Max on')
    chk(ev("window._srs.length") == 0 and ev("!document.getElementById('mhListenNote')"), '2b: free user started listening')
    # 2c the testing preview: visible, switches Premium Max features on for this phone without a licence
    chk(ev("getComputedStyle(document.getElementById('maxPreviewRow')).display") != 'none', '2c: no preview switch')
    ev("(()=>{const c=document.getElementById('settingMaxPreview'); c.checked=true; mhMaxPreviewPrefSave()})()")
    chk(ev("mhMaxIsPremium()") is True and ev("localStorage.getItem('mh_premium_preview')") == '1', '2d: preview did not turn the Premium features on')
    ev("(()=>{const c=document.getElementById('settingMaxPreview'); c.checked=false; mhMaxPreviewPrefSave()})()")
    chk(ev("mhMaxIsPremium()") is False, '2e: preview did not turn off')
    ev("(()=>{const c=document.getElementById('settingMaxPreview'); c.checked=true; mhMaxPreviewPrefSave(); const l=document.getElementById('settingMaxListen'); l.checked=true; mhMaxListenPrefSave()})()"); pg.wait_for_timeout(300)
    chk(ev("window._srs.length") >= 1 and ev("window._srs[window._srs.length-1].started"), '2f: Hey Max did not start on the preview alone')
    ev("(()=>{const c=document.getElementById('settingMaxPreview'); c.checked=false; mhMaxPreviewPrefSave()})()"); pg.wait_for_timeout(200)
    chk(ev("!document.getElementById('mhListenNote')") and ev("document.getElementById('settingMaxListen').checked") is False, '2g: turning the preview off should stop Hey Max and untick it')
    n0 = ev("window._srs.length")
    # 3 Premium switch on
    ev(f"localStorage.setItem('mh_licence','{tok}')")
    ev("(()=>{const c=document.getElementById('settingMaxListen'); c.checked=true; mhMaxListenPrefSave()})()"); pg.wait_for_timeout(300)
    chk(ev("window._srs.length") == n0 + 1 and ev("window._srs[window._srs.length-1].started") and ev("window._srs[window._srs.length-1].continuous"), '3: Premium switch on did not start continuous listening')
    chk(ev("!!document.getElementById('mhListenNote')"), '3b: no visible Listening note')
    chk(ev("localStorage.getItem('mh_max_listen')") == '1', '3c: not saved')
    # 4 heard phrases
    say = lambda t: ev("(t=>{const r=window._srs[window._srs.length-1]; r.onresult({resultIndex:0,results:[Object.assign([{transcript:t}],{isFinal:true})]})})(%s)" % json.dumps(t))
    say('the weather is nice today'); chk(ev("window._heard.length") == 0, '4: ordinary speech was acted on')
    say('hey max open history'); chk(ev("window._heard") == ['open history'], '4b: command not passed to Max: ' + str(ev("window._heard")))
    say('okay max'); chk(ev("window._heard.length") == 1, '4c: a bare wake word should only arm')
    say('what do i have remaining today'); chk(ev("window._heard")[-1:] == ['what do i have remaining today'], '4d: armed phrase not passed: ' + str(ev("window._heard")))
    say('and some more chatter'); chk(ev("window._heard.length") == 2, '4e: armed state should clear after one phrase')
    # 5 hidden page stops it
    ev("Object.defineProperty(document,'hidden',{configurable:true,get:()=>true}); document.dispatchEvent(new Event('visibilitychange'))"); pg.wait_for_timeout(200)
    chk(ev("!document.getElementById('mhListenNote')"), '5: still showing Listening with the page hidden')
    ev("Object.defineProperty(document,'hidden',{configurable:true,get:()=>false}); document.dispatchEvent(new Event('visibilitychange'))"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhListenNote')"), '5b: did not resume when the page came back')
    # 6 refused microphone
    ev("window._srs[window._srs.length-1].onerror({error:'not-allowed'})"); pg.wait_for_timeout(200)
    chk(ev("document.getElementById('settingMaxListen').checked") is False and ev("localStorage.getItem('mh_max_listen')") == '0' and ev("!document.getElementById('mhListenNote')"), '6: refused microphone should switch it off')
    # 7 switch off
    ev("(()=>{const c=document.getElementById('settingMaxListen'); c.checked=true; mhMaxListenPrefSave()})()"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mhListenNote')"), '7: did not restart')
    ev("(()=>{const c=document.getElementById('settingMaxListen'); c.checked=false; mhMaxListenPrefSave()})()"); pg.wait_for_timeout(200)
    chk(ev("!document.getElementById('mhListenNote')") and ev("window._srs.every(r=>!r.started)"), '7b: switching off did not stop listening')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
