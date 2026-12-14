"""Chain 1 (pilot, 5 Dec 2026): Idea to plate. Plan my week -> shopping list from the plan -> tick the aisles -> Shopping complete -> cupboards topped up -> Trust my plan logs it.
Sam demo persona, sample data only, taps only, nothing typed. Cupboards switched on in setup (trimmed); four foods from the generated list are counted before ticking, as a receipt import would have done.
Output /home/claude/voice/clip/out_chain1_idea_to_plate/c_chain1_idea_to_plate.mp4"""
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "From a meal idea to the plate, with almost nothing typed. On Today, the Meal plan card has Plan My Week. Tap it.",
 "It lays out seven days from your own saved meals, inside your calorie, protein and carb targets. Not keen on one? Another idea swaps it. Happy? Tap Add.",
 "Now open Log, then Shopping, and tap From my plan. The whole week's ingredients land on your list, each counted once and sorted into aisles.",
 "Wondering why something is there? Why are these on my list shows which meal needs it.",
 "In the shop, tick a whole aisle at a time. Five taps, and everything is in the basket.",
 "Tap Shopping complete, then Empty the basket. For the foods you count in My cupboards, it asks what you bought. Check the amounts, and tap Update stock.",
 "Open My cupboards and the stock is back up. Foods you do not count yet can be added from here, so next time they look after themselves.",
 "Back on Today, tick Trust my plan, and each meal is logged for you at its time. Idea, list, shop, cupboard and plate, one chain. Sample data shown. Not medical advice.",
]
SEED = """()=>{const n=mhShopLoad().items.filter(i=>!i.hidden&&!i.nonFood&&(i.qty||1)<=2).slice(0,4).map(i=>i.name);
 n.forEach(x=>{mhStockTrack(x,{base:'g',pack:250,serving:100,shop:'Asda'});mhStockSetLevel(mhShopKey(x),20);});mhShopRender();}"""
def setup(h):
    h.tap('#maintab-log', 0.6); h.tap('#logtab-shop', 0.6); h.tap("button:has-text('My cupboards')", 0.6); h.tap("button:has-text('Turn cupboards')", 0.8)
    h.tap('#maintab-today', 0.8)
def s0(h):
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.0)
    h.tap('button:has-text("Plan my week")', 1.5)
def s1(h):
    h.tap('button:has-text("Another idea") >> nth=0', 1.5); h.wait(1.0)
    h.tap('#mhWeekAdd', 1.5)
def s2(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('Shopping list')", 0.8)
    if h.page.locator('button:has-text("From my plan")').count(): h.tap('button:has-text("From my plan")', 2.0)   # since v3.10.1675 adding the week already puts its missing ingredients on the list, so the button is gone
    else: h.wait(2.5)
def s3(h):
    h.page.evaluate(SEED)   # four foods on the list are counted in My cupboards, as a receipt import would have done
    h.tap('text=▸ Why are these on my list?', 3.0)
    h.tap('text=▾ Why are these on my list?', 0.8)
def s4(h):
    for _ in range(5): h.tap('text=☑ ALL >> nth=0', 0.9)
def s5(h):
    h.tap('button:has-text("Shopping complete")', 1.5); h.tap('#mhShopDoneAsk button:has-text("Empty the basket")', 3.5)
    h.tap('button:has-text("Update stock")', 2.0)
def s6(h):
    h.tap("button:has-text('My cupboards')", 2.5); h.wait(2.0)
def s7(h):
    h.tap('#maintab-today', 0.8)
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.2)
    h.tap("span[title='Details'][onclick*='mealplan']", 1.2)
    h.page.evaluate("document.getElementById('mhPlanAuto').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.0)
    h.tap('text=Trust my plan', 2.0); h.wait(1.5)
run_clip('chain1_idea_to_plate', LINES, [s0, s1, s2, s3, s4, s5, s6, s7], 'http://localhost:5757/?demo=sam', setup=setup, trim_lead=True)
sheet('chain1_idea_to_plate', [3, 9, 18, 26, 32, 40, 50, 60])
