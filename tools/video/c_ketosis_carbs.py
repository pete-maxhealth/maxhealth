"""Clip (batch D, 28 Nov 2026): The ketosis and carbs badge watches your day. Sam demo persona (sample data only). Low carb food keeps you in the zone; a high carb one flips the badge; the tap explains why.
Output /home/claude/voice/clip/out_ketosis_carbs/c_ketosis_carbs.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Watching your carbs? The Ketosis and Carbs badge sits at the top of Today, and tells you where the day stands before you have eaten anything.",
 "Log breakfast from your library. Eggs are low carb, so the badge stays green, and the tiles below show what is left for the day.",
 "Now a sandwich, with the bread. The carbs jump, and the badge changes straight away, so you know before the day gets away from you.",
 "Tap the badge for the why. It explains what it is looking at, and what would put you back in range. Everything is sourced, and it is information, never a verdict. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.evaluate("document.getElementById('ketosisBadge').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.0)
def s1(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-log', 0.8); h.tap('#searchBtn', 0.8); h.page.type('#foodSearchInput', 'egg', delay=350); h.wait(0.8)
    h.tap('#foodSearchPanel >> text=Egg, boiled', 1.0); h.tap('button:has-text("2 eggs")', 0.8); h.tap('button:has-text("LOG")', 1.5)
    h.page.evaluate("try{closeFoodSearch()}catch(e){}"); h.tap('#maintab-today', 1.2)
    h.page.evaluate("document.getElementById('ketosisBadge').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(2.5)
def s2(h):
    h.page.evaluate("logFoods([{name:'Bread, wholemeal',amount:'80g',kcal:200,protein:8,fat:2.5,carbs:36},{name:'Banana',amount:'120g',kcal:107,protein:1.3,fat:0.4,carbs:27}],'sandwich')"); h.wait(1.0)
    h.page.evaluate("document.getElementById('ketosisBadge').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(4.0)
def s3(h): h.tap('#ketosisBadge', 4.0); h.wait(1.5)
run_clip('ketosis_carbs', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=sam')
