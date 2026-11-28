"""Clip (batch E, 28 Nov 2026): A day with Doris. Doris demo persona (sample data only). Logging route: quick log from the library list. Trends view: Heart and sleep.
Output /home/claude/voice/clip/out_day_doris/c_day_doris.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A day with Doris. Doris has recently retired, and wants to lose weight sensibly, without it taking over her day.",
 "She logs from her library. Every food has a Log button, so a regular breakfast is two taps, with the portion remembered.",
 "On Today, the tiles show what is left, and the planner makes sure the day still closes within the target.",
 "In Insights, she looks at heart and sleep together. Resting heart rate, heart rate variability and sleep sit side by side, so she can see how rest and weight move together.",
 "A slow, steady picture, built from small taps. Sample data only. Not medical advice.",
]
def s0(h):
    h.page.evaluate("window.scrollTo({top:260,behavior:'smooth'})"); h.wait(3.5)
def s1(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var e=document.querySelector('.library-add-btn');e&&e.scrollIntoView({block:'center'})"); h.wait(1.0)
    h.tap('.library-add-btn >> visible=true >> nth=0', 1.8)
    h.tap('#libPortionInput', 0.4); h.page.fill('#libPortionInput', ''); h.page.type('#libPortionInput', '30', delay=200); h.wait(1.0)
    h.tap('button:has-text("Log it")', 2.5)
    h.page.evaluate("var b=document.querySelector('#libraryImpactBanner > div:first-child button');b&&b.click()"); h.wait(0.8)
def s2(h):
    h.tap('#maintab-today', 1.2); h.page.evaluate("window.scrollTo({top:420,behavior:'smooth'})"); h.wait(3.5)
def s3(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.2)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'heart\')"] >> visible=true', 2.0)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
def s4(h):
    h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(4.5)
run_clip('day_doris', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris')
