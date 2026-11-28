"""Clip (batch E, 28 Nov 2026): Settings sorted by topic, with search. Doris demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_settings_topics/c_settings_topics.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "There is a lot in Settings, so it sorts itself. Open Settings, tap Filter, and pick a topic. Me and targets, AI and alerts, Health tracking, About and setup, or Advanced.",
 "Me and targets holds your profile, your goal, and the numbers worked out for you. Change your units to kilograms, pounds, or stones and pounds, and everything follows.",
 "AI and alerts is where you choose your AI helper, or stay local only. Your data stays on your phone, and nothing is sent anywhere unless you say so. Language is here too, in nine languages.",
 "Looking for one setting? Tap the magnifying glass and type a word. It finds the setting, and takes you straight there. Sample data shown. Not medical advice.",
]
def pill(h, name): h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.8) if False else None
def s0(h):
    h.tap('#maintab-settings', 1.2); h.tap('[onclick*="mhTogglePills"] >> visible=true', 1.0); h.tap('[onclick*="mhTopicSet(\'manage\',\'me\')"]', 2.5)
def s1(h):
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(2.0)
    h.tap('#gwuLbs', 1.5); h.tap('#gwuSt', 1.5); h.tap('#gwuKg', 1.5)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(1.0)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 1.0); h.tap('[onclick*="mhTopicSet(\'manage\',\'ai\')"]', 3.0)
def s3(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8)
    h.tap('[onclick*="openSiteSearch"]', 1.5); h.page.keyboard.type('water', delay=250); h.wait(3.5)
run_clip('settings_topics', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=doris')
