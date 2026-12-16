"""Saved reports with a reminder (16 Dec 2026): Settings > Report Profiles > New, the six steps, a weekly reminder, Save, then the saved report in the list. Harold demo persona. Short name typed once (the only typing). Draft voice Piper (Alba); Gemini needs Pete's phone. Output out_saved_reports."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Need to send the same report again and again? Save it once. In Settings, Report Profiles, tap New.",
 "Give it a name, say the one for your clinic visit. Then walk through six short steps.",
 "Pick the treatment it is about, and the measures to include. Most are already chosen for you, so you only remove what you do not need.",
 "The last step is a reminder. Choose weekly, fortnightly or monthly, and the day, and add a written summary at the top if you like. The app only reminds you. You always send the report yourself.",
 "Save, and it sits in your list, ready to build whenever you tap it. Nothing is shared unless you choose to. Sample data shown.",
]
def s0(h):
    h.page.evaluate("switchTab('settings');switchSubTab('settings','manage')"); h.wait(1.5)
    h.smooth('#title-set-reportprofiles'); h.wait(1.5); h.tap('#title-set-reportprofiles button:has-text("+ New")', 1.5); h.wait(1.0)
def s1(h):
    h.tap('#rwName', 0.5); h.page.keyboard.type('Clinic visit', delay=110); h.wait(1.0); h.tap('#reportWizardScroll button:has-text("Next")', 1.2)
def s2(h):
    h.wait(2.0); h.tap('#reportWizardScroll button:has-text("Next")', 1.2); h.wait(2.5); h.tap('#reportWizardScroll button:has-text("Next")', 1.2); h.wait(2.0)
    h.tap('#reportWizardScroll button:has-text("Next")', 1.2); h.wait(2.0); h.tap('#reportWizardScroll button:has-text("Next")', 1.2); h.wait(1.0)
def s3(h):
    h.tap('#reportWizardScroll div[onclick*="frequency=\'weekly\'"]', 1.2); h.wait(1.5)
    h.tap('#reportWizardScroll div[onclick*="dayOfWeek=1"]', 1.0); h.wait(1.5)
    h.tap('#reportWizardScroll div[onclick*="includeSummary=true"]', 1.0); h.wait(2.0)
def s4(h):
    h.tap('#reportWizardScroll button:has-text("Save Report Profile")', 1.5); h.wait(5.0)
run_clip('saved_reports', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=harold', trim_lead=True)
sheet('saved_reports', [2, 9, 16, 28, 40])
