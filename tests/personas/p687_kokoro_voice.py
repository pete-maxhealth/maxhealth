"""Persona 687 (v3.10.1702): opt-in in-app Emma voice. The model download is STUBBED here (this workspace cannot reach the model host): checks the app side only, i.e. confirm-then-download button, progress, stored flags,
option in the list, speech routed to the engine with voice bf_emma, English only, cancel, fallback when the engine fails, remove. NOT covered: the real model, real audio, speed on a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
STUB = """export class KokoroTTS { static async from_pretrained(id, o) { o.progress_callback && o.progress_callback({status:'progress', file:'m', loaded:45e6, total:90e6}); o.progress_callback && o.progress_callback({status:'progress', file:'m', loaded:90e6, total:90e6}); return new KokoroTTS(); }
 async generate(t, o) { (window.__kk = window.__kk || []).push({t, v: o.voice}); if (window.__kkFail) throw new Error('boom'); return {audio: new Float32Array(2400), sampling_rate: 24000}; } }"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.route('**/kokoro-js@1.2.1/dist/kokoro.web.js', lambda r: r.fulfill(status=200, content_type='application/javascript', headers={'access-control-allow-origin': '*'}, body=STUB))
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("var d=document.getElementById('mhVoiceCard'); if(d) d.remove(); mhVoiceCard()")
    chk(ev("getComputedStyle(document.getElementById('mhKokoroBtn')).display") != 'none', '1: Get-a-better-voice button shown')
    chk(ev("getComputedStyle(document.getElementById('mhKokoroRemove')).display") == 'none', '2: Remove hidden before download')
    chk(ev("[...document.querySelectorAll('#mhVoiceSel option')].every(o=>!/Emma/.test(o.textContent))"), '3: no Emma option before download')
    pg.evaluate("document.getElementById('mhKokoroBtn').click()"); pg.wait_for_timeout(300)
    chk('Tap Download now' in ev("document.getElementById('mhKokoroStatus').textContent") and ev("document.getElementById('mhKokoroBtn').textContent") == 'Download now', '4: first tap explains and arms the button (no pop-up box needed): ' + ev("document.getElementById('mhKokoroStatus').textContent")[:80])
    chk('v3.10' in ev("document.getElementById('mhKokoroStatus').textContent"), '4b: status line shows the app version')
    pg.evaluate("document.getElementById('mhKokoroBtn').click()"); pg.wait_for_timeout(1500)
    chk(ev("localStorage.getItem('mh_kokoro')") == '1' and ev("localStorage.getItem('mh_voice')") == 'kokoro:bf_emma', '5: downloaded flag and voice stored: ' + str(ev("[localStorage.getItem('mh_kokoro'), localStorage.getItem('mh_voice')]")))
    chk(ev("[...document.querySelectorAll('#mhVoiceSel option')].some(o=>/Emma/.test(o.textContent))") and ev("document.getElementById('mhVoiceSel').value") == 'kokoro:bf_emma', '6: Emma option present and selected')
    chk(ev("(window.__kk||[]).length") >= 1 and ev("__kk[0].v") == 'bf_emma', '7: Try went to the engine with voice bf_emma: ' + str(ev("window.__kk")))
    chk(ev("getComputedStyle(document.getElementById('mhKokoroRemove')).display") != 'none' and ev("getComputedStyle(document.getElementById('mhKokoroBtn')).display") == 'none', '8: Remove shown, Get hidden after download')
    n = ev("__kk.length"); ev("(()=>{const u=new SpeechSynthesisUtterance('Step one, chop the onions.'); u.lang='en-GB'; speechSynthesis.speak(u)})()"); pg.wait_for_timeout(600)
    chk(ev("__kk.length") == n + 1 and ev("__kk[__kk.length-1].t") == 'Step one, chop the onions.', '9: a normal read-aloud utterance is spoken by Emma')
    ev("speechSynthesis.cancel()"); chk(ev("MH_KOKORO.src") is None, '10: cancel stops it')
    ev("window.__kkFail = true"); n = ev("__kk.length"); ev("(()=>{const u=new SpeechSynthesisUtterance('Fallback line.'); speechSynthesis.speak(u)})()"); pg.wait_for_timeout(600)
    chk(ev("__kk.length") == n + 1, '11: engine failure is attempted once and then the phone voice is used (no page error)'); ev("window.__kkFail = false")
    ev("localStorage.setItem('mh_lang','es')"); pg.reload(); pg.wait_for_timeout(3500)
    n = ev("(window.__kk||[]).length"); ev("(()=>{const u=new SpeechSynthesisUtterance('Hola.'); u.lang='es-ES'; speechSynthesis.speak(u)})()"); pg.wait_for_timeout(500)
    chk(ev("(window.__kk||[]).length") == n, '12: Spanish is never sent to the English-only voice')
    ev("localStorage.removeItem('mh_lang')"); pg.reload(); pg.wait_for_timeout(3500)
    ev("var d=document.getElementById('mhVoiceCard'); if(d) d.remove(); mhVoiceCard(); mhKokoroRemove()"); pg.wait_for_timeout(400)
    chk(ev("localStorage.getItem('mh_kokoro')") is None and ev("localStorage.getItem('mh_voice')") is None, '13: Remove clears the flags and the choice')
    chk(not errs, '14: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
