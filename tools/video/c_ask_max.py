"""Ask Max, free half (re-cut 10 Dec 2026 for the round mic button on every screen): open a screen, average vs target, a report range.
Premium AI half is NOT recorded (not built); the last line says so plainly. Doris demo persona, sample data only.
Stand-in speech recogniser hands the app the exact words. Output out_ask_max."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Meet Max. The round microphone sits at the bottom of every screen. Tap it and just say what you want. No typing, and nothing to open first.",
 "Say open history, and History opens at once, from wherever you are.",
 "Ask how your protein is going. Max answers with your own average over the last seven logged days, set against your target.",
 "Ask for a report over a spoken date range, and Reports opens already set to those days.",
 "That is Max for everyone, with no AI and no cost. The full conversation, with any wording and follow-up questions, is coming to Premium. Sample data shown. Not medical advice.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
def setup(h): h.page.evaluate(FAKE)
def fab(h): h.tap('#mhMaxFab', 0.6); h.wait_narr(); h.wait(0.3)   # the narrator finishes, then the person is heard saying it
def said(h, t, d, w):
    h.wait(0.8); h.page.evaluate("t=>window.__say(t)", t); h.wait(max(0.4, d - 0.8) + w)
def s0(h): h.tap('#maintab-today', 1.0); h.wait(2.5)
def s1(h): fab(h); said(h, 'open history', h.speak('alan', 'Open history'), 3.5)
def s2(h):
    h.tap('#maintab-today', 1.0); fab(h); said(h, 'how is my protein average this week', h.speak('alan', 'How is my protein average this week?'), 5.5)
    h.page.evaluate("typeof mhMaxClose==='function' && mhMaxClose()"); h.wait(0.8)
def s3(h): fab(h); said(h, 'reports for the last 30 days', h.speak('alan', 'Reports for the last 30 days'), 4.0)
def s4(h): h.wait(4.0)
run_clip('ask_max', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup, trim_lead=True)
sheet('ask_max', [3, 9, 16, 24, 32])
