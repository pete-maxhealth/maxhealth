"""Max: ask your own data a question with no typing (16 Dec 2026). Max sheet > Guide me wizard (four taps) > the answer > Show in Statistics. Alex demo persona, sample data only.
New narration lines need Gemini voices made on Pete's phone; until then Piper (Alba) is the draft voice. Output out_max_questions."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Tap the Max button at the top. Max can open any screen, log food, and answer questions about your own numbers.",
 "Not sure how to ask? Tap Guide me. Max asks four plain questions and builds the answer. Nothing to type.",
 "First, what do you want to find out? Pick how you are doing on average. Then pick the measure, say protein.",
 "Then the days. Last thirty days. And you can look at every day, or only days above or below a number.",
 "There is your answer, worked out from your own logged days. You can save the question, add it to a report, or show it in Statistics.",
 "One tap opens it in Statistics, already filled in. Save it, and it is a chart you keep, updated every day. Sample data shown. Not medical advice.",
]
def chip(h, t): h.tap(f'#mhMaxWiz .mh-chip:has-text("{t}")', 0.9)
def s0(h): h.tap('#maintab-today', 1.0); h.wait(1.0); h.tap('#mainbtn-max', 1.5); h.wait(2.5)
def s1(h): h.tap('#mhMaxSayings .mh-max-card:has-text("Guide me")', 1.2); h.wait(2.0)
def s2(h): h.tap('#mhMaxWiz div[role=button]:has-text("How am I doing on average")', 1.2); h.wait(1.0); chip(h, 'Protein'); h.wait(1.0)
def s3(h): chip(h, 'last 30 days'); h.wait(1.2); h.tap('#mhMaxWiz .mh-chip:has-text("Every day")', 0.9); h.wait(1.0)
def s4(h): h.tap('#mhMaxWiz button:has-text("Show me")', 1.5); h.wait(5.0)
def s5(h):
    h.tap('#mhMaxOut button:has-text("Show in Statistics")', 1.5); h.wait(3.0)
    h.tap('#statsBuilder button:has-text("Save statistic")', 1.5); h.wait(4.0)
run_clip('max_questions', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=alex', trim_lead=True)
sheet('max_questions', [2, 8, 15, 22, 30, 38])
