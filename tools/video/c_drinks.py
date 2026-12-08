"""Clip (8 Dec 2026): Drinks. Alex demo persona (sample drinks week), male narrator, taps only, no typing.
Scenes: the Drinks card, plus and minus, this week's units and the '?' guidance, Choose my usual drinks with the Zero sugar filter, the weekly alcohol chart.
Output /home/claude/voice/clip/out_drinks/c_drinks.mp4"""
import sys; sys.path.insert(0, '/home/claude/mh_main/tools/video')
from clip_lib import run_clip
LINES = [
 "Drinks get their own card on Today. Your usual drinks sit there, each with its portion and strength, and the units worked out from them.",
 "One tap on plus logs a portion now. Tap minus to take one back. Nothing to type. A soft drink, tea or coffee adds its water to your water bar, and alcohol never does.",
 "This week's units are always in view, Monday to today, so you know before you decide. The question mark holds the drinking guidance for your country. The app adds no limit of its own.",
 "Choose your usual drinks from the starter list, or add your own. One filter shows only the zero sugar ones, worked out from the figures and never guessed.",
 "In Insights, the weekly alcohol chart shows units a week, from the strength you set in your Library.",
 "A drink with no strength is counted but not measured, and the card tells you. Sample data only. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-today', 1.0); h.smooth('#drinksRows', 'center'); h.wait(2.0)
def s1(h):
    h.page.evaluate("document.getElementById('drinksRows').scrollIntoView({block:'end',behavior:'smooth'})"); h.wait(1.6)
    h.tap('#drinksRows button[onclick^="mhDrinkPlus"] >> nth=0', 1.8)
    h.tap('#drinksRows button[onclick^="mhDrinkPlus"] >> nth=3', 2.4)
    h.page.evaluate("document.getElementById('drinksRows').scrollIntoView({block:'end',behavior:'smooth'})"); h.wait(2.2)
    h.tap('#drinksRows button[onclick^="mhDrinkMinus"] >> nth=0', 1.8)
def s2(h):
    h.smooth('#drinksWeekUnits', 'center'); h.wait(1.5)
    h.tap('#drinksRows >> xpath=ancestor::div[contains(@class,"water-card") or @id][1] >> .mh-q', 0.3) if False else h.tap('span[onclick="mhCardInfo(\'drinks\')"]', 3.5)
    h.tap('span[onclick="mhCardInfo(\'drinks\')"]', 0.8)
def s3(h):
    h.tap('span[onclick="mhDrinksChoose()"]', 2.0); h.tap('#mhDrinkChips [data-f="zero"]', 3.0)
    h.tap('#mhDrinkChips [data-f="all"]', 1.0)
    h.tap('#mhDrinkChooseOverlay button:has-text("Cancel")', 1.0)
def s4(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.2); h.tap('#trendsBtn30', 1.5)
    h.smooth('#mcAlcohol', 'center'); h.wait(4.0)
    h.wait(2.0)
def s5(h):
    h.tap('#mcAlcohol .mh-q', 0.5); h.wait(5.0)
run_clip('drinks', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=alex', trim_lead=True)
