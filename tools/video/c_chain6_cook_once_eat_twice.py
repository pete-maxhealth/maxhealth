"""Chain 6 (5 Dec 2026): Cook once, eat twice. Log 1 serving of a 3-serving recipe -> "How many did you cook?" -> stock comes off for the pot, two portions wait as leftovers with an eat-by date -> eat one later: nothing more off stock -> Freeze stops the clock.
Raj demo persona, sample data only. Output out_chain6_cook_once_eat_twice."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Cook once, eat twice, and keep the stock right. Here is a recipe that makes three servings, with the cupboards switched on, so it knows what you have.",
 "Tap Log one serving, check the review, and log the meal. Because the recipe makes three, it asks how many you cooked. Leave it at three, and tap OK.",
 "The whole pot comes off your cupboards, not just your plate. And the other two portions are kept as leftovers, with an eat-by date.",
 "Open My cupboards and the Leftovers panel shows them waiting. Eat one tomorrow, and nothing more comes off stock, because it was already counted.",
 "Freezing the rest stops the clock, and thawing it starts the days again. Fewer wasted meals, and a shop that costs less. Sample data shown. Not medical advice.",
]
SEED = """()=>{const r=loadRecipes().find(x=>x.id==='demo_r9');(r.ingredients||[]).forEach(i=>{try{mhStockTrack(i.name,{base:'g',pack:500,serving:100,shop:'Asda'});mhStockSetLevel(mhShopKey(i.name),500);}catch(e){}});}"""
BTN = "button[onclick*=\"reviewRecipeBeforeLogging('demo_r9'\"]"
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8)
    try: h.tap("button:has-text('Turn cupboards')", 1.0)
    except Exception: pass
    h.page.evaluate(SEED); h.wait(1.0); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var b=document.querySelector(\"" + BTN.replace('"', '\\"') + "\");b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s1(h):
    h.tap(BTN, 2.5)
    h.page.evaluate("var b=document.querySelector('[id^=combo-log-btn]');b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.5)
    h.tap('[id^=combo-log-btn] >> nth=0', 2.5)
    h.tap('#appModalConfirm', 2.0)
def s2(h): h.wait(3.0)
def s3(h):
    h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8)
    h.page.evaluate("var e=document.querySelector('[data-leftovers]')||document.querySelector('[data-cooked]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
def s4(h): h.tap("[data-cooked] button:has-text('Freeze')", 3.0)
run_clip('chain6_cook_once_eat_twice', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=raj', trim_lead=True)
sheet('chain6_cook_once_eat_twice', [4, 12, 20, 28, 36])
