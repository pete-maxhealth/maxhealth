"""Clip (batch E/F, 28 Nov 2026): Your data: bring it in, move or back it up, check it is complete. Maria demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_data_tour/c_data_tour.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Your data is yours, and it moves with you. In Settings, open the Data tab, and tap Filter to sort it by what you want to do.",
 "Bring data in. Sync your watch or ring, upload a device export, or fill in the CSV template for anything entered by hand. Where two devices disagree, the app tells you which one it trusted.",
 "Move or back up. Export everything to one file, move it to another phone, or restore it. Backups are yours, on your own device, and a restore always asks you first.",
 "Check it is complete. The app looks for gaps in your days, and offers to fill them, so your reports and trends never quietly leave something out. Sample data shown. Not medical advice.",
]
def pick(h, k): h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'import\',\'%s\')"] >> visible=true' % k, 3.0)
def s0(h):
    h.tap('#maintab-settings', 1.0); h.tap('#settingstab-import', 2.0)
def s1(h):
    pick(h, 'bring'); h.page.evaluate("window.scrollBy({top:300,behavior:'smooth'})"); h.wait(4.0)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8); pick(h, 'move'); h.page.evaluate("window.scrollBy({top:350,behavior:'smooth'})"); h.wait(4.0)
def s3(h):
    h.page.evaluate("window.scrollTo({top:0,behavior:'smooth'})"); h.wait(0.8); pick(h, 'check'); h.page.evaluate("window.scrollBy({top:300,behavior:'smooth'})"); h.wait(5.0)
run_clip('data_tour', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=maria')
