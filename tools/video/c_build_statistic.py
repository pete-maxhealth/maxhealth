"""Clip: Build your own statistic, every box, then see it in the clinician report (cross-section chain: Statistics -> Reports). Alex demo persona (no branded theme).
Starts from a ready-made statistic (low typing), changes every other box with an on-screen label for each, saves, then generates a Clinical report that carries it as a chart under SAVED STATISTICS (v3.10.1586).
Walked in the real app 2 Dec 2026. v2: 8 lines, slower middle, captions, hi-res, no demo strip, trimmed lead-in."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "Statistics lets you build your own question. Tap Create. Alex wants the foods that give the most protein, so he starts from a ready-made one.",
 "First, what to measure: protein. Then whether to count a total, or an average each time. He wants the average.",
 "Next, which way round to rank: highest first. And how many to show: the top five.",
 "How far back to look: the last ninety days. And tick compare with the period before, to see what has changed.",
 "Choose how it displays. Here, bars. There is also a ranked list, a table and a donut. Pick a colour, and tick include in summaries, the clinician view and the AI.",
 "Save it, and it sits at the top as a card. Reorder it, hide it, explain it with the AI, copy it, share it, or export it as a CSV.",
 "Now the payoff. In Reports, choose Clinical, and make a report.",
 "And there it is. Your own statistic, drawn as the same chart with the numbers underneath, ready to print or send to your care team. Sample data shown. Not medical advice.",
]
def pick(h, i, label):
    sels = [s for s in h.page.query_selector_all('select') if s.is_visible()]
    sels[i].scroll_into_view_if_needed(); h.page.wait_for_timeout(500); sels[i].select_option(label=label); h.page.wait_for_timeout(1100)
def s0(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-stats', 1.0)
    h.tap('button.run-btn:has-text("Create")', 1.2); h.caption('Start from a ready-made statistic'); h.tap('span:has-text("Top 10 protein sources")', 1.5)
def s1(h):
    h.caption('Measured by: Protein'); pick(h, 1, 'Protein'); h.wait(1.2)
    h.caption('Counted as: Average each time'); pick(h, 2, 'Average each time'); h.wait(1.0)
def s2(h):
    h.caption('Order: Highest first'); pick(h, 3, 'Highest first'); h.wait(1.0)
    h.caption('How many: Top 5'); pick(h, 5, 'Top 5'); h.wait(1.0)
def s3(h):
    h.caption('Over: Last 90 days'); pick(h, 6, 'Last 90 days'); h.wait(1.0)
    h.caption('Compare with the period before'); h.tap('label:has-text("Compare with the period before")', 1.5)
def s4(h):
    h.caption('Display as: Bar chart'); h.tap('span:has-text("Bar chart")', 1.5)
    h.caption('Pick a colour'); h.page.evaluate("var c=document.querySelector('input[type=color]'); if(c){c.scrollIntoView({block:'center'}); c.value='#a78bfa'; c.dispatchEvent(new Event('input',{bubbles:true})); c.dispatchEvent(new Event('change',{bubbles:true}));}"); h.wait(1.8)
    h.caption('Include in summaries, clinician view and AI'); h.tap('label:has-text("Include in summaries")', 1.8)
def s5(h):
    h.caption('Save'); h.tap('button:has-text("SAVE STATISTIC")', 2.0); h.caption('')
    h.page.evaluate("var e=Array.from(document.querySelectorAll('*')).find(x=>x.children.length==0&&/Top 5 foods by average protein/.test(x.textContent)); if(e) e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
def s6(h):
    h.tap('#insightstab-reports', 1.2); h.tap('button:has-text("Clinical")', 1.0)
    h.tap('button:has-text("GENERATE CLINICAL")', 2.5)
def s7(h):
    h.page.evaluate("var e=Array.from(document.querySelectorAll('*')).find(x=>x.children.length==0&&/SAVED STATISTICS/.test(x.textContent)); if(e){ e.scrollIntoView({behavior:'smooth',block:'start'}); setTimeout(()=>window.scrollBy({top:-150,behavior:'smooth'}),700); }"); h.wait(6)
run_clip('build_statistic', LINES, [s0, s1, s2, s3, s4, s5, s6, s7], 'http://localhost:5757/?demo=alex', trim_lead=True)
sheet('build_statistic', [4, 12, 20, 28, 36, 46, 54, 62])
