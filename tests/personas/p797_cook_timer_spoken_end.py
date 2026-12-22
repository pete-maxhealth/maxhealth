"""Persona 797 (v3.10.1892): Cook Mode says out loud when a timer starts, and the bare word "end" closes it.
Pete (22 Dec 2026), filming the hands-busy video: the timer start was on screen only (hands busy means eyes busy), and the help panel said "end" closes Cook Mode but only "finished cooking" and similar worked.
Walks: "timer for 10 minutes" is spoken ("Timer set for 10 minutes."), "timer for 90 seconds" ("1 minute 30 seconds"), "start timer" on a step with a time in its text ("35 minutes"), a step with no time says nothing new,
read-aloud off stays silent (status line only), "end" closes, "send it" does NOT close, "finished cooking" still closes."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
FAKE = """
window.__spoken = [];
SpeechSynthesis.prototype.speak = function(u){ window.__spoken.push(u.text); };
SpeechSynthesis.prototype.cancel = function(){};
window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };
"""
SEED = """()=>{const r=loadRecipes().find(x=>x.id==='demo_r10');
 r.steps=[{id:1,text:'Heat the oven to 200 degrees.'},{id:2,text:'Slice the peppers and put them in a tray.'},{id:3,text:'Drizzle with olive oil and roast for 35 minutes.'}];
 saveRecipes(loadRecipes().map(x=>x.id===r.id?r:x));}"""
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); ctx.add_init_script(FAKE)
    page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2000)
    ev(SEED); ev("openCookMode('demo_r10')"); page.wait_for_timeout(900)
    def say(t, w=700): ev("t=>window.__say(t)", t); page.wait_for_timeout(w)
    def spoken(): return ev("window.__spoken.slice()")
    def is_open(): return ev("document.getElementById('cookModeOverlay').style.display") != 'none'
    if not is_open(): f.add('BUG', 'Cook Mode did not open for the test recipe')
    n0 = len(spoken())
    say('timer for 10 minutes')
    s = spoken()[n0:]
    if 'Timer set for 10 minutes.' not in s: f.add('BUG', f'"timer for 10 minutes" is confirmed aloud, got {s!r}')
    if '10:00' not in ev("[...document.querySelectorAll('.cook-timer-time')].map(e=>e.textContent).join(' ')"): f.add('BUG', 'the countdown shows 10:00')
    ev('cookModeTimerCancel()'); n1 = len(spoken()); say('timer for 90 seconds')
    s = spoken()[n1:]
    if 'Timer set for 1 minute 30 seconds.' not in s: f.add('BUG', f'90 seconds is said as 1 minute 30 seconds, got {s!r}')
    ev('cookModeTimerCancel()'); n2 = len(spoken()); say('timer for 2 hours')
    if 'Timer set for 2 hours.' not in spoken()[n2:]: f.add('BUG', f'2 hours is said as 2 hours, got {spoken()[n2:]!r}')
    # step 1 has no time in its text: nothing new is said about a timer
    ev("_cookStepIndex=0; _renderCookStep()"); n3 = len(spoken()); say('start timer')
    if any(x.startswith('Step') for x in spoken()[n3:]): f.add('BUG', '"start timer" must not start reading the steps')
    if any('Timer set' in x for x in spoken()[n3:]): f.add('BUG', 'a step with no time in it must not claim a timer was set')
    # step 3 says 35 minutes
    ev("_cookStepIndex=2; _renderCookStep()"); ev('cookModeTimerCancel()'); n4 = len(spoken()); say('start timer')
    if 'Timer set for 35 minutes.' not in spoken()[n4:]: f.add('BUG', f'"start timer" reads the 35 minutes from the step and says so, got {spoken()[n4:]!r}')
    # read aloud off: silent, status line only
    ev("document.getElementById('cookModeReadAloud').checked=false; _cookReadAloud=false"); ev('cookModeTimerCancel()'); n5 = len(spoken()); say('timer for 5 minutes')
    if any('Timer set' in x for x in spoken()[n5:]): f.add('BUG', 'with Read steps aloud off the timer start stays silent')
    if '05:00' not in ev("[...document.querySelectorAll('.cook-timer-time')].map(e=>e.textContent).join(' ')"): f.add('BUG', 'the timer still starts with read-aloud off')
    ev("document.getElementById('cookModeReadAloud').checked=true; _cookReadAloud=true")
    # end: the bare word, and the neighbours
    say('send it')
    if not is_open(): f.add('BUG', '"send it" must not close Cook Mode (only the whole word "end")')
    say('end')
    if is_open(): f.add('BUG', 'the bare word "end" closes Cook Mode, as the help panel says')
    ev("openCookMode('demo_r10')"); page.wait_for_timeout(800)
    say('finished cooking')
    if is_open(): f.add('BUG', '"finished cooking" still closes Cook Mode')
    ev("openCookMode('demo_r10')"); page.wait_for_timeout(800)
    say('End.')
    if is_open(): f.add('BUG', '"End." (with the full stop a speech engine adds) closes Cook Mode')
    if errs: f.add('BUG', f'page errors: {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
