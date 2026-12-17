"""Premium Max: talk it through (17 Dec 2026). A spoken question, an answer from your own numbers, a follow-up that remembers the first. Alex demo persona, fake demo licence.
The answers are PREPARED SAMPLES written from the demo persona's own figures (the demo makes no AI calls) and streamed through the app's real code path; the narration says so.
Output out_talk_it_through."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
import premax_lib
LINES = [
 "Premium Max does not stop at fixed phrases. Tap the microphone and ask about your own data, in your own words.",
 "Max answers from your logged numbers. Here it sees the weight creeping up, and your calories and protein both under target. In this film the answer is a prepared sample, because the demo makes no AI calls.",
 "Now follow up. Max remembers the conversation, so there is nothing to explain again. Ask what to change first.",
 "It picks protein, the biggest and easiest gap, and says what to try. Every figure comes from your own days, and anything it cannot see, it says.",
 "Premium Max is coming soon. Free Max still answers your own numbers, with no AI and no cost. Sample data shown. Not medical advice.",
]
A1 = "Your weight is moving up, from 75.6 to 76.0 kilos over the last fortnight, but slowly. Your aim is to gain, and the data shows why. You are averaging 2,269 calories against a target of 2,800, and 127 grams of protein against 180. That is about 530 calories a day short. This is your own logged data, so it is only as complete as your logging."
A2 = "Protein. You are about 53 grams a day short of your target, and it is the easiest gap to close, for example with one extra portion of chicken or a shake at lunch. Your carbs are also under target, so more food, rather than a supplement, is a good first step. Try it for a week, then ask me again."
Q1 = "why is my weight going up so slowly"
Q2 = "and what is the one thing to change first"
FAKE_SR = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; const s=window.__sr; s.onresult({resultIndex:0, results:[r]}); setTimeout(()=>s.onend&&s.onend(),30); }; return 0;})()"""
def setup(h): premax_lib.install(h, [A1, A2], wpm=250, speak=False, clip='talk_it_through'); h.page.evaluate(FAKE_SR)
def ask(h, q, btn='#mhMaxFab'):
    h.page.evaluate(FAKE_SR); h.tap(btn, 0.8)
    d = h.speak('alan', 'why is my weight going up so slowly') if q == Q1 else h.speak('alan', 'and what is the one thing to change first')
    h.wait(d + 0.3); h.page.evaluate("t=>window.__say(t)", q)
def done(h, n): h.page.wait_for_function(f"window._mhMaxThread && window._mhMaxThread.length>={n}", timeout=60000); h.wait(1.0)
def s0(h): h.tap('#maintab-today', 1.0); h.wait(0.6); h.wait_narr(); ask(h, Q1)
def s1(h): done(h, 2); h.wait_narr()
def s2(h): h.wait_narr(); ask(h, Q2, '#mhMaxMic')
def s3(h): done(h, 4); h.wait_narr()
def s4(h): h.wait_narr()
run_clip('talk_it_through', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True, init_scripts=[premax_lib.licence_init()])
sheet('talk_it_through', [6, 14, 24, 34, 44])
