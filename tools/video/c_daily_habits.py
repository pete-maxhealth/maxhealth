"""Clip (batch D, 28 Nov 2026): Water, fasting and supplements. John demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_daily_habits/c_daily_habits.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Three small daily habits, looked after for you. Start with water. On Today, tap a glass, a bottle, or say how much, and the bar fills towards a target that is worked out for you.",
 "Add your local weather, and on a hot day the water target and the exercise tips adjust themselves. See your water chart any time for the pattern.",
 "Fasting times itself. The card counts from your last meal, and shows how long you have gone, with your history a tap away. There is nothing to start or stop.",
 "Supplements have their own tab. Tap each one as you take it, by morning, noon or evening, or just say it out loud. Reorder them to match your shelf. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.evaluate("document.getElementById('waterBody').scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap('.water-btn:has-text("Glass")', 1.0); h.tap('.water-btn:has-text("Bottle")', 1.5); h.tap('.water-btn:has-text("Can")', 1.5)
def s1(h):
    h.tap('.water-btn:has-text("Glass")', 1.5); h.wait(4.0)
def s2(h):
    h.page.evaluate("document.getElementById('fastingBodyIcon').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(5.5)
def s3(h):
    h.page.evaluate("['mhFibreHistModal','metricDrillOverlay'].forEach(i=>{var m=document.getElementById(i);if(m)m.remove()})")
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8); h.tap('#todaytab-supplements', 1.5)
    h.tap('[onclick*="toggleSupplement(\'demo_sup0\'"]', 1.2); h.tap('[onclick*="toggleSupplement(\'demo_sup1\'"]', 1.2); h.tap('[onclick*="toggleSupplement(\'demo_sup2\'"]', 1.5); h.wait(2.0)
run_clip('daily_habits', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=john')
