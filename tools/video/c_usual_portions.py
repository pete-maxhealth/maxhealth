"""Clip (3 Dec 2026): usual portions. A food keeps several saved amounts as tap pills; logging from the Library is a tap, not a number. Doris demo persona (sample data only).
Greek yoghurt gets its usual amounts in setup (what saving them once leaves behind); the clip taps them, then saves one more. Output /home/claude/voice/clip/out_usual_portions/c_usual_portions.mp4"""
import sys, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet, RING
LINES = [
 "Some foods you eat in the same few amounts. Greek yoghurt might be a small pot, a big pot, or a bowl. Save each amount once, and from then on logging it is just a tap.",
 "On Log, open the Library, and type the start of the name. Three letters is enough. Tap Log on the Greek yoghurt.",
 "Under the amount, her usual portions wait as pills, each with its calories. Tap the big pot, and the calories and macros follow by themselves.",
 "Tap Log, and it lands on Today with the right amount. She never typed a number, and the figures came from her own library.",
 "A new amount? Type it once while logging, and a Save pill appears. Tap it, and it joins the others. Saving one never replaces another. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.reload(); h.wait(3.5); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    h.page.evaluate("(()=>{const l=loadLibrary(); const f=l.find(x=>/^Greek yoghurt/i.test(x.name)); f.portions=[125,250]; saveLibrary(l);})()")
    h.tap('#maintab-today', 0.8)
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-library', 1.0); h.wait(1.5)
def open_food(h, delay):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-library', 1.0); h.wait(0.6)
    h.page.fill('#librarySearch', ''); h.page.dispatch_event('#librarySearch', 'input')
    h.tap('#librarySearch', 0.5); h.page.type('#librarySearch', 'gre', delay=delay); h.wait(1.0)
    h.tap('.library-add-btn:visible >> nth=0', 1.4)
def s1(h): open_food(h, 450)
def s2(h):
    h.wait(1.5); h.tap('#libUsualPills button:has-text("250g")', 1.5); h.wait(2.5)
def s3(h):
    h.tap('button:has-text("Log it")', 1.4); h.wait(3.5)   # the card shows today before and after
    h.tap('#libraryImpactBanner .mh-x', 0.8); h.tap('#maintab-today', 0.8)
    try: h.page.locator('text=Greek yoghurt').first.scroll_into_view_if_needed(timeout=3000)
    except Exception: pass
    h.wait(3.0)
def s4(h):
    open_food(h, 300); h.wait(1.0)
    h.page.fill('#libPortionInput', '200'); h.page.dispatch_event('#libPortionInput', 'input'); h.wait(2.0)
    h.wait(1.0); el = h.page.locator('#libUsualPills button:has-text("Save 200g")').first; bb = el.bounding_box()
    h.page.evaluate(RING, [bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2]); h.wait(0.4); el.click(force=True); h.wait(5.0)
if __name__ == '__main__':
    run_clip('usual_portions', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris', setup=setup)
    sheet('usual_portions', [6, 16, 26, 36, 46, 56, 62, 68])
