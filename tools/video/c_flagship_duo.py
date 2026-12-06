"""Flagship film, two phones side by side: "Free is good. Premium goes deeper." (6 Dec 2026). Free left (Charon), Premium right (Kore), handing over line by line.
The steps come from the eight chain clips (c_chain*.py), re-used here so both phones walk exactly the same journey. Sample data only.
Run:  python3 tools/video/c_flagship_duo.py            records and builds /home/claude/voice/clip/out_flagship_duo/flagship_duo_nomusic.mp4
Voices:  python3 tools/video/gemini_narration_make.py flagship_duo --list   (Pete runs the real thing on his phone)"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from duo_lib import run_duo


def chain(fname):
    """Load a chain clip script without running it: returns its namespace (setup, s0.., url)."""
    src = open(os.path.join(HERE, fname), encoding='utf-8').read()
    m = re.search(r"\nrun_clip\(.*?'(http://localhost:5757/[^']*)'", src)
    ns = {'__file__': os.path.join(HERE, fname), '__name__': 'chain'}
    exec(compile(src[:src.index('\nrun_clip(')], fname, 'exec'), ns)
    ns['URL'] = m.group(1)
    return ns


def seq(ns, *names):
    def f(h):
        for n in names: ns[n](h)
    return f


C1 = chain('c_chain1_idea_to_plate.py'); C2 = chain('c_chain2_receipt_to_nutrition.py')
F, P = 'free', 'prem'
SCENES = [
 dict(title='Same person, same day, same data', chapter='Start', url=C1['URL'], setup=C1['setup'], both=lambda h: h.wait(2.0), lines=[
   (F, "Same person, same day, same data. On the left, the free app."),
   (P, "On the right, the same app with Premium switched on. We will run eight real journeys through both, and say plainly where they match."),
   (F, "Free is good."), (P, "And Premium goes deeper. Let's see where.")]),
 dict(title='1. From a meal idea to your plate', chapter='1. Idea to plate', both=seq(C1, 's0', 's1'), lines=[
   (F, "Journey one: from a meal idea to your plate. Plan my week lays out seven days from your own saved meals, inside your calorie, protein and carb targets."),
   (P, "Same on my side. Premium does not change this today, apart from a bigger daily allowance when you ask the AI for ideas.")]),
 dict(title='The list is counted once', both=seq(C1, 's2', 's3', 's4'), lines=[
   (F, "One tap puts the whole week's ingredients on your shopping list, sorted into aisles. In the shop, tick a whole aisle at a time."),
   (P, "And every food is counted once. However it got onto the list, it is never double booked.")]),
 dict(title='Cupboards topped up, meals logged', both=seq(C1, 's5', 's6', 's7'), lines=[
   (F, "Shopping complete tops up your cupboards, and Trust my plan logs each meal for you."),
   (P, "All of that is free. Idea, list, shop, cupboard and plate."), (F, "Free is good.")]),
 dict(title='2. A shop receipt to complete nutrition', chapter='2. Receipt to nutrition', url=C2['URL'], setup=C2['setup'], both=seq(C2, 's0', 's1', 's2'), lines=[
   (F, "Journey two: a shop receipt. Paste the text, tap Read it, and every line is matched to a food in your own library."),
   (P, "Add it to your cupboards in one go. Again, identical on both phones. Premium adds nothing here yet, and we would rather tell you.")]),
 dict(title='Fill everything: only what agrees, marked verify', both=seq(C2, 's3', 's4', 's5'), lines=[
   (F, "Foods arrive with gaps. Fill everything completes them from a matching public product, but only when its calories, protein and carbs agree with yours."),
   (P, "Every change is marked verify, with looks right or undo. Nothing you already had is overwritten, and a figure it cannot find stays blank, never guessed.")]),
]
if __name__ == '__main__':
    run_duo('flagship_duo', SCENES, C1['URL'])
