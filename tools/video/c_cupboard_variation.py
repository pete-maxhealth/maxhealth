"""Clip (22 Dec 2026, Pete): from a surprise to the plate, part 2. The same salmon with garlic butter spinach: one-off variation (swap spinach for something similar,
add one ingredient from the library, change the portion), watch the calories and macros follow and the "remaining today" line, log it, see it on Today,
then Insights: Trends and the Nutrient cover report against UK reference intakes.
Sam demo persona (strict-keto setting, so the keto badge shows on Today), sample data only. Low typing: one amount typed, the rest taps. No eggs or toast (Pete, 22 Dec).
Output /home/claude/voice/clip/out_cupboard_variation/c_cupboard_variation.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Part two. Tonight's salmon with garlic butter spinach, but made your way. In the Library, tap Log 1 serving, and a review opens before anything is logged.",
 "Fancy a change? Tap the swap arrows on the spinach, and pick something similar from your own library. The calories and macros change with it.",
 "Missing something? Tap Add ingredient, and pick it from your library. Your saved recipe stays exactly as it was.",
 "Hungrier today? Change the salmon amount, and the whole meal follows. The line underneath shows what is left for the day if you log it now.",
 "Tap Log this meal, and Today adds it up. Calories, protein and the rest, ready for the next meal.",
 "Then the bigger picture. In Insights, Trends shows how your days are moving, and Reports, Nutrient cover, sets what you have eaten against UK reference amounts. Sample data shown. Not medical advice.",
]
HIDE_EGG = """()=>{document.querySelectorAll('#recipeList button[onclick*="reviewRecipeBeforeLogging"]').forEach(b=>{const c=b.parentElement&&b.parentElement.parentElement;if(c&&/egg|toast/i.test(c.innerText))c.style.display='none';});}"""
BTN = "button[onclick*=\"reviewRecipeBeforeLogging('demo_r19'\"]"

# runs for the whole clip: any recipe card or picker row that mentions egg, omelette, toast or muffin is kept out of shot (Pete, 22 Dec: no eggs or toast)
HIDE_LOOP = """()=>{if(window.__hideEgg)return;window.__hideEgg=setInterval(()=>{document.querySelectorAll('#recipeList button[onclick*="reviewRecipeBeforeLogging"]').forEach(b=>{const c=b.parentElement&&b.parentElement.parentElement;if(c&&/egg|omelette|toast|muffin/i.test(c.innerText))c.style.display='none';});document.querySelectorAll('div[data-k]').forEach(d=>{if(/egg|omelette|toast|muffin/i.test(d.innerText))d.style.display='none';});},60);}"""
def setup(h):
    h.page.evaluate(HIDE_LOOP)
    h.tap('#maintab-log', 0.6); h.tap('#logtab-library', 0.8); h.page.evaluate(HIDE_EGG); h.tap('#maintab-today', 1.0)
def s0(h):
    h.tap('#maintab-log', 0.8); h.page.evaluate(HIDE_EGG); h.wait(0.4)
    h.page.evaluate("var b=document.querySelector(\"" + BTN.replace('"', '\\"') + "\");b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.0)
    h.tap(BTN, 2.5)
def s1(h):
    h.page.evaluate("var b=document.querySelector('[id^=combo-log-btn]');b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.5)
    h.tap('[onclick^="substituteComboItem"] >> nth=1', 1.5); h.tap('text=Mixed salad leaves >> visible=true', 3.0); h.wait(1.5)
def s2(h):
    h.tap('text=+ add ingredient >> visible=true', 1.5); h.tap('text=Lemon juice >> visible=true', 3.0); h.wait(1.5)
def s3(h):
    h.page.evaluate("var b=document.querySelector('[id^=combo-log-btn]');b&&b.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.0)
    i = h.page.locator('input[oninput^="scaleComboItem"]').nth(0)
    h.tap('input[oninput^="scaleComboItem"] >> nth=0', 0.3); i.fill(''); i.type('180', delay=120); h.wait(3.5)
def s4(h):
    h.tap('[id^=combo-log-btn]', 2.0); h.tap('#maintab-today', 1.5)
    h.page.evaluate("var e=document.querySelector('[id*=macro],[id*=calor]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(4.0)
def s5(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-trends', 1.2)
    h.tap('button:visible:has-text("7 Days") >> nth=0', 2.0)
    h.page.evaluate("document.querySelector('#insightstab-trends')&&window.scrollTo({top:0})")
    for dy in (420, 420): h.page.evaluate('(dy)=>{const e=document.scrollingElement;e.scrollBy({top:dy,behavior:"smooth"});}', dy); h.wait(2.0)
    h.tap('#insightstab-reports', 1.2)
    h.page.evaluate("document.getElementById('rpt-nutrientscard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(4.5)
if __name__ == '__main__':
    run_clip('cupboard_variation', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=sam', setup=setup, trim_lead=True)
    sheet('cupboard_variation', [4, 14, 24, 34, 46, 58])
