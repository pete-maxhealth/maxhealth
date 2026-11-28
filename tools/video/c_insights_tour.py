"""Clip (batch F, 28 Nov 2026): Trends, Compare, Compare Metrics, Statistics. Maria demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_insights_tour/c_insights_tour.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Insights turns what you log into pictures. Open Trends, pick a period, and sort the charts by topic: body, heart and sleep, food, or patterns.",
 "Every chart has its own shape. Switch the same numbers between a line, bars or a table, and hide the ones you do not care about.",
 "Compare Metrics lays any combination on one chart, so you can see whether sleep and weight move together. Compare Two Periods sets one stretch of your life beside another.",
 "Statistics gives you the plain numbers behind it all, averages, bests and streaks. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-insights', 1.0); h.tap('#insightstab-trends', 1.0); h.tap('#trendsBtn30', 1.5)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'body\')"] >> visible=true', 2.5)
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(3.0)
def s1(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'food\')"] >> visible=true', 2.5)
    h.page.evaluate("window.scrollBy({top:400,behavior:'smooth'})"); h.wait(4.0)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTrendsGroupSet(\'all\')"] >> visible=true', 2.0)
    h.page.evaluate("var e=document.getElementById('metricsToPeriods');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
    h.page.evaluate("var e=document.getElementById('metricsToPeriods');e&&e.click()"); h.wait(4.0)
def s3(h):
    h.tap('#insightstab-stats', 1.2); h.page.evaluate("window.scrollBy({top:400,behavior:'smooth'})"); h.wait(5.0)
run_clip('insights_tour', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=maria')
