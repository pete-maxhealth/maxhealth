"""Clip (batch C, 28 Nov 2026): Plan a meal, then "did you eat this?". Harold demo persona (sample data only). Seeds two plans through the app's own plan store (what saying "I'm planning on eating..." creates), so no typing.
Output /home/claude/voice/clip/out_meal_plan/c_meal_plan.mp4"""
import sys; sys.path.insert(0, '/home/claude/mh_main/tools/video')
from clip_lib import run_clip
LINES = [
 "Plan a meal before you eat it. Just say it, or type it, like I am planning on eating chicken and broccoli at one o'clock. It goes onto your Meal Plan card, with the numbers worked out.",
 "The day's tiles show what is planned on top of what you have eaten, so you can see how the day will close, and adjust before you eat.",
 "When the time comes, the app asks, did you eat this? One tap says yes, and it is logged. Changed your mind, or ate something different? Say so, and nothing is guessed.",
 "Prefer not to be asked? Switch on Trust my plan, and each planned meal is logged for you at its time.",
 "It stays off until you switch it on, and you can turn it off whenever you like.",
 "Planned meals never count as eaten until you say so, and they stay out of your history. Sample data shown. Not medical advice.",
]
SEED = """()=>{const lib=loadLibrary();const f=n=>{const x=lib.find(l=>l.name===n);return x?{name:x.name,amount:'150g',kcal:x.kcal,protein:x.protein,fat:x.fat||0,carbs:x.carbs}:null};
 const a=[f('Chicken breast, grilled'),f('Broccoli, steamed')].filter(Boolean), b=[f('Greek yoghurt, 0% fat')].filter(Boolean);
 const d=localISODate();
 mhPlanSave([{id:'p1',date:d,time:'00:05',text:'chicken and broccoli',foods:a},{id:'p2',date:d,time:'23:30',text:'Greek yoghurt',foods:b}]);
 mhPlanRender();}"""
def setup(h): h.page.evaluate(SEED)
def s0(h):
    h.page.evaluate("var e=document.getElementById('mealplanBodyIcon');e&&e.scrollIntoView({block:'center'})"); h.wait(3.0)
def s1(h):
    h.page.evaluate("var e=document.getElementById('calPlanned')||document.getElementById('mealplanBodyIcon');e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.5)
def s2(h):
    h.page.evaluate("document.getElementById('mealplanBodyIcon').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    h.tap('.mh-plan-row button.run-btn >> nth=0', 3.0)
def s_trust(h):
    h.page.evaluate("document.getElementById('mealplanBodyIcon').scrollIntoView({block:'start',behavior:'smooth'})"); h.wait(1.2)
    h.tap('span[onclick*="mhCardInfo(\'mealplan\')"]', 1.2)
    h.page.evaluate("document.getElementById('mhPlanAuto').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.8)
    h.tap('#mhPlanAuto', 3.0)
def s_trust2(h):
    h.tap('#mhPlanAuto', 1.5)
    h.tap('span[onclick*="mhCardInfo(\'mealplan\')"]', 0.8)
def s3(h): h.wait(4.0)
run_clip('meal_plan', LINES, [s0, s1, s2, s_trust, s_trust2, s3], 'http://localhost:5757/?demo=harold', setup=setup)
