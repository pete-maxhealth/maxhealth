"""Clip (22 Dec 2026, Pete): a day said aloud, checked against UK reference intakes. Two meals by voice, logged, then Insights > Reports > Nutrient cover (a guide from the person's own
data, not a target). Doris demo persona (general health), sample data only; stand-in speech recogniser (no microphone in the sandbox). No eggs or toast (Pete, 22 Dec).
Output /home/claude/voice/clip/out_voice_nutrient_cover/c_voice_nutrient_cover.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "What you say becomes a day of data. Doris tells the app what she had for lunch, just by talking.",
 "Matched to her library, checked against her day, and logged with one tap.",
 "Then the question that matters. Am I getting what my body needs? In Insights, Reports, find Nutrient cover.",
 "It adds up her logged foods, and sets each nutrient against a UK reference for her age and sex. A food with no figure counts as unknown, never zero, so the minimums are honest.",
 "Tap any line, like iron, and it charts day by day. It is a guide from your own data, not a target. Hide it or move it like any card. Sample data shown. Not medical advice.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
def say(h, t, d=1.5):
    h.wait(0.8); h.page.evaluate("t=>window.__say(t)", t); h.wait(max(0.4, d - 0.8) + 0.4)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#voiceBtn', 1.0); h.wait(4.2)   # the narrator finishes the line first, then Doris speaks
    say(h, 'grilled salmon', h.speak('alan', 'Grilled salmon'))
    say(h, 'steamed broccoli', h.speak('alan', 'Steamed broccoli'))
    say(h, 'done', h.speak('alan', 'Done')); h.wait(1.0)
def s1(h):
    h.page.evaluate("document.getElementById('mealPreviewBubble')?.scrollIntoView({block:'start'})"); h.wait(3.0)
    h.tap('button:has-text("LOG IT")', 2.0)
def s2(h): h.tap('#maintab-insights', 0.8); h.tap('#insightstab-reports', 1.2)
def s3(h):
    h.page.evaluate("document.getElementById('rpt-nutrientscard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(3)
    for dy in (150, 150, -60): h.page.evaluate("window.scrollBy({top:%d,behavior:'smooth'})" % dy); h.wait(2.0)
def s4(h): h.tap('.nc-row[data-k=iron]', 1.0); h.wait(5)
if __name__ == '__main__':
    run_clip('voice_nutrient_cover', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', trim_lead=True, init_scripts=(FAKE,))
    sheet('voice_nutrient_cover', [4, 12, 20, 32, 44])
