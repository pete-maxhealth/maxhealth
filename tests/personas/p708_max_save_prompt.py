"""Persona 708 (Premium Max, 10 Dec 2026, sales story 7): "save this prompt to my library" after a conversation: free Max explains; with no conversation it says so; Premium writes a reusable prompt through the AI (stubbed here), strips dates and readings from it, shows it and saves to Saved prompts ONLY after confirm; cancel saves nothing; a failed AI call saves nothing; "called X" names it.
NOT covered: the live AI wording, the microphone, the report graphic."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(900)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    n0 = ev("loadSavedPrompts().length")
    say('save this prompt to my library'); chk('premium' in out().lower() and ev("loadSavedPrompts().length") == n0, '1: free: ' + out()[:100])
    ev("localStorage.setItem('mh_premium_preview','1'); window._mhMaxThread=[]")
    say('save this prompt to my library'); chk('nothing to turn' in out().lower() and ev("loadSavedPrompts().length") == n0, '2: empty conversation: ' + out()[:100])
    ev("""window.callHealthAI = async () => ({ok:true, text:'Here: {"name":"Weight drivers","text":"What might be driving my weight over the last 30 days? It was 82.4 kg on 03/12, 81.9 kg later."}'}); window._mhMaxThread=[{r:'you',t:'why is my weight up'},{r:'max',t:'Because...'}]""")
    say('save this prompt to my library'); pg.wait_for_timeout(600)
    chk(ev("!!document.querySelector('.app-modal-overlay')"), '3: a confirmation should appear: ' + out()[:100])
    msg = ev("(document.querySelector('.app-modal-overlay .app-modal-msg')||{}).innerText||''")
    chk('82.4' not in msg and '03/12' not in msg and '81.9' not in msg and 'Weight drivers' in msg, '3b: figures must be stripped from the shown prompt: ' + msg)
    chk(ev("loadSavedPrompts().length") == n0, '3c: nothing saved before confirm')
    ev("(()=>{const bs=[...document.querySelectorAll('.app-modal-overlay button')]; const c=bs.find(x=>/cancel/i.test(x.textContent)); if(c) c.click()})()"); pg.wait_for_timeout(300)
    chk(ev("loadSavedPrompts().length") == n0, '4: cancel must save nothing')
    say('save this prompt to my library'); pg.wait_for_timeout(600)
    ev("(()=>{const bs=[...document.querySelectorAll('.app-modal-overlay button')]; const c=bs.find(x=>!/cancel/i.test(x.textContent)); if(c) c.click()})()"); pg.wait_for_timeout(400)
    chk(ev("loadSavedPrompts().length") == n0 + 1 and ev("loadSavedPrompts().slice(-1)[0].name") == 'Weight drivers', '5: confirm should save: ' + str(ev("loadSavedPrompts().slice(-1)[0]")))
    chk('82.4' not in ev("JSON.stringify(loadSavedPrompts().slice(-1)[0])"), '5b: saved text must carry no figures')
    say('save this as a prompt called my weight check'); pg.wait_for_timeout(600)
    ev("(()=>{const bs=[...document.querySelectorAll('.app-modal-overlay button')]; const c=bs.find(x=>!/cancel/i.test(x.textContent)); if(c) c.click()})()"); pg.wait_for_timeout(400)
    chk(ev("loadSavedPrompts().slice(-1)[0].name").lower() == 'my weight check', '6: called X names it: ' + str(ev("loadSavedPrompts().slice(-1)[0].name")))
    n1 = ev("loadSavedPrompts().length"); ev("window.callHealthAI = async () => ({ok:false,error:'x'})")
    say('save this prompt to my library'); pg.wait_for_timeout(600)
    chk(ev("loadSavedPrompts().length") == n1 and not ev("!!document.querySelector('.app-modal-overlay')"), '7: a failed AI call saves nothing and asks nothing')
    chk('Weight drivers' in ev("localStorage.getItem('mh_saved_prompts')"), '8: saved prompt is in storage (the demo persona itself reseeds on reload, so storage is what is checked)')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
