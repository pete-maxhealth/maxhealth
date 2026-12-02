"""Clip: Build your own statistic, every box, then see it in the clinician report (cross-section chain: Statistics -> Reports). Alex demo persona (no branded theme).
Starts from a ready-made statistic (low typing), changes every other box, saves, then generates a Clinical report that carries it under SAVED STATISTICS.
Walked in the real app 2 Dec 2026; report line 'SAVED STATISTICS' verified."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "Statistics lets you build your own question. Tap Create. Alex wants the foods that give the most protein, so he starts from a ready-made one.",
 "Then make it yours. Choose what to measure, whether to count a total or an average each time, and which way round to rank.",
 "Pick how many to show and how far back to look, and tick to compare with the period before.",
 "Choose how it displays: a ranked list, bars, a table or a donut. Pick a colour, and tick to include it in your summaries, the clinician view and the AI.",
 "Save it, and it sits at the top as a card. Reorder it, hide it, explain it with the AI, copy it, share it, or export it as a CSV.",
 "Now the payoff. In Reports, make a clinical report, and your own statistic is in it, drawn as the same chart with the numbers underneath, ready to print or send to your care team. Sample data shown. Not medical advice.",
]
def pick(h, i, label):
    sels = [s for s in h.page.query_selector_all('select') if s.is_visible()]
    sels[i].scroll_into_view_if_needed(); h.page.wait_for_timeout(250); sels[i].select_option(label=label); h.page.wait_for_timeout(700)
def s0(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-stats', 1.0)
    h.tap('button.run-btn:has-text("Create")', 1.2); h.tap('span:has-text("Top 10 protein sources")', 1.2)
def s1(h):
    pick(h, 1, 'Protein'); pick(h, 2, 'Average each time'); pick(h, 3, 'Highest first')
def s2(h):
    pick(h, 5, 'Top 5'); pick(h, 6, 'Last 90 days'); h.tap('label:has-text("Compare with the period before")', 1.0)
def s3(h):
    h.tap('span:has-text("Bar chart")', 1.0); h.tap('label:has-text("Include in summaries")', 0.8)
    h.page.evaluate("var c=document.querySelector('input[type=color]'); if(c){c.value='#a78bfa'; c.dispatchEvent(new Event('input',{bubbles:true})); c.dispatchEvent(new Event('change',{bubbles:true}));}"); h.wait(1.0)
def s4(h):
    h.tap('button:has-text("SAVE STATISTIC")', 2.0)
    h.page.evaluate("var e=Array.from(document.querySelectorAll('*')).find(x=>x.children.length==0&&/Top 5 foods by average protein/.test(x.textContent)); if(e) e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.5)
def s5(h):
    h.tap('#insightstab-reports', 1.0); 
    h.tap('button:has-text("Clinical")', 0.8)
    h.tap('button:has-text("GENERATE CLINICAL")', 2.0)
    h.page.evaluate("var e=Array.from(document.querySelectorAll('*')).find(x=>x.children.length==0&&/SAVED STATISTICS/.test(x.textContent)); if(e){ e.scrollIntoView({behavior:'smooth',block:'start'}); setTimeout(()=>window.scrollBy({top:-150,behavior:'smooth'}),700); }"); h.wait(5)
run_clip('build_statistic', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=alex')
sheet('build_statistic', [6, 14, 22, 32, 42, 52])
