"""Clip: foods as lines in Compare Metrics. Sam demo, taps only. Alba. Output /home/claude/voice/clip/out_compare_foods/c_compare_foods.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Does a food go with how you feel, or how you sleep? Open Insights, Trends, then Compare Metrics.",
 "Search your own logged foods, or just tap a suggestion. Foods and food groups come only from what you have actually logged.",
 "Their lines sit on the same chart as your other metrics, so you can see them side by side.",
 "Give each food its own look: lines, bars or points. A day with meals but without that food reads zero, and a day with nothing logged is a gap, never a guess.",
 "Take any food off with its cross. It also goes into the AI summary and your reports. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.click('#maintab-insights'); h.wait(0.8); h.page.click('#insightstab-trends'); h.wait(0.8)
    h.tap('#trends-compare-metrics', 1.5)
def s1(h):
    h.tap("[onclick*=\"toggleMMGroup('Foods')\"]", 1.0); h.tap('#mmFoodChips button', 1.5); h.tap('#mmFoodChips button >> nth=1', 1.5)
def s2(h):
    h.page.evaluate("document.getElementById('mmChart').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3)
def style(h, kind, n):
    h.tap('.mh-chart-style-btn[data-style="%s"] >> nth=%d' % (kind, n), 1.2)
def s3(h):
    h.page.evaluate("document.querySelector('.mh-chart-style-btn[data-style=bar]').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.2)
    style(h, 'bar', 0); h.wait(1.0)   # first food as bars
def s4(h):
    style(h, 'point', 1); h.wait(1.0)  # second as points
    h.page.evaluate("document.getElementById('mmChart').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.5)
run_clip('compare_foods', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=sam')
