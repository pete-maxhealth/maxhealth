"""Clip (batch A, 27 Nov 2026): Tableware and portion sizes (Settings, sets, use this set). John demo persona. Out out_tableware/c_tableware.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Your own plates and bowls, measured once. In Settings, open Tableware and Portion Sizes.",
 "These are the sizes the AI uses to judge a portion from a photo or a description. A plate, a bowl, a spoon, all in your kitchen's real sizes.",
 "Eating somewhere else for a week? Add a set, such as Holiday, with its own plates and bowls.",
 "Tap Use This Set and the AI judges your portions against those instead. Back home, switch back, or pick a date and it switches itself.",
 "Sizes you never touch simply stay as they are. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 0.8); h.smooth('#title-set-tableware'); h.wait(1.5)
    h.page.evaluate("var w=document.getElementById('set-tableware-wrap');if(w&&getComputedStyle(w).display==='none')toggleSection('set-tableware','set-tableware-wrap','set-tableware-icon')"); h.wait(1.5)
def s1(h): h.page.evaluate("document.getElementById('mhTwCard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(3)
def s2(h):
    h.page.evaluate("window.prompt=()=> 'Holiday'; mhTwAddSet()"); h.wait(2.5)
def s3(h): h.tap("button:has-text('Use this set')", 2.5)
def s4(h): h.wait(2)
run_clip('tableware', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=john')
