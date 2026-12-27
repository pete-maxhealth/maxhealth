"""Premium Max talks as it writes (17 Dec 2026). The app's real live path: the first sentences are read aloud while the rest is still streaming in; Stop speaking. Alex demo persona, fake demo licence.
The answer is a PREPARED SAMPLE (the demo makes no AI calls) and the read-aloud is the flat stand-in voice made here, mixed at the moment the app asks for each piece. Output out_max_talks."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
import premax_lib
from c_talk_it_through_lib import FAKE_SR
LINES = [
 "Premium Max can talk as well as write. Ask your question, and Max starts reading the answer aloud while the rest is still being written.",
 "Listen. It is already talking.",
 "You do not wait for the whole answer. The first sentences begin as soon as they are written, and a Stop speaking button is there if you have heard enough. Say stop, or thanks, and Max stops too.",
 "Choose the voice in Settings, or keep the one on your phone. Premium Max is coming soon. In this film the answer is a prepared sample and the voice is a stand-in. Sample data shown.",
]
A = "Your weight is moving up, from 75.6 to 76.0 kilos over the last fortnight, but slowly. Your aim is to gain, and the data shows why. You are averaging 2,269 calories against a target of 2,800, and 127 grams of protein against 180. That is about 530 calories a day short. Try adding one extra portion of protein at lunch for a week, then ask me again."
Q = "why is my weight going up so slowly"
if False:   # the app's own spoken pieces, listed for gemini_narration_make.py (it reads the script, it does not run it)
    h.speak('device', 'Your weight is moving up, from 75.6 to 76.0 kilos over the last fortnight, but slowly. Your aim is to gain, and the data shows why.')
    h.speak('device', 'You are averaging 2,269 calories against a target of 2,800, and 127 grams of protein against 180. That is about 530 calories a day short. Try adding one extra portion of protein at lunch for a week, then ask me again.')
def setup(h): premax_lib.install(h, [A], wpm=450, speak=True, clip='max_talks'); h.page.evaluate(FAKE_SR)
def s0(h):
    h.tap('#maintab-today', 1.0); h.wait(0.6); h.wait_narr(); h.page.evaluate(FAKE_SR); h.tap('#mhMaxFab', 0.8)
    d = h.speak('alan', 'why is my weight going up so slowly'); h.wait(d + 0.3); h.page.evaluate("t=>window.__say(t)", Q)
def s1(h):
    h.page.wait_for_function("window._mhMaxThread && window._mhMaxThread.length>=2", timeout=90000); h.wait(1.0)
    for _ in range(120):
        if not h.page.evaluate("!!(window._mhCloudPlaying || window._mhLive)"): break
        h.wait(0.5)
    print('PIECES', len(h.pieces), [round(p['asked'], 1) for p in h.pieces], [round(p['dur'], 1) for p in h.pieces], flush=True)
    premax_lib.collect(h); h.wait(max(0.0, h.speech_end + 1.0 - h.now()))
def s2(h): h.wait_narr()
def s3(h): h.wait_narr()
run_clip('max_talks', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True, init_scripts=[premax_lib.licence_init()])
sheet('max_talks', [6, 14, 24])
