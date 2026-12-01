"""Clip (batch A, 27 Nov 2026): Use up what is about to go + leftovers (Use soon card, Ideas, leftovers freeze). Raj demo persona. Out out_use_up/c_use_up.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Food that is about to go off, and how to use it up. With cupboards switched on, open Log, Shopping, My Cupboards.",
 "Anything with a use-by date coming up lands in a Use Soon card. Spinach is tomorrow, and the yoghurt is two days away.",
 "Tap Ideas on the spinach, and the meal chat opens with it already in the box. Ask for an idea built around it.",
 "Cook a big batch and the leftovers are tracked too. The app knows how long cooked food keeps in the fridge.",
 "Tap Freeze and the clock stops. Thaw it later and the days start again. Bin it if it went off, and it is counted as waste.",
 "Past the use-by date, the cupboards warn you. Fewer thrown-out meals, and a shop that costs less. Sample data shown. Not medical advice.",
]
SEED = """()=>{const iso=n=>{const d=new Date();d.setDate(d.getDate()+n);return d.toLocaleDateString('en-CA')};
 mhStockTrack('Spinach',{base:'g',pack:200,serving:80,shop:'Asda'});mhStockTrack('Greek yoghurt, 0% fat',{base:'g',pack:500,serving:150,shop:'Asda'});mhStockTrack('Chicken breast, grilled',{base:'g',pack:600,serving:150,shop:'Asda'});
 for(const n of ['Spinach','Greek yoghurt, 0% fat','Chicken breast, grilled']) mhStockSetLevel(mhShopKey(n),n==='Spinach'?160:400);
 mhStockSetUseBy(mhShopKey('Spinach'),iso(1));mhStockSetUseBy(mhShopKey('Greek yoghurt, 0% fat'),iso(2));mhStockSetUseBy(mhShopKey('Chicken breast, grilled'),iso(-1));
 const r=loadRecipes()[0];if(r){const o=mhStockLoad();o.cooked=o.cooked||{};o.cooked[r.id]=4;o.cookedAt=o.cookedAt||{};o.cookedAt[r.id]=Date.now();mhStockSave(o);}
 mhShopRender();}"""
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8); h.tap("button:has-text('Turn cupboards')", 1.2)
    h.page.evaluate(SEED); h.wait(1.5)
def s1(h):
    # 1 Dec 2026: My cupboards now opens fully closed (v3.10.1559), so open the Use soon list if it is folded
    if not h.page.query_selector("[data-soon-row]"): h.tap("[data-use-soon] > div", 0.8)
    h.page.evaluate("var e=document.querySelector('[data-use-soon]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3)
def s2(h): h.tap("[data-soon-row='Spinach'] button:has-text('Ideas')", 2.5)
def s3(h):
    h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8)
    h.page.evaluate("var e=document.querySelector('[data-leftovers]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.5)
def s4(h): h.tap("[data-cooked] button:has-text('Freeze')", 2.5)
def s5(h):
    h.page.evaluate("var e=document.querySelector('[data-expired]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
run_clip('use_up', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=raj')
