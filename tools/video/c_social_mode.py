"""Occasions and holidays (27 Dec 2026): tap Occasion on Today, set the last day, choose the targets, find it in Settings, end it with Undo. Doris demo persona, sample data only. Output out_social_mode."""
import sys, os, datetime; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "A wedding, a holiday, a long weekend. Real life does not fit one day at a time, and your app should not make you feel bad about it.",
 "On Today, tap Occasion or Holiday. It starts today, and you choose the last day.",
 "Then choose your targets. Keep the usual ones, relax them with a carb figure of your own, or ignore them. Badges and streaks can pause, and those days stay out of the weight check.",
 "Settings keeps the full list, including the wedding already planned in this sample.",
 "Tap Standard to end it early, and Undo is one tap away. Sample data shown. Not medical advice.",
]
def see(h, el, block='center'): h.page.evaluate(f"document.getElementById('{el}').scrollIntoView({{behavior:'smooth',block:'{block}'}})")
def s0(h):
    h.tap('#maintab-today', 1.0); see(h, 'dashSection-daymode', 'start'); h.wait(3.5)
def s1(h):
    h.tap('.day-mode-btn.occasion', 1.2); see(h, 'dayPlan'); h.wait(1.2)
    h.page.fill('#planTo', (datetime.date.today() + datetime.timedelta(days=2)).isoformat()); h.page.evaluate("document.getElementById('planTo').dispatchEvent(new Event('change'))"); h.wait(1.5)
def s2(h):
    h.tap('#planT_usual', 1.6); h.tap('#planT_ignore', 2.0); h.tap('#planT_relaxed', 1.6); see(h, 'planWeigh'); h.wait(2.0)
def s3(h):
    h.page.evaluate("switchTab('settings', document.getElementById('maintab-settings')); switchSubTab('settings','manage'); document.getElementById('set-social-wrap').style.display='block'"); h.wait(1.0)
    see(h, 'title-set-social', 'start'); h.wait(3.5)
def s4(h):
    h.page.evaluate("switchTabById('today')"); h.wait(0.8); see(h, 'dashSection-daymode', 'start'); h.wait(1.0)
    h.tap('.day-mode-btn.standard', 2.0); h.tap('#toast .toast-undo', 1.0); h.wait(1.5)
run_clip('social_mode', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', trim_lead=True)
sheet('social_mode', [3, 9, 15, 24, 32])
