"""Clip (22 Dec 2026, Pete): from a surprise to the plate, part 1. Surprise idea -> a saved recipe -> its missing ingredients land on the shopping list
(what the cupboards already hold is left off) -> shop, Update stock -> cupboards before and after -> Cook mode follows the method.
Sam demo persona (strict-keto setting, so the keto badge shows on Today), sample data only, taps only, nothing typed. Recipe: Salmon with garlic butter spinach (demo_r19), steps seeded.
No eggs or toast (Pete, 22 Dec). Salmon and butter are counted in My cupboards (full); spinach and garlic are not held, so they are the missing ones.
Output /home/claude/voice/clip/out_cupboard_surprise/c_cupboard_surprise.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Stuck for dinner, and not sure what you have? In the Library, Try Something New has Surprise buttons, with ideas made from foods already in your cupboards. In this demo it shows a sample answer. We will cook a saved recipe instead: salmon with garlic butter spinach.",
 "First, the cupboards. Salmon and butter are in, with a full pack of each. Spinach and garlic are not on the shelf.",
 "Now open Shopping, tap Recipe, and pick the dish. Only what is missing goes on the list. The salmon and butter you already hold are left off, and the app says so.",
 "In the shop, tick the aisles, then tap Shopping complete. Check the amounts, and tap Update stock.",
 "Back in My cupboards, spinach and garlic are on the shelf now, next to the salmon and the butter. Before and after, with no typing.",
 "Then cook. Open the recipe, tap Cook, and the method is there one step at a time, with the amounts that match your portion. Sample data shown. Not medical advice.",
]
SEED = """()=>{const r=loadRecipes().find(x=>x.id==='demo_r19');
 r.steps=[{id:1,text:'Season the salmon and bake it for 12 minutes.'},{id:2,text:'Melt the butter with the garlic in a pan.'},{id:3,text:'Add the spinach and stir until it wilts, then serve beside the salmon.'}];
 saveRecipes(loadRecipes().map(x=>x.id===r.id?r:x));
 ['Salmon fillet, baked','Butter'].forEach(n=>{mhStockTrack(n,{base:'g',pack:300,serving:100,shop:'Asda'});mhStockSetLevel(mhShopKey(n),300);});}"""
SEED_SPIN = """()=>{['Spinach','Garlic'].forEach(n=>{mhStockTrack(n,{base:'g',pack:200,serving:60,shop:'Asda'});mhStockSetLevel(mhShopKey(n),0);});}"""   # tracked but at zero, so Update stock has something to fill
# the A to Z recipe list opens on egg dishes: hide any recipe card that mentions egg or toast, so none is in shot (Pete, 22 Dec: no eggs or toast)
HIDE_EGG = """()=>{document.querySelectorAll('#recipeList button[onclick*="reviewRecipeBeforeLogging"]').forEach(b=>{const c=b.parentElement&&b.parentElement.parentElement;if(c&&/egg|toast/i.test(c.innerText))c.style.display='none';});}"""

# runs for the whole clip: any recipe card or picker row that mentions egg, omelette, toast or muffin is kept out of shot (Pete, 22 Dec: no eggs or toast)
HIDE_LOOP = """()=>{if(window.__hideEgg)return;window.__hideEgg=setInterval(()=>{document.querySelectorAll('#recipeList button[onclick*="reviewRecipeBeforeLogging"]').forEach(b=>{const c=b.parentElement&&b.parentElement.parentElement;if(c&&/egg|omelette|toast|muffin/i.test(c.innerText))c.style.display='none';});document.querySelectorAll('div[data-k]').forEach(d=>{if(/egg|omelette|toast|muffin/i.test(d.innerText))d.style.display='none';});},60);}"""
def setup(h):
    h.page.evaluate(HIDE_LOOP)
    h.tap('#maintab-log', 0.6); h.tap('#logtab-shop', 0.6); h.tap("button:has-text('My cupboards')", 0.6)
    try: h.tap("button:has-text('Turn cupboards')", 0.8)
    except Exception: pass
    h.page.evaluate(SEED); h.page.evaluate(SEED_SPIN); h.wait(0.6)
    h.tap('#logtab-library', 0.6)
    h.page.evaluate(HIDE_EGG); h.tap('#maintab-today', 3.0)
    h.page.evaluate("document.getElementById('toast').classList.remove('show')")   # no 'Stock changed / Undo' left over from the setup in the opening seconds
def s0(h):
    h.tap('#maintab-log', 0.8); h.page.evaluate(HIDE_EGG); h.wait(0.5)
    h.tap('button:has-text("Try something new")', 0.6)
    h.page.evaluate("var w=document.getElementById('lib-recipes-wrap');if(w&&w.offsetParent!==null)toggleSection('lib-recipes','lib-recipes-wrap','lib-recipes-icon')"); h.wait(0.5)   # the A to Z list opens on an egg dish: once the dialog covers it, fold the Recipes section so no egg card is behind it
    h.tap('#recipeDiscoverModal button:has-text("Surprise savoury")', 1.2); h.wait(4.0)
    h.page.evaluate("var m=document.getElementById('recipeDiscoverModal');m&&m.remove()"); h.wait(0.5)
def s1(h):
    h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 1.0); h.wait(3.0)
def s2(h):
    h.tap("button:has-text('Shopping list')", 0.8); h.tap("button:visible:has-text('🍲 Recipe')", 1.2)
    h.tap("div[data-k]:has-text('Salmon with garlic butter spinach')", 3.5); h.wait(2.0)
def s3(h):
    while h.page.locator('text=☑ ALL').count(): h.tap('text=☑ ALL >> nth=0', 0.9)
    h.tap('button:has-text("Shopping complete")', 1.5); h.tap('#mhShopDoneAsk button:has-text("Empty the basket")', 3.0)
    if h.page.locator('button:has-text("Update stock")').count(): h.tap('button:has-text("Update stock")', 2.0)
def s4(h):
    h.tap("button:has-text('My cupboards')", 2.5); h.wait(3.0)
def s5(h):
    h.tap('#logtab-library', 1.0)
    h.page.evaluate("var w=document.getElementById('lib-recipes-wrap');if(w&&w.offsetParent===null)toggleSection('lib-recipes','lib-recipes-wrap','lib-recipes-icon')"); h.wait(0.8)
    h.page.evaluate("var b=document.querySelector(\"button[onclick*=\\\"openCookMode('demo_r19'\\\"]\");b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.0)
    h.tap("button[onclick*=\"openCookMode('demo_r19'\"]", 3.5); h.wait(3.5)
if __name__ == '__main__':
    run_clip('cupboard_surprise', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=sam', setup=setup, trim_lead=True)
    sheet('cupboard_surprise', [3, 10, 25, 45, 56, 70])
