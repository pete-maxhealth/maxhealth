"""Clip (batch E, 28 Nov 2026): A day with Raj. Raj demo persona (sample data only). Logging route: the chat box, in plain words. Trends view: Food.
Output /home/claude/voice/clip/out_day_raj/c_day_raj.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A day with Raj. Raj has epilepsy, and follows a therapeutic ketogenic diet with his neurologist, so every gram of carbohydrate counts.",
 "He logs in plain words. Two scrambled eggs and a slice of bacon, and the app turns it into foods and amounts, for him to check.",
 "One tap logs it, and the carbs tile shows how far under the limit he is, before the day has really started.",
 "In Insights, the Food view shows his macros by day, so he can see how steady the diet has been.",
 "Steady days, clear evidence, ready for the next clinic visit. Sample data only. Not medical advice.",
]
def s0(h):
    h.page.evaluate("window.scrollTo({top:260,behavior:'smooth'})"); h.wait(3.5)
def s1(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-log', 0.8); h.tap('#chatInput', 0.5); h.page.type('#chatInput', 'two scrambled eggs and a slice of bacon', delay=70); h.wait(0.8)
    h.tap('.send-btn', 0.5); h.wait(4.5); h.tap('button:has-text("LOG IT") >> visible=true', 2.5)
def s2(h):
    h.tap('#maintab-today', 1.2); h.page.evaluate("window.scrollTo({top:420,behavior:'smooth'})"); h.wait(3.5)
def s3(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.2)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'food\')"] >> visible=true', 2.0)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
def s4(h):
    h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(4.5)
run_clip('day_raj', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=raj')
