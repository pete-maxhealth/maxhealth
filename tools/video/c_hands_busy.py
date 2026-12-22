"""Clip (22 Dec 2026, Pete): hands busy, voice on. Cook Mode listens: start, next, timer for ten minutes, ingredients, read step three, make it for four, end.
Alex demo persona, Chicken thigh and pepper traybake (demo_r10), steps seeded for the clip. A man's voice says the commands (h.speak 'alan'); a stand-in speech recogniser hands the app the same
words (no microphone in the sandbox). The app's spoken replies (each step read aloud, the ingredients, 'Scaled to 4 servings.') are the phone's own voice, made with h.speak('device', ...) (Piper Alba, needs en_GB-alba-medium.onnx.json). The timer start is on screen only, as in the app. No eggs or toast (Pete, 22 Dec).
Output /home/claude/voice/clip/out_hands_busy/c_hands_busy.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Hands covered in flour, or standing at the hob? Cook mode listens. Open a recipe that has steps, tap Cook, and just talk to it.",
 "Say start, and it begins at step one. Say next, and it moves on, reading each step aloud.",
 "Need a timer? Say timer for ten minutes, and the countdown starts, with the screen still free.",
 "Lost your place? Say ingredients, and it reads the whole list. Say read step three, to jump straight there.",
 "Cooking for more people? Say make it for four, and the amounts rescale, for this session only. Your saved recipe never changes. Say finished cooking when you are done. Sample data shown.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ if(!window.__sr||!window.__sr.onresult) return; const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
SEED = """()=>{const r=loadRecipes().find(x=>x.id==='demo_r10');
 r.steps=[{id:1,text:'Heat the oven to 200 degrees.'},{id:2,text:'Slice the peppers and onion and put them in a tray with the chicken thighs.'},{id:3,text:'Drizzle with olive oil, season, and roast for 35 minutes.'},{id:4,text:'Rest for five minutes, then serve.'}];
 saveRecipes(loadRecipes().map(x=>x.id===r.id?r:x));}"""
def hear(h, heard, pause=3.0):   # what a real speech engine hands the app (digits, "10 minutes"), where the voice says "ten"; the voice itself is h.speak('alan', ...) so the voice maker can see each line
    h.wait(0.9); h.page.evaluate("t=>window.__say(t)", heard); h.wait(pause)
def setup(h): h.page.evaluate(SEED)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var b=document.querySelector(\"button[onclick*=\\\"openCookMode('demo_r10'\\\"]\");b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.0)
    h.tap("button[onclick*=\"openCookMode('demo_r10'\"]", 2.5)
def reply(h, d): h.wait(0.3); h.wait(d + 0.4)   # let the app finish speaking before the next thing happens
def s1(h):
    h.wait(8.8); h.speak('alan', 'Start'); hear(h, 'start', 0.2)
    reply(h, h.speak('device', 'Step 1. Heat the oven to 200 degrees.'))
    h.speak('alan', 'Next'); hear(h, 'next', 0.2)
    reply(h, h.speak('device', 'Step 2. Slice the peppers and onion and put them in a tray with the chicken thighs.'))
def s2(h):
    h.wait(8.2); h.speak('alan', 'Timer for ten minutes'); hear(h, 'timer for 10 minutes', 1.0); reply(h, h.speak('device', 'Timer set for 10 minutes.')); h.wait(2.0)   # v3.10.1892: the app now says it aloud too
def s3(h):
    h.wait(9.4); h.speak('alan', 'Ingredients'); hear(h, 'ingredients', 0.2)
    reply(h, h.speak('device', 'Ingredients: Chicken thigh, roasted, 300 grams. Peppers, 250 grams. Onion, 120 grams. Olive oil, 15 grams'))
    h.speak('alan', 'Read step three'); hear(h, 'read step 3', 0.2)
    reply(h, h.speak('device', 'Step 3. Drizzle with olive oil, season, and roast for 35 minutes.'))
def s4(h):
    h.wait(15.2); h.speak('alan', 'Make it for four'); hear(h, 'make it for 4', 0.2)
    reply(h, h.speak('device', 'Scaled to 4 servings.')); h.wait(1.5)
    h.speak('alan', 'Finished cooking'); hear(h, 'finished cooking', 2.0)
if __name__ == '__main__':
    run_clip('hands_busy', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True, init_scripts=(FAKE,))
    sheet('hands_busy', [4, 12, 22, 32, 44])
