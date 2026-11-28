"""Clip (batch E, 28 Nov 2026): A day with John. John demo persona (sample data only). Logging route: search with a few letters. Trends view: Patterns.
Output /home/claude/voice/clip/out_day_john/c_day_john.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A day with John. John has type two diabetes, is not very active, and is trying to lose weight, so the carbs matter as much as the calories.",
 "He logs lunch by typing a few letters of a name, and picking the food from his own library. The carbs come with it, worked out for the portion.",
 "On Today, the tiles update straight away, and the carbs tile shows how much room is left for the rest of the day.",
 "In Insights, the Patterns view looks for connections in his own data, such as what happens to his weight and his sleep on higher carb days.",
 "Information to take to his appointment, in his own words and numbers. Sample data only. Not medical advice.",
]
def s0(h):
    h.page.evaluate("window.scrollTo({top:260,behavior:'smooth'})"); h.wait(3.5)
def s1(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-log', 0.8); h.tap('#searchBtn', 0.8); h.page.type('#foodSearchInput', 'chick', delay=300); h.wait(1.0)
    h.tap('#foodSearchPanel >> text=Chicken breast, grilled', 1.2); h.tap('button:text-matches("^\\d+g") >> visible=true >> nth=0', 1.2); h.tap('button:has-text("LOG →")', 2.0); h.page.evaluate("try{closeFoodSearch()}catch(e){}"); h.wait(0.6)
def s2(h):
    h.tap('#maintab-today', 1.2); h.page.evaluate("window.scrollTo({top:420,behavior:'smooth'})"); h.wait(3.5)
def s3(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.2)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'patterns\')"] >> visible=true', 2.0)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
def s4(h):
    h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(4.5)
run_clip('day_john', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=john')
