"""Clip (30 Dec 2026): Practice mode. Starts from a fresh app; practice loads its own sample data. Male narrator, taps only.
Output /home/claude/voice/clip/out_practice_mode/c_practice_mode.mp4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "New here? Try it before you type anything of your own. In Settings, under Guided start, tap Practice on sample data.",
 "Five short tasks, on made-up data. Your own is never touched. First, add a drink with one tap.",
 "Next, ask Max. He answers from the numbers in front of him.",
 "Then see what is changing. Trends draws your weeks.",
 "Put two measures on one chart and see whether they move together.",
 "And Reports sums it up. Tap Done, and you're back where you started. Sample data only. Not medical advice.",
]
def nxt(h): h.tap('#mhPracticeNext', 1.0)
def me(h): h.tap('#mhPracticeShow', 1.8)
def s0(h):
    h.tap('#maintab-settings', 1.0); h.smooth('#settingPractice', 'center'); h.wait(1.5); h.tap('#settingPractice', 2.5)
def s1(h):
    me(h); h.tap('#drinksRows button[onclick^="mhDrinkPlus"] >> nth=0', 2.0)
def s2(h):
    nxt(h); h.wait_narr()   # the question and the app's reply are heard, not just seen (Pete's rule for voice features)
    d = h.speak('alan', "Max, how much protein?"); h.wait(d + 0.2); me(h)
    print('MAX SAID:', h.page.inner_text('#mhMaxOut').replace(chr(10), ' | '), flush=True)
    d = h.speak('device', "Protein: you have had 37.3 grams today. Your target is 100 grams."); h.wait(d + 0.3)
def s3(h): nxt(h); me(h); h.page.mouse.wheel(0, 420); h.wait(2.0)
def s4(h): nxt(h); me(h); h.wait(2.0)
def s5(h):
    nxt(h); me(h); h.wait(2.5); nxt(h); h.wait_narr()
    d = h.speak('alba', "If this helped, please like and subscribe."); h.wait(d + 0.4)
def setup(h): h.page.evaluate("state.onboarded=true; saveState()")
SEED = "(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return (s-1)/2147483646}})()"   # same sample figures every run, so the spoken reply matches the screen
run_clip('practice_mode', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/', setup=setup, trim_lead=True, init_scripts=(SEED,))
