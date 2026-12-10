"""Social mode (10 Dec 2026): a wedding, a holiday, a night out. Pick Occasion on Today, tap 3 days, see the banner and the carb guide, find it in Settings, end it early with Undo. Doris demo persona, sample data only. Output out_social_mode."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "A wedding, a holiday, a long weekend. Real life does not fit one day at a time, and your app should not make you feel bad about it.",
 "On Today, choose Occasion or Holiday. Then tap how many days it should last: two, three or a week.",
 "That is it. Social mode is on. The banner shows when it ends, and your carbs become a guide for those days, not a failure.",
 "Settings has the full list, with your own carb ceiling, a first day in the past if you forgot to start it, and a wedding already planned in the sample.",
 "End it early any time, and Undo is one tap away. Nothing is hidden, and the app goes back to normal by itself. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-today', 1.0); h.page.evaluate("document.getElementById('dashSection-daymode').scrollIntoView({behavior:'auto',block:'start'})"); h.wait(3.5)
def s1(h):
    h.tap('.day-mode-btn.occasion', 1.2); h.page.evaluate("document.getElementById('socialQuick').scrollIntoView({behavior:'auto',block:'center'})"); h.wait(2.5); h.tap('#socialQuick span >> nth=1', 1.0)
def s2(h):
    h.page.evaluate("document.getElementById('toast')&&(document.getElementById('toast').style.display='none')"); h.page.evaluate("document.getElementById('socialBanner').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
def s3(h):
    h.page.evaluate("switchTab('settings', document.getElementById('maintab-settings')); switchSubTab('settings','manage'); document.getElementById('set-social-wrap').style.display='block'"); h.wait(1.0)
    h.page.evaluate("document.getElementById('title-set-social').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(4.0)
def s4(h):
    h.page.evaluate("document.getElementById('toast').style.display=''; mhSocialEndNow()"); h.wait(2.0); h.tap('#toast .toast-undo', 1.0); h.wait(1.5)
run_clip('social_mode', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', trim_lead=True)
sheet('social_mode', [3, 9, 15, 24, 32])
