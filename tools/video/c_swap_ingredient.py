"""Clip (batch B, 27 Nov 2026): Swap an ingredient. Library first, with your usual swaps and what is in your cupboards offered as one tap chips. Barcode, label and AI routes are named. Alex demo persona (sample data only), no nutrition typed.
Output /home/claude/voice/clip/out_swap_ingredient/c_swap_ingredient.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Missing an ingredient? Here is a creamy sauce, built from your own foods, and the double cream has run out.",
 "Tap the swap icon beside it. The picker opens with the name filled in, and offers your usual swaps, and what is in your cupboards right now.",
 "Single cream is in stock. One tap, and it swaps in at the same amount, with the numbers worked out for you, and the method follows.",
 "Not in your library at all? Search online, scan its barcode, photograph the label, or ask the AI. Every route fills in the numbers, so you never type them. Sample data shown. Not medical advice.",
]
def setup(h):
    p = h.page
    p.evaluate("mhStockTrack('Single cream',{base:'ml',pack:300,serving:30,shop:'Asda'});mhStockSetLevel(mhShopKey('Single cream'),300);mhStockSetOn&&0")
    p.evaluate("openRecipeBuilder()"); h.wait(0.6)
    p.evaluate("""_recipeIngredients.push({name:'Double cream',amount:150,kcal:449,protein:1.7,fat:48,carbs:2.6,fibre:0,polyols:0,_base:{kcal:449,protein:1.7,carbs:2.6,fat:48,fibre:0,polyols:0,baseG:100}});
      _recipeIngredients.push({name:'Cheddar cheese',amount:80,kcal:416,protein:25,fat:34,carbs:0.1,fibre:0,polyols:0,_base:{kcal:416,protein:25,carbs:0.1,fat:34,fibre:0,polyols:0,baseG:100}});
      _recipeSteps.push({id:1,text:'Warm 150g double cream in a pan.'},{id:2,text:'Stir in 80g cheddar cheese until smooth.'});
      mhStepsBaseline(); renderRecipeIngredients(); renderRecipeSteps(); updateRecipeTotals()""")
    p.evaluate("document.getElementById('recipeIngredientsList').scrollIntoView({block:'start'})"); h.wait(0.5)
def s0(h): h.wait(3)
def s1(h): h.tap('[onclick*="substituteBuilderIngredient(0)"]', 3.0)
def s2(h): h.tap('[data-swap-chip="Single cream"]', 3.5)
def s3(h): h.wait(5)
run_clip('swap_ingredient', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex', setup=setup)
