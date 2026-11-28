"""Clip (batch E, 28 Nov 2026): About and setup, health check, starter packs. Carol demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_health_setup/c_health_setup.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Something not right? Settings has an About and setup topic. Pick it from the Filter, and everything you need to look after the app is in one place.",
 "Tap Run health check. The app re-fetches itself fresh and tests its own parts, and tells you in plain words if anything needs attention. You can copy the result to send to someone helping you.",
 "Starter packs choose what you see on day one. A pack sets up your screens for the way you track, and everything stays one tap away in Settings, so nothing is ever locked in.",
 "And the app keeps itself up to date, so you never have to hunt for a new version. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 1.0); h.tap('[onclick*="mhTogglePills"] >> visible=true', 1.0); h.tap('[onclick*="mhTopicSet(\'manage\',\'about\')"] >> visible=true', 3.0)
def s1(h):
    h.page.evaluate("var e=document.querySelector('[onclick=\"runAppHealthCheck()\"]');e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.5)
    h.tap('[onclick="runAppHealthCheck()"]', 5.0)
def s2(h):
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
def s3(h):
    h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.5)
run_clip('health_setup', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=carol')
