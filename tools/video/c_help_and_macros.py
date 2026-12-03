"""Clip (overnight batch, 3 Dec 2026): Help on the dashboard (Guides, I'm confused) and Macro advice in Settings. Doris demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_help_and_macros/c_help_and_macros.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Stuck, or just curious? At the bottom of the dashboard, the Guides card has How it works, and a button for when something confuses you.",
 "Tap Something confused me, pick what it was, and add a few words if you like. It holds only the screen and the app version, and nothing is sent unless you choose to share it.",
 "In Settings, Macro advice explains what changing your targets actually does. Open it before you change a number, so you know what to expect. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-today', 1.0)
    h.page.evaluate("document.getElementById('dashSection-guides').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(4.0)
def s1(h):
    h.tap('#dash-guides-wrap a[onclick*="mhConfusedOpen"]', 2.5)
    h.tap('#mhConfusedChips button >> nth=0', 1.5); h.tap('#mhConfusedWords', 0.5); h.page.keyboard.type('Not sure what this number means', delay=120); h.wait(2.5)
def s2(h):
    h.tap('#mhConfusedClose', 0.8)
    h.tap('#maintab-settings', 1.2)
    h.page.evaluate("var w=document.getElementById('macroAdviceWrap'); var t=w.previousElementSibling; t.scrollIntoView({behavior:'smooth',block:'center'});"); h.wait(1.5)
    h.page.evaluate("document.getElementById('macroAdviceWrap').previousElementSibling.click()"); h.wait(1.0)
    h.page.evaluate("document.getElementById('macroAdviceWrap').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(6.0)
if __name__ == '__main__':
    run_clip('help_and_macros', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=doris')
