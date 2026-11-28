"""Clip (batch E, 28 Nov 2026): A day with Alex. Alex demo persona (sample data only). Logging route: a saved recipe, one tap. Trends view: Body.
Output /home/claude/voice/clip/out_day_alex/c_day_alex.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A day with Alex. Alex trains regularly and is building muscle, so the targets are set for gaining, and the Today screen shows what is left to eat.",
 "Breakfast is a saved recipe. In Library, one tap on Log One Serving puts the whole meal in, ingredients and all, with nothing typed.",
 "Back on Today, the tiles have moved. Calories and protein fill towards the targets, and the planner shows what the rest of the day needs.",
 "Over in Insights, the Body view shows weight and the trend over time, with the phase Alex is in, so you can see whether the plan is working.",
 "Scroll on, and the same data answers the questions that matter to a lifter. Is the weight going the right way, and is the protein there? Sample data only. Not medical advice.",
]
def s0(h):
    h.page.evaluate("window.scrollTo({top:260,behavior:'smooth'})"); h.wait(3.5)
def s1(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.tap('button:has-text("LOG 1 SERVING") >> nth=0', 2.5); h.wait(1.0)
    h.tap('button:has-text("LOG") >> visible=true >> nth=-1', 2.0)
def s2(h):
    h.tap('#maintab-today', 1.2); h.page.evaluate("window.scrollTo({top:420,behavior:'smooth'})"); h.wait(3.5)
def s3(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.2)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'body\')"] >> visible=true', 2.0)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
def s4(h):
    h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(4.5)
run_clip('day_alex', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex')
