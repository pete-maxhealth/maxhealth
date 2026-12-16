"""Clip (4 Dec 2026): Health Connect - where your phone's steps and sleep arrive, how to check it is working, and where to fix permissions. Tom demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_health_connect/c_health_connect.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from _settings_group import go
LINES = [
 "On Android, Health Connect is how your steps, sleep and heart rate reach MaxedHealth from your watch or ring. Search for Health Connect, and Sync Wearable Data shows what has come in.",
 "Is it working? The Pipeline and Health Connect log lists each import, and one button shows Health Connect on its own, so a stale sync is easy to spot.",
 "If data stops arriving, About has the fix. It says where to open Health Connect permissions on your phone, and how to keep the app running in the background. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 1.0); go(h, 'imp-sync', 'health connect')
def s1(h): go(h, 'set-pipelinelog', 'health connect', dwell=1.5); h.smooth('#set-pipelinelog-wrap', 'start'); h.wait(3.5)
def s2(h): go(h, 'set-about', 'keep running', dwell=1.0); h.smooth('#help-keeprunning', 'center'); h.wait(1.0); h.page.evaluate("document.getElementById('help-keeprunning').previousElementSibling.click()"); h.wait(1.0); h.smooth('#help-keeprunning', 'center'); h.wait(6.0)
if __name__ == '__main__':
    run_clip('health_connect', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=tom')
