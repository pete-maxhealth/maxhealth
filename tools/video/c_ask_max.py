"""Ask Max, free half (9 Dec 2026): tap Max, speak fixed phrases: average vs target, a report range, open a screen.
Premium AI half is NOT recorded (not built); the last line says so plainly. Doris demo persona, sample data only.
Stand-in speech recogniser hands the app the exact words. Output out_ask_max."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Meet Max. Tap Max in the bar at the bottom, then the microphone, and just say what you want. No typing.",
 "Ask how your protein is going. Max reads your own average over the last seven logged days and sets it against your target.",
 "Ask for a report over a spoken date range, and the Reports screen opens already set to those days.",
 "Or just say where you want to go. Max opens the screen for you.",
 "That is Max for everyone, with no AI and no cost. The full conversation, with any wording and follow-up questions, is coming to Premium. Sample data shown. Not medical advice.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
def setup(h): h.page.evaluate(FAKE)
def say(h, t, w=3.0):
    h.tap('#mhMaxMic', 0.6); h.page.evaluate("t=>window.__say(t)", t); h.wait(w)
def s0(h): h.tap('#mainbtn-max', 1.5)
def s1(h): say(h, 'how is my protein average this week', 5.0)
def s2(h):
    say(h, 'reports for the last 30 days', 3.0)
def s3(h):
    h.tap('#maintab-today', 0.8); h.tap('#mainbtn-max', 1.0); say(h, 'open insights', 3.0)
def s4(h): h.wait(4.0)
run_clip('ask_max', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup, trim_lead=True)
sheet('ask_max', [3, 9, 16, 24, 32])
