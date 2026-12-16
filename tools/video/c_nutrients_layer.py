"""(Nutrient figures on the five logged demo foods are INVENTED sample figures for the demo persona only, set in setup().) Nutrients layer behind Calories & macros (16 Dec 2026): tap Nutrients on the card, see fibre and eight nutrients against your targets, close it, find it again through search. Alex demo persona. Draft narration is Piper (Alba); Gemini voices need Pete's phone. Output out_nutrients_layer."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Your Today screen keeps calories and macros up front, so it stays quick to read.",
 "Want more? Tap Nutrients on the same card. Fibre and eight more nutrients open behind it, each against your own target.",
 "Close it with the cross and you are straight back to calories and macros.",
 "And if you ever lose it, search for Nutrients. The search opens it for you, and the back arrow takes you home. Sample data shown.",
]
def setup(h):
    h.page.evaluate("(()=>{const L=loadLibrary().filter(x=>x&&x.name&&x.kcal).slice(0,5).map((x,i)=>Object.assign({},x,{qty:1,fibre:4+i,satFat:3+i*0.5,sugars:5+i,salt:0.6+i*0.2,iron:1.8+i*0.4,potassium:420+i*90,magnesium:50+i*14,vitd:1.5+i*0.9,omega3:0.2+i*0.15}));logFoods(L,'clip');})()"); h.page.wait_for_timeout(1500)
def s0(h): h.tap('#maintab-today', 1.0); h.smooth('#macrosNutBtn', 'center'); h.wait(3.0)
def s1(h): h.tap('#macrosNutBtn', 1.5); h.wait(6.0)
def s2(h): h.tap('#macrosNutLayer .mh-x', 1.5); h.wait(3.0)
def s3(h):
    h.page.evaluate("siteSearchOpenSettings('dash-fibre','dash','today','dashSection-fibre')"); h.wait(6.0)
run_clip('nutrients_layer', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
sheet('nutrients_layer', [2, 8, 16, 22])
