"""Persona 799 (v3.10.1895): several named timers in Cook Mode, by voice and by tap; asking for ingredients shows them."""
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
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 360, 'height': 640}, service_workers='block'); ctx.add_init_script(FAKE)
    page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2000)
    ev("(()=>{const r=loadRecipes().find(x=>x.id==='demo_r10'); r.steps=[{id:1,text:'Heat the oven.'},{id:2,text:'Roast for 35 minutes.'}]; saveRecipes(loadRecipes().map(x=>x.id===r.id?r:x));})()"); ev("openCookMode('demo_r10')"); page.wait_for_timeout(900)
    def say(t, w=300):
        n = len(ev("window.__spoken")); ev("t=>window.__say(t)", t); page.wait_for_timeout(w); return ev("window.__spoken.slice(%d)" % n)
    timers = lambda: ev("_cookTimers.map(t=>[t.name,t.remaining,t.paused])")
    shown = lambda: ev("[...document.querySelectorAll('.cook-timer-name')].map(e=>e.textContent.replace(' ✎','').trim())")
    def check(c, msg):
        if not c: f.add('BUG', msg)
    check(ev("document.getElementById('cookModeIngredientsPanel').style.display") == 'none', 'ingredients start hidden')
    s = say('ingredients')
    check(ev("document.getElementById('cookModeIngredientsPanel').offsetHeight") > 0, 'asking for ingredients shows them')
    check(any(x.startswith('Ingredients:') for x in s), f'and reads them, got {s!r}')
    say('ingredients'); check(ev("document.getElementById('cookModeIngredientsPanel').offsetHeight") > 0, 'asking twice does not hide them')
    s = say('15 minutes for chicken and 10 minutes for pasta')
    check(shown() == ['Chicken', 'Pasta'], f'two named timers, got {shown()!r}')
    check(s == ['Chicken timer set for 15 minutes.', 'Pasta timer set for 10 minutes.'], f'each announced by name, got {s!r}')
    check(899 >= timers()[0][1] >= 895 or timers()[0][1] == 900, f'chicken has 15 minutes, got {timers()!r}')
    say('set a rice timer for 12 minutes'); say('timer for 5 minutes')
    check(shown() == ['Chicken', 'Pasta', 'Rice', 'Timer 1'], f'four timers, got {shown()!r}')
    s = say('how long left'); check(len(s) == 4 and s[0].startswith('Chicken: 1'), f'how long left reads them all, got {s!r}')
    s = say('pause the pasta timer'); check(timers()[1][2] is True and not ev("_cookPlaying"), f'pasta paused, got {timers()!r}')
    s = say('cancel timer'); check(len(timers()) == 4 and s and s[0].startswith('Which timer?'), f'with several, it asks which, got {s!r}')
    say('cancel the chicken timer'); check(shown() == ['Pasta', 'Rice', 'Timer 1'], f'chicken cancelled, got {shown()!r}')
    say('timer for rice 8 minutes'); check(len(timers()) == 3 and timers()[1][1] <= 480, f'same name restarts, got {timers()!r}')
    n = len(ev("window.__spoken")); ev("_cookTimers.forEach(t=>{t.remaining=1;t.paused=false})"); page.wait_for_timeout(1500)
    s = ev("window.__spoken.slice(%d)" % n)
    check(sorted(s) == sorted(['Pasta timer is up!', 'Rice timer is up!', "Timer's up!"]), f'each end is announced, got {s!r}')
    check(shown() == [] and ev("document.getElementById('cookModeTimerBar').offsetHeight") == 0, 'bar goes when all are done')
    page.click('#cookModeAddTimerBtn'); page.fill('#cookModeAddTimerName', 'Sauce <b>'); page.fill('#cookModeAddTimerMins', '3'); page.click('#cookModeAddTimerForm .run-btn'); page.wait_for_timeout(300)
    check(shown() == ['Sauce <b>'], f'on-screen add, name shown as text, got {shown()!r}')
    page.click('.cook-timer-name'); page.fill('.cook-timer-rename', 'Gravy'); page.press('.cook-timer-rename', 'Enter'); page.wait_for_timeout(300)
    check(shown() == ['Gravy'], f'rename by tap, got {shown()!r}')
    say('timer for 1 hour and 30 minutes'); check(len(timers()) == 2 and timers()[1][1] >= 5398, f'1 hour and 30 minutes is one timer, got {timers()!r}')
    say('cancel all timers'); check(timers() == [], 'cancel all')
    say('timer for 2 minutes'); ev("cookModeEnd()"); check(timers() == [], 'closing Cook Mode stops every timer')
    if errs: f.add('BUG', f'page errors: {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
