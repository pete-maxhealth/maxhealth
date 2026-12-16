"""Treatment and symptom check-in reminder (16 Dec 2026): Settings > Notifications, switch on the evening check-in, set the time. Harold demo persona. Draft voice Piper (Alba); Gemini needs Pete's phone. Output out_checkin_reminder."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Forget to log your treatments or symptoms? Settings, Notifications, has a quiet evening check-in.",
 "Switch it on and choose the time. It speaks up once, only if you have treatments or symptoms set up and nothing is logged yet today.",
 "No advice, no nagging. If you have already logged, it stays silent. Tap it and it opens Today. Sample data shown.",
]
def setup(h): h.page.evaluate("window.Notification = window.Notification || function(){}; try{Object.defineProperty(Notification,'permission',{get:()=>'granted',configurable:true});Notification.requestPermission=()=>Promise.resolve('granted')}catch(e){}")
def s0(h):
    h.page.evaluate("switchTab('settings');switchSubTab('settings','manage')"); h.wait(1.5)
    h.smooth('#title-set-notifications'); h.wait(1.5); h.smooth('#notif-checkin', 'center'); h.wait(2.5)
def s1(h):
    h.tap('#notif-checkin', 1.5); h.wait(1.0)
    h.page.evaluate("(()=>{const i=document.getElementById('notif-checkin-time');i.value='19:30';i.dispatchEvent(new Event('change'))})()"); h.wait(3.0)
def s2(h): h.wait(5.0)
run_clip('checkin_reminder', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=harold', setup=setup, trim_lead=True)
sheet('checkin_reminder', [2, 8, 14, 20])
