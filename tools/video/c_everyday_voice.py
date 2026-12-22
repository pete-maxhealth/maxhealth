"""Clip (22 Dec 2026, Pete): "it's for everyone". A normal day by voice for someone with no condition: breakfast, lunch and dinner said aloud (nothing typed), each checked
against her day before and after, logged, then Today and Insights. Carol demo persona (general health), sample data only. A stand-in speech recogniser hands the app the exact
words at the moment they are 'said' (no microphone in the sandbox). No eggs or toast (Pete, 22 Dec).
Output /home/claude/voice/clip/out_everyday_voice/c_everyday_voice.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Not every health app is for a condition. This is Carol, who just wants to eat well and feel good. Her whole day, by talking. On Log, tap the microphone, and say what you had for breakfast.",
 "Each item is matched to her own library, and her day is shown before and after. Nothing is logged until she says so. Tap Log it.",
 "Lunch works the same way. Tap the microphone, say it, and log it.",
 "And dinner. Three meals, and not one of them typed.",
 "Today adds it all up, calories, protein, carbs and fat, against her own targets. No condition needed, only a day you want to understand.",
 "Then Insights, Reports, Nutrient cover, sets what she has eaten against the UK recommended amounts for her age and sex. A self-care guide from her own data, not a target. Sample data shown. Not medical advice.",
]
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
def say(h, t, d=1.5):   # what a real speech engine hands the app, a moment after the voice speaks; d = how long the spoken line lasts
    h.wait(0.8); h.page.evaluate("t=>window.__say(t)", t); h.wait(max(0.4, d - 0.8) + 0.4)
def mic(h, lead):   # open Log and tap the microphone while the narrator talks; the person starts speaking once the narrator has finished the line (lead = seconds of that line)
    h.tap('#maintab-log', 0.8); h.tap('#voiceBtn', 1.0); h.wait(max(0.2, lead - 2.4))
def logit(h):
    h.page.evaluate("document.getElementById('mealPreviewBubble')?.scrollIntoView({block:'start'})"); h.wait(3.0)
    h.tap('button:has-text("LOG IT")', 1.8)
def s0(h):
    mic(h, 12.2)
    say(h, 'a bowl of Greek yoghurt', h.speak('alan', 'A bowl of Greek yoghurt'))
    say(h, 'a handful of blueberries', h.speak('alan', 'A handful of blueberries'))
    say(h, 'done', h.speak('alan', 'Done')); h.wait(1.0)
def s1(h): logit(h)
def s2(h):
    mic(h, 4.8)
    say(h, 'grilled salmon', h.speak('alan', 'Grilled salmon'))
    say(h, 'steamed broccoli', h.speak('alan', 'Steamed broccoli'))
    say(h, 'done', h.speak('alan', 'Done')); h.wait(1.0); logit(h)
def s3(h):
    mic(h, 4.0)
    say(h, 'chicken breast', h.speak('alan', 'Chicken breast'))
    say(h, 'mixed salad leaves', h.speak('alan', 'Mixed salad leaves'))
    say(h, 'done', h.speak('alan', 'Done')); h.wait(1.0); logit(h)
def s4(h):
    h.page.add_style_tag(content='.settings-card:has(#treatmentCardBody),.settings-card:has(#symptomsCardBody){display:none!important}')   # the line says no condition needed: keep symptom and treatment cards off screen
    h.tap('#maintab-today', 1.0)
    for _ in range(3): h.page.mouse.move(180, 400); h.page.mouse.wheel(0, 360); h.wait(1.8)
def s5(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-trends', 1.2); h.tap('button:visible:has-text("7 Days") >> nth=0', 2.0)
    h.page.evaluate('()=>document.scrollingElement.scrollBy({top:420,behavior:"smooth"})'); h.wait(2.2)
    h.tap('#insightstab-reports', 1.2)
    h.page.evaluate("document.getElementById('rpt-nutrientscard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(5.0)
if __name__ == '__main__':
    run_clip('everyday_voice', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=carol', trim_lead=True, init_scripts=(FAKE,))
    sheet('everyday_voice', [4, 14, 24, 34, 44, 58])
