"""Clip (22 Dec 2026, Pete): hands busy, voice on. Cook Mode listens: start, next, two named timers, cancel one, ingredients, read step three, make it for four, end.
Alex demo persona, Chicken thigh and pepper traybake (demo_r10), steps seeded for the clip. A man's voice says the commands (h.speak 'alan'); a stand-in speech recogniser hands the app the same
words (no microphone in the sandbox). The app's spoken replies (each step read aloud, the ingredients, 'Scaled to 4 servings.') are the phone's own voice, made with h.speak('device', ...) (Piper Alba, needs en_GB-alba-medium.onnx.json). No eggs or toast (Pete, 22 Dec).
Output /home/claude/voice/clip/out_hands_busy/c_hands_busy.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Hands covered in flour, or standing at the hob? Cook mode listens. Open a recipe that has steps, tap Cook, and just talk to it.",
 "Say start, and it begins at step one. Say next, and it moves on, reading each step aloud.",
 "Two things on the go? Say fifteen minutes for chicken and ten minutes for pasta. Each gets its own named timer, and you can cancel either one by name.",
 "Lost your place? Say ingredients, and it shows the list and reads it out. Say read step three, to jump straight there.",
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
def cmd(h, said, heard, answer=None, tail=0.4):
    """The person says it (their voice plays in full), THEN the app hears it and acts, THEN the app's own voice replies. Nothing overlaps: the reply starts only after the person has finished, and the next thing waits for the reply to end."""
    d = h.speak('alan', said); h.wait(d + 0.3)
    h.page.evaluate("t=>window.__say(t)", heard); h.wait(0.5)
    if answer: h.wait(h.speak('device', answer) + tail)
    else: h.wait(tail)
def s1(h):
    h.wait_narr(); cmd(h, 'Start', 'start', 'Step 1. Heat the oven to 200 degrees.')
    cmd(h, 'Next', 'next', 'Step 2. Slice the peppers and onion and put them in a tray with the chicken thighs.')
def s2(h):
    h.wait_narr(); cmd(h, 'Fifteen minutes for chicken and ten minutes for pasta', '15 minutes for chicken and 10 minutes for pasta', 'Chicken timer set for 15 minutes.')
    h.wait(h.speak('device', 'Pasta timer set for 10 minutes.') + 1.5)
    cmd(h, 'Cancel the pasta timer', 'cancel the pasta timer', 'Pasta timer cancelled.'); h.wait(1.0)
def s3(h):
    h.wait_narr(); cmd(h, 'Ingredients', 'ingredients', 'Ingredients: Chicken thigh, roasted, 300 grams. Peppers, 250 grams. Onion, 120 grams. Olive oil, 15 grams')
    cmd(h, 'Read step three', 'read step 3', 'Step 3. Drizzle with olive oil, season, and roast for 35 minutes.')
def s4(h):
    h.wait_narr(); cmd(h, 'Make it for four', 'make it for 4', 'Scaled to 4 servings.'); h.wait(1.0)
    cmd(h, 'Finished cooking', 'finished cooking', None, tail=2.0)
if __name__ == '__main__':
    run_clip('hands_busy', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True, init_scripts=(FAKE,))
    sheet('hands_busy', [4, 12, 22, 32, 44])
