"""Clip (batch A, 27 Nov 2026): Cupboards and stock count themselves. Sam demo persona (sample data only), taps only, no nutrition typed.
Seeds three counted foods through the app's own mhStockTrack (what a receipt or order import does), then logs an egg from the library and shows the cupboard count drop and a low item land on the shopping list.
Output /home/claude/voice/clip/out_cupboards/c_cupboards.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Your kitchen cupboards, counted for you. Open Log, then Shopping, then My Cupboards. It starts off, and one tap switches it on.",
 "Receipts, online orders and your own taps fill it. Here are eggs, Greek yoghurt and whey powder, each counted in its own unit, with a pack size so a bought pack tops it up.",
 "Now log breakfast the normal way. Search for egg, and pick it from your library.",
 "Choose two eggs and tap Log. The cupboards take it off for you, so there is nothing to count twice.",
 "Back in the cupboards, the eggs have dropped by the weight you ate. Whey powder gets logged the same way, and it is nearly gone.",
 "When something runs low, it lands on your shopping list under the right shop, ready for next time. Meal ideas only suggest what you can make, and you can switch cupboards off whenever you like. Sample data shown. Not medical advice.",
]
SEED = """()=>{mhStockTrack('Egg, boiled',{base:'g',pack:360,serving:60,shop:'Asda'});mhStockTrack('Greek yoghurt, 0% fat',{base:'g',pack:500,serving:150,shop:'Asda'});
 mhStockTrack('Whey protein powder',{base:'g',pack:750,serving:25,shop:'Asda'});
 mhStockSetLevel(mhShopKey('Egg, boiled'),360);mhStockSetLevel(mhShopKey('Greek yoghurt, 0% fat'),400);mhStockSetLevel(mhShopKey('Whey protein powder'),75);
 mhStockSetReorder(mhShopKey('Whey protein powder'),50);mhShopRender();}"""
def logit(h, term, pick, portion):
    h.tap('#logtab-log', 0.8); h.tap('#searchBtn', 0.8); h.page.type('#foodSearchInput', term, delay=350); h.wait(0.8)
    h.tap('#foodSearchPanel >> text=' + pick, 1.0); h.tap('button:has-text("' + portion + '")', 0.8); h.tap('button:has-text("LOG")', 1.2)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8); h.tap("button:has-text('Turn cupboards')", 1.5)
def s1(h): h.page.evaluate(SEED); h.wait(2.5)
def s2(h):
    h.tap('#logtab-log', 0.8); h.tap('#searchBtn', 0.8); h.page.type('#foodSearchInput', 'egg', delay=350); h.wait(0.8)
def s3(h):
    h.tap('#foodSearchPanel >> text=Egg, boiled', 1.0); h.tap('button:has-text("2 eggs")', 0.8); h.tap('button:has-text("LOG")', 1.5)
def s4(h):
    h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 1.5)
    h.page.evaluate("logFoods([{name:'Whey protein powder',amount:'30g',kcal:120,protein:24,fat:1,carbs:2}],'whey')"); h.wait(1.2); h.page.evaluate("mhShopRender()"); h.wait(1.8)
def s5(h): h.tap("button:has-text('Shopping list')", 2.5)
run_clip('cupboards', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=sam')
