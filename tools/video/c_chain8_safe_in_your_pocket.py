"""Chain 8 (5 Dec 2026): Safe in your pocket. Phone to phone by QR codes (free, no internet) -> save your data as files -> Restore from backup (daily backups, or a file) with a preview before anything is replaced.
Maria demo persona, sample data only. Output out_chain8_safe_in_your_pocket."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Your data lives on your phone, so keeping it safe matters. Open Settings, then Data. Move files out starts with Share with another phone.",
 "Free, and no internet. One phone shows codes, the other scans them. You choose what travels, and the other phone shows a preview before anything is added.",
 "Or save your data as files you can keep anywhere, in your Downloads, an email or a cloud folder.",
 "And to get it back, open Restore from backup. It can find the phone's own daily backups, or take a backup file.",
 "Restore replaces what is on the phone, so it asks first. Your food, history, recipes and settings, all back. Nothing is sent anywhere. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-import', 1.0)
    h.page.evaluate("document.getElementById('title-imp-qr').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.0)
    h.tap("button:has-text('Share with another phone')", 3.0)
def s1(h): h.tap("button:has-text('Show codes')", 5.0)
def s2(h):
    h.page.evaluate("try{mhxClose()}catch(e){}"); h.wait(1.0)
    h.page.evaluate("var e=[...document.querySelectorAll('summary')].find(s=>/Choose what to send/.test(s.innerText));e&&e.scrollIntoView({behavior:'smooth',block:'center'});e&&e.click()"); h.wait(4.0)
def s3(h):
    h.tap('#title-imp-restore', 1.5)
    h.page.evaluate("document.getElementById('title-imp-restore').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.5)
    h.tap('#mhCheckBackupsBtn', 3.5)
def s4(h):
    h.tap('#restoreBackupList button:has-text("Restore")', 3.5)
    h.tap('#restoreConfirmModal button >> nth=0', 1.5)
run_clip('chain8_safe_in_your_pocket', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=maria', trim_lead=True)
sheet('chain8_safe_in_your_pocket', [4, 14, 24, 34, 44])
