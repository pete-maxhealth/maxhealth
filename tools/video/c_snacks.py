"""Clip (7 Dec 2026): What next? and My snacks (v3.10.1658 / 1657 / 1656). Demo persona Maria (keto, so fat to go and carbs left show), sample data only. Taps only, no typing, no values entered by hand.
Scenes: the What next? chip and its three ways, My snacks with a protein gap, the portion stepper, Log it, and (spoken only) the one-time 'add to my snacks?' question.
Output /home/claude/voice/clip/out_snacks/c_snacks.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Not sure what to eat next? One button. It says what is left today: the calories, the protein still to go, and on a keto day the fat to go and the carbs you have left too. Then three ways to decide: you pick the categories, it finds something that fits, or you go to your own snacks.",
 "Tap my snacks. Sweet and savoury foods in your library are already here. You can take any away and add it back later, search for another food, or tick in a recipe, like crackers and cheese.",
 "Every snack shows its calories, protein, carbs and fat, and has a portion stepper. It starts at the portion that comes closest to the protein you still need, inside your calories and your carb limit. Tap plus or minus and all four numbers move with it. Then log it, and it is in your day.",
 "Go over, and nothing is blocked. A snack turns amber when it overshoots but does not work against your goal, and red when it breaks your carb ceiling or pushes you into a surplus. You can still log it: the colour is the information.",
 "Pick a food from the snack ideas three times, and if it is not on your own snack list yet, it asks, once, whether to add it there. Say no and it never asks again. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("""saveLibrary([
      {id:'s1',name:'Biltong',kcal:90,protein:18,carbs:1,fat:2,portion:'30g',categories:['savoury']},
      {id:'s2',name:'Dark chocolate',kcal:170,protein:2,carbs:10,fat:12,portion:'30g',categories:['sweet']},
      {id:'s3',name:'Salted peanuts',kcal:170,protein:7,carbs:5,fat:14,portion:'30g',categories:['savoury']},
      {id:'s4',name:'Whey',kcal:120,protein:25,carbs:2,fat:2,portion:'30g',categories:['protein']}]);
      window._demoRecipeSession=[{id:'rx1',name:'Crackers and cheese',servings:2,ingredients:[{name:'Crackers',amount:'40',kcal:160,protein:3,carbs:25,fat:5},{name:'Cheese',amount:'60',kcal:240,protein:15,carbs:1,fat:20}]}];
      mhTreatAdd('Whey'); var s=mhTreatStore(); s.recipes=['rx1']; mhTreatStoreSave(s);
      var t=getTargets()[state.dayMode||'standard']||getTargets().standard; state.todayLog=[];
      logFoods([{name:'Lunch',amount:'1',kcal:Math.round(t.kcal*0.55),protein:Math.max(0,Math.round(t.protein-45)),carbs:6,fat:30,fibre:0}],'Lunch');
      try{ if(!parseInt(localStorage.getItem('mh_target_fat'))) localStorage.setItem('mh_target_fat','140') }catch(e){}
      try{ var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo); var ov=document.getElementById('mhBadgeOverlay'); if(ov) ov.remove(); }catch(e){}
      switchTabById('chat');""")
    h.wait(1.2)
def s0(h):
    h.tap('#treatChip', 4.0)
def s1(h):
    h.tap('button:has-text("My snacks")', 1.5)
    h.page.evaluate("var e=[].slice.call(document.querySelectorAll('.mh-treat-row')).find(function(x){return /Biltong/.test(x.textContent)});e&&e.scrollIntoView({block:'start',behavior:'smooth'})"); h.wait(3.5)
def s2(h):
    i = h.page.evaluate("window._mhSnackRows.findIndex(function(r){return r.base.name==='Whey'})")
    h.page.evaluate(f"document.getElementById('mhSnackRow{i}').scrollIntoView({{block:'center',behavior:'smooth'}})"); h.wait(1.2)
    h.tap(f'#mhSnackRow{i} button[onclick*="mhSnackStep({i},1)"]', 1.2)
    h.tap(f'#mhSnackRow{i} button[onclick*="mhSnackStep({i},-1)"]', 1.2)
    h.tap(f'#mhSnackRow{i} .mh-snack-log', 2.5)
def s3(h):
    h.page.evaluate("""var t=getTargets()[state.dayMode||'standard']||getTargets().standard, tot=calcTotals(state.todayLog||[]);
      var dk=Math.max(0,Math.round(t.kcal-tot.kcal-120)), dc=Math.max(0,Math.round(t.carbs-tot.carbs-8)), dp=30, df=Math.max(0,Math.round((dk-4*dp-4*dc)/9));
      logFoods([{name:'Dinner',amount:'1',kcal:dk,protein:dp,carbs:dc,fat:df,fibre:0}],'Dinner');
      window._mhSnackRows=[]; startTreatFlow();""")
    h.wait(1.0)
    i = h.page.evaluate("window._mhSnackRows.findIndex(function(r){return r.base.name==='Salted peanuts'})")
    h.page.evaluate(f"document.getElementById('mhSnackRow{i}').scrollIntoView({{block:'center',behavior:'smooth'}})"); h.wait(1.5)
    for _ in range(3): h.tap(f'#mhSnackRow{i} button[onclick*="mhSnackStep({i},1)"]', 1.4)
    h.wait(2.0)
    for _ in range(3): h.tap(f'#mhSnackRow{i} button[onclick*="mhSnackStep({i},1)"]', 1.4)
    h.wait(3.0)
def s4(h):
    h.page.evaluate("var e=document.getElementById('chatScroll');e&&e.scrollTo({top:e.scrollHeight,behavior:'smooth'})"); h.wait(3.0)
run_clip('snacks', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=maria', setup=setup)
