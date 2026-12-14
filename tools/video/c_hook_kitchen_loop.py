"""HOOK video (14 Dec 2026, from the Gemini YouTube analysis and Pete's go-ahead): one 60-90 second film, the kitchen-to-plate loop, pain point first, one question at the end.
Reuses the chain 1 steps (Plan my week, list from plan, tick aisles, Shopping complete, cupboards topped up, Trust my plan), Sam demo persona, sample data, nothing typed.
Voice: a MALE narrator (Pete's rule for new videos): add 'hook_kitchen_loop': 'Charon' to MALE_NARRATOR in narr.py when Pete makes the Gemini files (python3 gemini_narration_make.py hook_kitchen_loop --list).
Description to paste on YouTube is in HOOK_DESCRIPTION below (ends with the question). NOT recorded yet. Output out_hook_kitchen_loop.
Run: python3 tools/video/c_hook_kitchen_loop.py"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from clip_lib import run_clip, sheet
SRC = open(os.path.join(HERE, 'c_chain1_idea_to_plate.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(HERE, 'c_chain1_idea_to_plate.py'), '__name__': 'chain'}
exec(compile(SRC[:SRC.index('\nrun_clip(')], 'c_chain1_idea_to_plate.py', 'exec'), ns)
LINES = [   # about 150 words, about 65 seconds at 2.4 words a second, plus the pauses between steps
 "Paying about fifty pounds a year to type every meal into an app, while half your cupboard goes off? I built one that counts your kitchen too.",
 "Tap Plan my week. It lays out seven days from your own saved meals, inside your calorie and carb targets.",
 "One tap puts the whole week's ingredients on your shopping list, sorted into aisles, each counted once.",
 "In the shop, tick a whole aisle at a time. Five taps, and the basket is full.",
 "Tap Shopping complete, and your cupboards are topped up with what you bought.",
 "Tick Trust my plan, and each meal is logged for you, and comes off your stock. Plan, list, shop, cupboard, plate. One chain.",
 "Free, private, on your own phone, no sign-up. Which would help you most: the list built from your plan, or stock that ticks down as you log? Tell me in the comments. Sample data shown. Not medical advice.",
]
HOOK_DESCRIPTION = ("Most calorie apps ignore what is in your kitchen. This one joins up your meal plan, shopping list, cupboards and food log. Free, private, on your own device, no sign-up: pete-maxhealth.github.io/maxhealth/\n\n"
                    "Which would help you most: a shopping list built from your plan, or cupboard stock that ticks down as you log? Tell me in the comments.\n\nSample data shown. Not medical advice.")
def s0(h): h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(4.0)   # the pain point is spoken over the Today screen
def s1(h): ns['s0'](h); ns['s1'](h)
def s2(h): ns['s2'](h); h.page.evaluate(ns['SEED'])   # four foods on the list are already counted in My cupboards, as a receipt import would have done
def s3(h): ns['s4'](h)
def s4(h): ns['s5'](h)
def s5(h): ns['s6'](h); ns['s7'](h)
def s6(h): h.wait(5.0)
if __name__ == '__main__':
    run_clip('hook_kitchen_loop', LINES, [s0, s1, s2, s3, s4, s5, s6], 'http://localhost:5757/?demo=sam', setup=ns['setup'], trim_lead=True)
    sheet('hook_kitchen_loop', [3, 12, 22, 30, 38, 50, 60])
