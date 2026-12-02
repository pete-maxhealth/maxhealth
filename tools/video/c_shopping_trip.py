"""Clip (2 Dec 2026, Pete's brief): A full shopping trip. Sam demo persona, sample data only. Taps only (one short typed shop name, one short typed non-food item).
Story: bin what is past use-by, see what is low, add it to the list, add most-eaten foods from the Quick list, second shop + non-food, save the list, tick, Shopping complete,
update stock, then a receipt from the second shop with the cupboards before and after.
Output /home/claude/voice/clip/out_shopping_trip/c_shopping_trip.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A whole shopping trip, start to finish. It begins in My cupboards. Anything past its use-by date is flagged in red, and anything about to go off sits under Use soon.",
 "Bin it, and the amount is already filled in, so it is one tap. What you throw away is remembered for thirty days, so you can see your waste.",
 "Next, what is running low. Each low item has a cart button, and it lands on your list under the shop you buy it from, as does the chicken that is about to expire.",
 "Open the Quick list for the foods you eat most, and add them all in one tap. They come from what you actually logged in the last thirty days, minus what is already on the list.",
 "Add a second shop, and the list splits by shop. Non-food things, like washing-up liquid, go on the same list, and they carry no nutrition at all.",
 "Happy with it? Save the whole list under a name, and bring it back any week you like.",
 "In the shop, tap each aisle off as you go, and press Shopping complete. It asks what you bought, with the pack sizes already filled in, and one tap updates your cupboards.",
 "The butcher gave you a receipt. Paste it in, tap Read it, and every line is matched to a food in your own library.",
 "Add them all in one go, and compare the cupboards: the same foods, now stocked, with the use-by dates reset. Sample data shown. Not medical advice.",
]
RC = "BUTCHERS HIGH ST\\nCHICKEN BREAST 600G   4.50\\nSALMON FILLET 240G   3.80\\nBROCCOLI 350G   0.89\\nCOTTAGE CHEESE 300G   1.10\\nTOTAL 10.29"
SEED = """()=>{
 const f=[['Greek yoghurt, 0% fat',90,15,0,5],['Cottage cheese',98,11,4,3],['Broccoli',55,4,1,8]];
 for(let r=0;r<3;r++) f.forEach(x=>logFoods([{name:x[0],amount:'1 serving',kcal:x[1],protein:x[2],fat:x[3],carbs:x[4]}],'seed'));
 mhStockTrack('Greek yoghurt, 0% fat',{base:'g',pack:500,serving:150,shop:'Asda'});
 mhStockTrack('Chicken breast',{base:'g',pack:600,serving:150,shop:'Butchers'});
 mhStockTrack('Spinach',{base:'g',pack:200,serving:80,shop:'Asda'});
 mhStockTrack('Salmon fillet',{base:'g',pack:240,serving:120,shop:'Butchers'});
 mhStockTrack('Olive oil',{base:'ml',pack:500,serving:15,shop:'Asda'});
 mhStockTrack('Cottage cheese',{base:'g',pack:300,serving:100,shop:'Asda'});
 mhStockSetLevel(mhShopKey('Greek yoghurt, 0% fat'),300); mhStockSetLevel(mhShopKey('Chicken breast'),450);
 mhStockSetLevel(mhShopKey('Spinach'),40); mhStockSetReorder(mhShopKey('Spinach'),100);
 mhStockSetLevel(mhShopKey('Salmon fillet'),240); mhStockSetLevel(mhShopKey('Olive oil'),60); mhStockSetReorder(mhShopKey('Olive oil'),100);
 mhStockSetLevel(mhShopKey('Cottage cheese'),120);
 const d=n=>{const x=new Date();x.setDate(x.getDate()+n);return mhISO(x)};
 mhStockSetUseBy(mhShopKey('Greek yoghurt, 0% fat'),d(-1)); mhStockSetUseBy(mhShopKey('Chicken breast'),d(1)); mhStockSetUseBy(mhShopKey('Salmon fillet'),d(2));
 const s=mhShopLoad(); if(!s.shops.includes('Butchers')) s.shops.push('Butchers'); mhShopSave(s);
 }"""
def setup(h):
    p = h.page
    p.evaluate("mhStockTrack('Egg, boiled',{base:'g',pack:360,serving:60,shop:'Asda'}); mhStockSetLevel(mhShopKey('Egg, boiled'),360)")  # turns cupboards on
    p.evaluate("(function(){var o=mhStockLoad(); delete o.items[mhShopKey('Egg, boiled')]; mhStockSave(o);})()")
    p.evaluate(SEED); h.wait(0.5)
    p.click('#maintab-log'); h.wait(0.6); p.click('#logtab-shop'); h.wait(0.6); p.click("button:has-text('My cupboards')"); h.wait(1.0)
def s0(h): h.wait(1.5); h.tap("button:has-text('Use soon')", 1.2)
def s1(h):
    h.tap("text=bin it", 1.2); h.tap('#appModalConfirm', 1.6)
def s2(h):
    h.tap("#mhCbTabs button:has-text('Low')", 1.0)
    for _ in range(2): h.tap("#stockctlCard [data-stock] >> text=🛒", 1.0)
    h.tap("#mhCbTabs button:has-text('Use soon')", 1.0); h.tap("#stockctlCard [data-stock]:has-text('Chicken') >> text=🛒", 1.2)
def s3(h):
    h.tap("button:has-text('Shopping list')", 1.0)
    if 'show' in h.page.locator('[onclick="mhShopAddToggle()"]').first.inner_text(): h.tap('[onclick="mhShopAddToggle()"]', 0.9)
    h.tap("button:has-text('Quick list')", 1.2); h.tap("text=＋ ALL", 1.2); h.tap("button:has-text('Back to the list')", 1.0)
def s4(h):
    h.tap("button:has-text('Asda')", 0.8); h.tap("button:has-text('Non-nutritional')", 0.6)
    h.tap('#mhShopOwn', 0.3); h.page.type('#mhShopOwn', 'Washing-up liquid', delay=90); h.tap('#mhShopOwnAmount', 0.3); h.page.type('#mhShopOwnAmount', '2 bottles', delay=90)
    h.tap("#view-shop button:text-is('Add')", 1.5)
def s5(h):
    h.tap("button:has-text('Saved lists')", 1.0); h.tap("button:has-text('Save the whole list')", 1.0); h.tap('#appModalConfirm', 1.5)
    h.tap("button:has-text('Back to the list')", 1.0)
def s6(h):
    for _ in range(3):
        try: h.tap("text=☑ ALL", 0.7)
        except Exception: break
    h.tap("button:has-text('Shopping complete')", 1.2); h.tap("text=Empty the basket (then", 1.5)
    h.wait(1.5); h.tap("button:has-text('Update stock')", 1.8)
def s7(h):
    h.tap("button:has-text('My cupboards')", 1.2); h.tap('#view-shop button:has-text("Import")', 1.5)
    h.page.evaluate("document.getElementById('mhOrdText').value='" + RC + "'.replace(/\\\\n/g,'\\n')"); h.wait(1.5); h.tap("button:has-text('Read it')", 2.0)
def s8(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(1.0)
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(b=>/^Add \\d+ items/.test(b.innerText.trim()));b&&b.scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap("button:has-text('items to my cupboards')", 2.5)
run_clip('shopping_trip', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8], 'http://localhost:5757/?demo=sam', setup=setup, trim_lead=True)
