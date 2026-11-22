"""Clip: Plan my week on the Meal plan card (v3.10.1479). Demo persona, Alba. Output /home/claude/voice/clip/out_plan_my_week/c_plan_my_week.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Planning the week ahead? On Today, the Meal plan card has a Plan My Week button. Tap it.",
 "It lays out seven days, starting tomorrow, using your own saved meals and recipes, and keeps each day within your calorie, protein and carb targets.",
 "A meal with a missing figure is never planned. And a day you have already planned yourself is left alone.",
 "Happy with it? Tap Add. Not quite right? Undo takes back exactly those meals, nothing else.",
 "Your planned week is now on the card, ready to tick off as you eat. It also feeds your shopping list, with each ingredient counted once.",
 "Sample data shown. Not medical advice.",
]
def hl(h, i):
    h.page.evaluate("(i)=>{const d=[...document.querySelectorAll('#mhWeekModal > div > div')].filter(x=>x.style.borderTop||/border-top/.test(x.getAttribute('style')||''));d.forEach((x,k)=>{x.style.outline=k==i?'3px solid #0ea875':'';x.style.outlineOffset='-2px';x.style.borderRadius='8px';});if(d[i])d[i].scrollIntoView({behavior:'smooth',block:'nearest'})}", i)
def s0(h):
    h.page.click('#maintab-today'); h.wait(0.8)
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(0.8)
    h.tap('button:has-text("Plan my week")', 1.2)
    for i in range(0, 3): hl(h, i); h.wait(1.1)
def s1(h):
    h.caption('Seven days, from tomorrow')
    for i in range(3, 7): hl(h, i); h.wait(1.3)
    h.caption('Within your calorie, protein and carb targets'); hl(h, 0); h.wait(1.5)
def s2(h):
    h.caption('Meals with a missing figure are never planned'); hl(h, 99); h.wait(2)
    h.caption('Days you planned yourself are left alone'); h.wait(2.2)
    h.caption('')
    h.page.evaluate("document.querySelectorAll('#mhWeekModal > div > div').forEach(x=>x.style.outline='')")
    h.tap('#mhWeekModal .mh-q', 1.5)
def s3(h):
    h.page.evaluate("document.getElementById('mhWeekHelp') && (document.getElementById('mhWeekHelp').style.display='none')")
    h.tap('#mhWeekAdd', 1.2)
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.2)
    h.page.evaluate("(()=>{const b=[...document.querySelectorAll('#mhPlanBlock button')].filter(x=>x.textContent.includes('Ate it'))[1]; if(b) b.scrollIntoView({behavior:'smooth',block:'center'})})()"); h.wait(2)
def s4(h):
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.5)
    for i in (2, 5, 8, 11):
        h.page.evaluate("(i)=>{const b=[...document.querySelectorAll('#mhPlanBlock button')].filter(x=>x.textContent.includes('Ate it'))[i]; if(b) b.scrollIntoView({behavior:'smooth',block:'center'})}", i); h.wait(2)
def s5(h): h.wait(1.5)
run_clip('plan_my_week', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=maria')
sheet('plan_my_week', [3, 8, 14, 22, 30, 38])
