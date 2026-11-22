"""Clip: Nutrient cover (Reports). Sam demo, taps only. Alba. Output /home/claude/voice/clip/out_nutrient_cover/c_nutrient_cover.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Are you getting enough iron, potassium or vitamin D? Open Insights, then Reports, and find Nutrient cover.",
 "It adds up your logged foods, and sets each nutrient against a UK reference for your age and sex.",
 "Every line says how many days had a figure. A food with no figure counts as unknown, never zero, so you see honest minimums, not a guess.",
 "Tap the question mark for how it works. Salt is a limit, not a goal, and total omega-3 has no UK reference, so it shows the average only. Tap any line, like iron, and it charts day by day in Compare Metrics.",
 "Hide it or move it like any card. It is a guide from your own data, not a target. Sample data shown. Not medical advice.",
]
def s0(h): h.page.click('#maintab-insights'); h.wait(0.8); h.page.click('#insightstab-reports'); h.wait(1.2)
def s1(h): h.page.evaluate("document.getElementById('rpt-nutrientscard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(3)
def s2(h):
    for dy in (150, 150, -60): h.page.evaluate("window.scrollBy({top:%d,behavior:'smooth'})" % dy); h.wait(1.8)
def s3(h):
    h.page.evaluate("window.scrollBy({top:-200,behavior:'smooth'})"); h.wait(1); h.tap('#nc-who span[onclick]', 1.5); h.wait(1.5)
    for dy in (220, -120, 140): h.page.evaluate("window.scrollBy({top:%d,behavior:'smooth'})" % dy); h.wait(2.2)
def s4(h): h.tap('.nc-row[data-k=iron]', 1.0); h.wait(5)
run_clip('nutrient_cover', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=sam')
