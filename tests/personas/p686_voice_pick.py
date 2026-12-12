"""Persona 686 (v3.10.1700): Settings > Language has a Read-aloud voice choice: lists voices for the app language, Phone default first, choice persists (mh_voice, in the backup), speech uses it, Try speaks, Spanish labels.
NOT covered: real phone voices (headless Chromium has none, so voices are faked here)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("speechSynthesis.getVoices=()=>[{name:'Zed Voice',voiceURI:'zed',lang:'en-GB',localService:true},{name:'Amy Online',voiceURI:'amy',lang:'en-US',localService:false},{name:'Paco',voiceURI:'paco',lang:'es-ES',localService:true}]")
    ev("var d=document.getElementById('mhVoiceCard'); if(d) d.remove(); mhVoiceCard()")
    chk(ev("!!document.getElementById('mhVoiceCard')"), '1: voice card exists (now under the Max button settings)')
    opts = ev("[...document.querySelectorAll('#mhVoiceSel option')].map(o=>o.textContent)")
    chk(opts[0] == 'Phone default' and len(opts) == 3 and not any('Paco' in o for o in opts), '2: Phone default first, only English voices listed: ' + str(opts))
    ev("document.getElementById('mhVoiceSel').value='zed'; mhVoiceSet('zed')")
    chk(ev("localStorage.getItem('mh_voice')") == 'zed', '3: choice stored as mh_voice')
    chk(ev("(mhVoicePicked()||{}).voiceURI") == 'zed', '4: the chosen voice is the one speech will use (a fake voice cannot be assigned to a real utterance, so the wrapper is checked by the unit above plus no error from Try)')
    ev("mhVoiceTry()"); pg.wait_for_timeout(300)
    ev("speechSynthesis.getVoices=()=>[{name:'NoUri One',voiceURI:'',lang:'en-GB',localService:true},{name:'NoUri Two',voiceURI:'',lang:'en-GB',localService:true}]; var d=document.getElementById('mhVoiceCard'); if(d) d.remove(); mhVoiceCard()")
    vals = ev("[...document.querySelectorAll('#mhVoiceSel option')].map(o=>o.value)")
    chk(len(set(vals)) == 3 and '' in vals, '4b: voices with an empty voiceURI get distinct keys: ' + str(vals))
    ev("mhVoiceSet(%r)" % 'NoUri Two|en-GB'); chk(ev("(mhVoicePicked()||{}).name") == 'NoUri Two', '4c: the second of two empty-URI voices is the one picked')
    ev("mhVoiceTry()"); pg.wait_for_timeout(200); chk('NoUri Two' in ev("document.getElementById('toast').textContent"), '4d: Try says which voice it asked for')
    ev("mhVoiceSet('')"); chk(ev("localStorage.getItem('mh_voice')") is None, '5: Phone default clears the choice')
    ev("localStorage.setItem('mh_voice','zed')"); chk('mh_voice' in ev("Object.keys(_collectBackupSettings())"), '6: mh_voice is in the backup'); ev("mhVoiceSet('')")
    chk(ev("SITE_SEARCH_SETTINGS.find(s=>s.key==='set-language').keywords.includes('voice')"), '7: found by searching voice')
    ev("localStorage.setItem('mh_lang','es')"); pg.reload(); pg.wait_for_timeout(3000)
    ev("speechSynthesis.getVoices=()=>[{name:'Paco',voiceURI:'paco',lang:'es-ES',localService:true}]; var d=document.getElementById('mhVoiceCard'); if(d) d.remove(); mhVoiceCard()")
    t = ev("document.getElementById('mhVoiceCard').innerText")
    chk('Phone default' not in t and 'Paco' in t, '8: Spanish: label translated and the Spanish voice listed: ' + t[:120])
    chk(not errs, '9: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
