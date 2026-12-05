"""Chain 4 (5 Dec 2026): Voice to insight. Say a meal -> matched to your library, day before/after -> Log it -> Today updates -> Insights (Patterns / Statistics) already include it.
Doris demo persona, sample data only. No microphone in the sandbox, so a stand-in speech recogniser hands the app the exact words at the moment they are 'said'. Output out_chain4_voice_to_insight."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Talk instead of typing. On Log, tap the microphone, and just say what you ate. Two eggs. A slice of toast. Done.",
 "Each item is matched to your own library, and your day is shown before and after. Nothing is logged until you say so. Tap Log it.",
 "Today updates straight away, with the calories, protein, carbs and fat for those eggs and that toast.",
 "Now open Insights, then Statistics. Your top foods, your averages and patterns, even sleep on days over a calorie line, all include that spoken meal, with nothing re-entered.",
 "You can also speak commands, like hide the water card. New foods come from a barcode, a label photo or an AI search, so typing numbers is a last resort. Sample data shown. Not medical advice.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
def setup(h): h.page.evaluate(FAKE)
def say(h, t): h.page.evaluate("t=>window.__say(t)", t); h.wait(1.6)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#voiceBtn', 1.0); h.wait(0.8)
    say(h, '2 eggs'); say(h, 'a slice of toast'); say(h, 'done'); h.wait(1.0)
def s1(h):
    h.page.evaluate("document.getElementById('mealPreviewBubble')?.scrollIntoView({block:'start'})"); h.wait(3.0)
    h.tap('button:has-text("LOG IT")', 1.5)
def s2(h):
    h.tap('#maintab-today', 1.0)
    for _ in range(4): h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 380); h.wait(1.6)
def s3(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-stats', 3.5)
def s4(h):
    for _ in range(4): h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 420); h.wait(2.5)
run_clip('chain4_voice_to_insight', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup, trim_lead=True)
sheet('chain4_voice_to_insight', [4, 12, 20, 28, 38, 46])
