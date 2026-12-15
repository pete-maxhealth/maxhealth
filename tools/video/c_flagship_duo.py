"""Flagship film, two phones side by side: "Free is good. Premium goes deeper." (6 Dec 2026). Free left (Charon), Premium right (Kore), handing over line by line.
The steps come from the eight chain clips (c_chain*.py), re-used here so both phones walk exactly the same journey. Sample data only.
Run:  python3 tools/video/c_flagship_duo.py            records and builds /home/claude/voice/clip/out_flagship_duo/flagship_duo_nomusic.mp4
Voices:  python3 tools/video/gemini_narration_make.py flagship_duo --list   (Pete runs the real thing on his phone)"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from duo_lib import run_duo
from panel_lib import panel as _panel
LINES_ONLY = bool(os.environ.get('FLAGSHIP_LINES_ONLY'))   # list the spoken lines without rendering anything


def panel(*a, **k): return None if LINES_ONLY else _panel(*a, **k)


def chain(fname):
    """Load a chain clip script without running it: returns its namespace (setup, s0.., url)."""
    src = open(os.path.join(HERE, fname), encoding='utf-8').read()
    m = re.search(r"\nrun_clip\(.*?'(http://localhost:5757/[^']*)'", src)
    ns = {'__file__': os.path.join(HERE, fname), '__name__': 'chain'}
    exec(compile(src[:src.index('\nrun_clip(')], fname, 'exec'), ns)
    ns['URL'] = m.group(1)
    return ns


def seq(ns, *names):
    def f(h):
        for n in names: ns[n](h)
    return f



C = {n: chain(f) for n, f in [(1, 'c_chain1_idea_to_plate.py'), (2, 'c_chain2_receipt_to_nutrition.py'), (3, 'c_chain3_photo_to_trends.py'), (4, 'c_chain4_voice_to_insight.py'),
                              (5, 'c_chain5_watch_to_today.py'), (6, 'c_chain6_cook_once_eat_twice.py'), (7, 'c_chain7_week_to_conversation.py'), (8, 'c_chain8_safe_in_your_pocket.py')]}
F, P = 'free', 'prem'


def words(lines): return sum(len(t.split()) for _, t in lines)


def pn(name, lines, title, tag, steps, kind='how', foot=''):
    """A full-width explainer scene: the panel is sized to its narration (2.4 words a second, plus a breath), and the scene holds that long."""
    secs = round(words(lines) / 2.4 + 2.5 + 0.35 * len(lines), 1)
    n = len(steps); step_t = max(0.8, (secs - 1.2) / (n + 0.3)); reveal = 0.6 + (n - 1) * step_t + 0.7     # when the last card has finished appearing
    return dict(title=title, lines=lines, panel=panel(name, title, tag, steps, secs, kind, foot), hold=secs, reveal=reveal, both=lambda h: h.wait(1))


def chain_scene(n, title, steps, lines, chapter=None, first=False):
    d = dict(title=title, both=seq(C[n], *steps), lines=lines)
    if chapter: d['chapter'] = chapter
    if first: d.update(url=C[n]['URL'], setup=C[n].get('setup'))
    return d


def _coach_nav(h):
    h.page.evaluate("document.getElementById('carerPreviewModal')?.remove(); document.querySelectorAll('.modal-overlay.show').forEach(e=>e.classList.remove('show'))")   # the share preview from the scene before must not cover the card
    h.page.evaluate("switchTab('insights'); switchSubTab('insights','trends')"); h.wait(1.2)
    h.page.evaluate("document.getElementById('coachCard').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.4)


def _coach_free(h):
    _coach_nav(h); h.wait(7); h.page.evaluate("document.querySelector('#coachCard a').scrollIntoView({behavior:'smooth',block:'center'})")


def _coach_prem(h):
    _coach_nav(h); h.wait(9); h.tap('#coachGo', 1.0); h.wait(5)
    h.page.evaluate("document.getElementById('coachOut').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(6)
    h.page.evaluate("document.getElementById('coachOut').lastElementChild.scrollIntoView({behavior:'smooth',block:'end'})")


COACH = dict(title='The Coach: your week, read for you', chapter='Coach: your week, read for you', free=_coach_free, prem=_coach_prem, lines=[
   (P, "Now the one that shows you something new: the Coach. It reads everything you log, what you eat and when, the gaps between meals, sleep, steps, weight, symptoms and treatments, and writes you a short note."),
   (F, "On the free side you can see what it would read, with an example. And you can still copy your own data into any AI chat by hand."),
   (P, "True, and that works. The difference is that the Coach does it for you, with every figure in place. A missing one is named, never guessed."),
   (F, "Tap Generate, and you get four parts: what went well, what drifted, a pattern worth knowing, and one thing to try this week. Each links to the chart behind it."),
   (P, "In this video the note is a labelled sample, because the demo makes no AI calls. It is a coach for people who do not have access to a human one, and it does not replace your clinician or dietitian.")])


# Ask Max (14 Dec 2026, Pete: the flagship needs the Ask Max information and a demo). Free: the round microphone, fixed phrases, own numbers, no AI. Premium: the same button, then the conversation in own words with follow-ups.
MAX_FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""


def _max_setup(h):
    h.page.evaluate(MAX_FAKE)
    h.page.evaluate("try{localStorage.setItem('mh_max_speak','0')}catch(e){}")   # the recording machine has no speech engine: Premium Max would flash 'could not speak' (found 15 Dec 2026)


def _max_say(h, t, w=3.2):
    h.tap('#mhMaxFab', 0.6); h.page.evaluate("t=>window.__say(t)", t); h.wait(w)


def _max_close(h): h.page.evaluate("typeof mhMaxClose==='function' && mhMaxClose()"); h.wait(0.6)


def _max_free(h):
    h.tap('#maintab-today', 1.0); h.wait(1.2)
    _max_say(h, 'open history', 3.2); _max_close(h)
    h.tap('#maintab-today', 1.0); _max_say(h, 'how is my protein average this week', 5.0); _max_close(h)


def _max_prem(h):
    h.tap('#maintab-today', 1.0); h.wait(1.2)
    _max_say(h, 'open history', 3.2); _max_close(h)
    h.tap('#maintab-today', 1.0); _max_say(h, 'why has my weight been flat this fortnight', 8.0)
    h.page.evaluate("var i=document.getElementById('mhMaxInput'); if(i){ i.value='and what is the one thing to change first'; mhMaxSubmit(); }"); h.wait(8.0)
    _max_close(h)


ASKMAX = dict(title='Ask Max: just say it', chapter='Ask Max', url=C[1]['URL'], setup=_max_setup, free=_max_free, prem=_max_prem, lines=[
   (F, "Now Ask Max. The round microphone sits at the bottom of every screen. Tap it and say what you want, with no typing, no AI and no cost."),
   (P, "Same button on my side. Say open history, and History opens at once, from wherever you are."),
   (F, "Ask how your protein is going, and Max answers from your own last seven logged days, set against your target. It says plainly when it cannot help, and shows what you can ask."),
   (P, "On Premium you can ask anything about your data, in your own words, and follow up. Why has my weight been flat? Max answers from your numbers and says what is missing."),
   (F, "Then ask the next question, and the one after. Each answer builds on the last, so you can narrow it down."),
   (P, "Premium Max can also read the answer aloud, in a voice you choose, and Hey Max listens hands-free. In this video the reply is a labelled sample, because the demo makes no AI calls.")])


EVERYONE = "MaxedHealth is for everyone. Whether you want to eat better, lose weight, build muscle, or manage a health condition, you choose what to track."
_OLD = [
 dict(title='For everyone', chapter='Start', url=C[1]['URL'], setup=C[1]['setup'], both=lambda h: h.wait(2.0), lines=[
   (F, EVERYONE), (P, "Same person, same day, same data. On the left, the free app. On the right, the same app with Premium switched on."),
   (F, "We will run eight real journeys through both, and say plainly where they match."), (P, "Free is good. Premium goes deeper. Let's see where.")]),
 chain_scene(1, '1. From a meal idea to your plate', ('s0', 's1'), [
   (F, "Journey one: from a meal idea to your plate. Plan my week lays out seven days from your own saved meals, inside your calorie, protein and carb targets."),
   (P, "Same on my side. Premium does not change this today, apart from a bigger daily allowance when you ask the AI for ideas.")], chapter='1. Idea to plate'),
 chain_scene(1, 'The list is counted once', ('s2', 's3', 's4'), [
   (F, "One tap puts the whole week's ingredients on your shopping list, sorted into aisles. In the shop, tick a whole aisle at a time."),
   (P, "And every food is counted once. However it got onto the list, it is never double booked.")]),
 chain_scene(1, 'Cupboards topped up, meals logged', ('s5', 's6', 's7'), [
   (F, "Shopping complete tops up your cupboards, and Trust my plan logs each meal for you."),
   (P, "All of that is free. Idea, list, shop, cupboard and plate."), (F, "Free is good.")]),
 chain_scene(2, '2. A shop receipt to complete nutrition', ('s0', 's1', 's2'), [
   (F, "Journey two: a shop receipt. Paste the text, tap Read it, and every line is matched to a food in your own library."),
   (P, "Add it to your cupboards in one go. Again, identical on both phones. Premium adds nothing here yet, and we would rather tell you.")],
   chapter='2. Receipt to nutrition', first=True),
 chain_scene(2, 'Fill everything: only what agrees, marked verify', ('s3', 's4', 's5'), [
   (F, "Foods arrive with gaps. Fill everything completes them from a matching public product, but only when its calories, protein and carbs agree with yours."),
   (P, "Every change is marked verify, with looks right or undo. Nothing you already had is overwritten, and a figure it cannot find stays blank, never guessed.")]),
 chain_scene(3, '3. Photograph your plate', ('s0', 's1', 's2'), [
   (F, "Journey three: a photo of your plate. Add a few words for what a photo cannot show, and the AI works out each food and amount for you to check."),
   (P, "Nothing is logged until you say so. Both phones can do this. Premium's bigger daily allowance simply means more photos a day. In this demo the AI reply is a stand-in sample.")],
   chapter='3. Photo to Trends', first=True),
 chain_scene(3, 'It is already in your Trends', ('s3', 's4'), [
   (F, "Log it, and today's totals update. Open Insights, Trends, and the same meal is already in your charts beside weight and sleep."),
   (P, "Nothing re-entered. That is the point of following one piece of information all the way through.")]),
 chain_scene(4, '4. Say what you ate', ('s0', 's1', 's2'), [
   (F, "Journey four: your voice. Tap the microphone and say what you ate. Each item is matched to your own food library, and nothing is logged until you say so."),
   (P, "Speech recognition is your phone's own, so it is free for everyone. In the video the microphone is a stand-in, because the recording machine has none.")],
   chapter='4. Voice to insight', first=True),
 chain_scene(4, 'And it is in your Statistics', ('s3', 's4'), [
   (F, "Open Insights, Statistics. Your top foods, averages and patterns already include that spoken meal."),
   (P, "Premium does not change this. Free is good.")]),
 chain_scene(5, '5. Watch, ring or scales to your day: the free way', ('s0', 's1', 's2', 's3', 's4'), [
   (F, "Journey five: your watch, ring or smart scales. Export from the device's own app, then Settings, Data, Sync wearable data, and tap Sync now. Everything merges into one history, and the same readings appear on Today, Move and Trends."),
   (P, "That is the free way, and it works. In this video the sync log is a stand-in, because the recording machine has no wearable exports. Premium does it differently.")],
   chapter='5. Watch to Today', first=True),
 pn('prem_sync', [(P, "On Premium it syncs by itself. When two devices disagree about the same measure, the app picks the more trustworthy one and tells you which."),
                  (F, "No button to press, and no export to remember. Here is how it works, drawn as a diagram rather than a recording.")],
    "Premium syncs your devices by itself", 'HOW IT WORKS',
    [('⌚', 'Your devices', 'Watch, ring, scales and phone each record their own numbers'), ('⚖️', 'The app compares', 'When two disagree, it picks the more trustworthy one for each measure'),
     ('💬', 'And says which', 'In plain words, so you can see why'), ('📅', 'Your day, complete', 'Steps, sleep and heart rate arrive without a button press')],
    foot='A diagram of how it works. Free users bring the same files in by hand.'),
 chain_scene(6, '6. Cook once, eat twice', ('s0', 's1', 's2', 's3', 's4'), [
   (F, "Journey six: cook once, eat twice. Log one serving of a three-serving recipe, and the app asks how many you cooked. The whole pot comes off your cupboards, and the other portions wait as leftovers."),
   (P, "Eat one later and nothing more comes off stock, because it was already counted. Freeze the rest and the clock stops. Free does this well, and so do I.")],
   chapter='6. Cook once, eat twice', first=True),
 chain_scene(7, '7. A week to a conversation', ('s0', 's1', 's2'), [
   (F, "Journey seven: a week of logging into a useful appointment. This week at a glance reads your last seven days in plain words, and Reports builds a summary from your own numbers."),
   (P, "Nothing is made up. Every line links to the chart behind it.")],
   chapter='7. A week to a conversation', first=True),
 chain_scene(7, 'You choose what is shared', ('s3', 's4'), [
   (F, "Then share it your way: choose who it is for, tick exactly what they see, and preview the link first. Nothing is shared unless you send it."),
   (P, "Sharing is free, and nothing is shared by default.")]),
 COACH,
 ASKMAX,
 chain_scene(8, '8. Safe in your pocket: the free way', ('s0', 's1', 's2', 's3', 's4'), [
   (F, "Journey eight: keeping your data safe. Share with another phone shows animated QR codes, free and with no internet. The other phone previews before anything is added. Backups are saved as files, and restore asks before it replaces anything."),
   (P, "That is everything free gives you, and it is a lot. Premium takes the effort out of it.")],
   chapter='8. Safe in your pocket', first=True),
 pn('prem_backup', [(P, "Premium makes the daily backup for you, on your phone, so there is nothing to remember. If you ever need it, restore from backup finds it."),
                    (F, "Free backs up by file whenever you choose, and that is fine too.")],
    "Premium backs up every day, for you", 'HOW IT WORKS',
    [('📱', 'On your phone', 'A copy of your data is saved automatically each day'), ('🗂️', 'Kept as dated backups', 'Restore from backup lists the ones on your phone'),
     ('❓', 'Asks before it replaces', 'You confirm every restore, so nothing is lost by accident'), ('🔁', 'Back to normal', 'Pick a day, restore, and carry on')],
    foot='A diagram of how it works.'),
 pn('prem_code', [(P, "Premium can send over the internet by code, to any phone or PC. It is end to end encrypted: the key comes from the second half of the code and is never sent."),
                  (F, "The locked copy waits ten minutes, and can be collected once. The other device sees a preview first, then adds it, with undo. Anyone can receive by code for free.")],
    "Send by code, end to end encrypted", 'HOW IT WORKS',
    [('🔢', 'A code', 'Two halves: one finds your locked copy, one unlocks it'), ('🔐', 'Locked on your phone', 'The key is never sent, so no one in the middle can read it'),
     ('⏱️', 'Waits ten minutes', 'Collected once, then it is gone'), ('👀', 'Preview, then add', 'The other device sees what is coming, and Undo is there')],
    foot='A diagram of how it works. Anyone can receive by code for free; sending over the internet is Premium.'),
 pn('prem_locked', [(P, "You can also lock a file with your own passphrase, and send it any way you like: email, a messaging app, a memory stick."),
                    (F, "Only someone with the passphrase can open it, and they can check it before anything changes.")],
    "A file locked with your own passphrase", 'HOW IT WORKS',
    [('📄', 'Your data', 'Choose what to include'), ('🔑', 'Your passphrase', 'Only you know it'), ('✉️', 'Send it any way', 'Email, messaging app, memory stick'), ('✅', 'Unlock and preview', 'Added only when they confirm')],
    foot='A diagram of how it works.'),
 pn('prem_family', [(P, "One licence key covers up to five devices, so the whole household can share it. The daily AI allowance is shared across them."),
                    (F, "Tap the question mark by the allowance to see the figures. It is a generous allowance because the cost is carried for you, and you can add your own AI key for more.")],
    "One key, up to five devices", 'HOW IT WORKS',
    [('🔑', 'One licence key', 'Same price however many devices'), ('📱', 'Up to five devices', 'Phones and PCs in one household'), ('🤖', 'A shared AI allowance', 'Bigger than the free starter allowance'), ('❓', 'See the figures', 'Tap the question mark by the allowance')],
    foot='The exact allowance is shown in the app itself.'),
 pn('prem_quiet', [(P, "A few more things work quietly in the background. A daily self-check of your data pipeline tells you in plain words if something stopped."),
                   (F, "Your routine compares this week with your own usual meal times, sleep and steps. Updates arrive by themselves, and there is real help when you need it.")],
    "Quietly working for you", 'HOW IT WORKS',
    [('✔️', 'Daily self-check', 'A plain-words result: all well, or what stopped'), ('📈', 'Your routine', 'This week against your own usual pattern'), ('⬆️', 'Updates arrive', 'Nothing to download by hand'), ('🙋', 'Real help', 'From a person, not just a guide')],
    foot='Shown as a diagram.'),
 pn('now_list', [(F, "That is what works today. Everything free, and on top of it, Premium: the Coach, syncing by itself, daily backups, send by code, locked files, a family licence and a bigger AI allowance."),
                 (P, "Now, what is coming, and what we are only exploring. Everything from here on is labelled, because none of it is built yet.")],
    "Working now", 'WORKING NOW',
    [('✅', 'Free', 'Logging, Plan my week, shopping, cupboards, Trends, reports, sharing'), ('⭐', 'Premium: the Coach', 'A plain-words note from everything you log'), ('⭐', 'Premium: syncing', 'By itself, with the most trustworthy device chosen'),
     ('⭐', 'Premium: keeping safe', 'Daily backup, send by code, locked files'), ('⭐', 'Premium: more', 'Family licence, bigger AI allowance, real help')], kind='now'),
 pn('soon', [(P, "Coming soon, and clearly a concept: the AI writes your week from your cupboards and targets, adjustable before you add it. An AI safety net offers the likely fix in one tap."),
             (F, "A one-page monthly report for your clinician is sent when you choose, and carer links expire when you decide.")],
    "Coming soon", 'CONCEPT: COMING SOON',
    [('🗓️', 'AI writes your week', 'Adjustable before you add it, with Undo'), ('🛟', 'A safety net', 'Catches odd values and offers the fix in one tap'), ('📄', 'Monthly report', 'One page for your clinician, sent when you choose')], kind='concept',
    foot='Concept: not built yet. Shown to explain the idea.'),
 pn('explore', [(F, "And one idea we are only investigating, with no promise attached: keeping your devices in step. Change something on a laptop, and your phone and tablet follow."),
                (P, "Local first, with no cloud in the middle. A device that is switched off queues the change and catches up when it returns.")],
    "Keep in step", 'CONCEPT: UNDER INVESTIGATION',
    [('💻', 'Change it on one device', 'A laptop, a phone or a tablet'), ('🔁', 'The others follow', 'Directly between your devices, no cloud in the middle'), ('📴', 'Switched off? It catches up', 'Changes queue until the device is back')], kind='concept',
    foot='Concept: a direction, not a promise. Which phones it works on is still open.'),
 pn('price', [(P, "Premium will be priced competitively. Most paid food trackers charge around forty to sixty pounds a year, roughly fifty-two to seventy-eight dollars, approximate, converted in December 2026."),
              (F, "Free stays free. If Premium sounds useful, register your interest using the link in the description. Sample data shown. Not medical advice.")],
    "Free is good. Premium goes deeper.", 'PRICE',
    [('✅', 'Free', 'Stays free, and does the job'), ('⭐', 'Premium', 'Will be priced competitively'), ('💷', 'Most paid food trackers', 'Around £40 to £60 a year ($52 to $78). Approximate, converted December 2026'), ('📩', 'Register your interest', 'Link in the description')], kind='now',
    foot='Sample data shown. Not medical advice.'),
]
# ---- v2 (15 Dec 2026, Pete: Premium first, as long as it needs to be) ----
def _t(title):
    for sc in _OLD:
        if sc['title'] == title: return sc
    raise KeyError(title)


START2 = dict(title='For everyone', chapter='Start', url=C[1]['URL'], setup=C[1]['setup'], both=lambda h: h.wait(2.0), lines=[
   (F, EVERYONE), (P, "Same person, same day, same data. On the right, the app with Premium switched on. On the left, the free app."),
   (F, "We start with what Premium adds, because that is the question. Then we will show how much the free app already does."),
   (P, "Free is good. Premium goes deeper. Let's see how.")])

ASKMAX2 = dict(ASKMAX, title='Premium starts with Max', chapter='Max: a conversation', lines=[
   (P, "Premium starts with Max. The round microphone is on every screen, and on Premium, Max holds a real conversation. Ask in your own words, why has my weight been flat this fortnight, and it answers from your numbers, and says what is missing."),
   (F, "Free has Max too, with a shorter vocabulary. Say a phrase like open history, or how is my protein, and it answers from your own last seven days. No AI, and no cost."),
   (P, "Then you follow up. What is the one thing to change first? Each answer builds on the last, so you can narrow it down."),
   (F, "On free, Max says plainly when it cannot help, and shows you what you can ask."),
   (P, "Premium Max can also read the answer aloud in a voice you choose, and Hey Max listens hands-free."),
   (F, "Premium Max is in preview, because Premium is opening soon. In this video the reply is a labelled sample, because the demo makes no AI calls.")])

ONEDOOR = pn('prem_onedoor', [
   (P, "Max is also one place to ask. On Premium, tiles hand their question to Max: Explain on a Statistics tile, what moves what, compare two periods, timing advice, and the Coach note. Max opens with what that screen was showing, and you can keep asking."),
   (F, "On free, the same tiles still answer, right inside the tile. Nothing is taken away. You just do not get the conversation.")],
   "One door: ask from any tile", 'HOW IT WORKS',
   [('📊', 'Ask from any tile', 'Explain, what moves what, compare, timing advice, the Coach'), ('🎙️', 'Max opens with the screen as context', 'Your figures, plus what the tile was showing'),
    ('💬', 'Keep asking', 'Follow-ups carry the whole conversation'), ('🆓', 'Free: the answer stays inside the tile', 'Nothing is taken away')],
   foot='A diagram of how it works. Premium Max is in preview.')

REPORTS2 = pn('prem_reports', [
   (P, "Reports go further with Max. Ask a question about your report, and it opens in Max with your history, so you can follow up."),
   (F, "Saved reports are free. Build one once, for your clinic or your coach, add a short written summary at the top, tap Generate now, and get a reminder when the next one is due.")],
   "Reports: build once, talk it through", 'HOW IT WORKS',
   [('🗂️', 'Build a saved report once', 'Choose the measures and who it is for'), ('📝', 'Add a written summary', 'From your logged figures only. Nothing is estimated'),
    ('📄', 'Generate now', 'A PDF and a CSV, any time'), ('🔔', 'A reminder when it is due', 'Free. You choose the day'), ('💬', 'Premium: talk it through with Max', 'Ask a question, then follow up')],
   foot='A diagram of how it works. Premium Max is in preview.')

ALLOW = pn('prem_allow', [
   (P, "Premium also means more room. A bigger daily AI allowance, shared by up to five devices on one key, and more spoken answers a day."),
   (F, "And you can always see what is left. The Your allowances card in AI Provider shows your AI answers and spoken answers left today, and why they are free: they are paid for by the person who built it, not by ads or your data.")],
   "More room, and you can see it", 'HOW IT WORKS',
   [('🤖', 'A bigger AI allowance', 'Shared by up to five devices on one key'), ('🔊', 'More spoken answers a day', 'Max reading aloud'), ('👀', 'Your allowances card', 'Settings, AI Provider: what is left today'), ('🔑', 'Or use your own AI key', 'Add more yourself')],
   foot='The figures are shown live in the app itself.')

BRIDGE = dict(title='Free already does a lot', chapter='Free: eight real journeys', url=C[1]['URL'], setup=C[1]['setup'], both=lambda h: (h.wait(1.0), h.page.evaluate("document.getElementById('toast')?.classList.remove('show')"), h.wait(1.0)), lines=[
   (F, "That is what Premium adds. And the free app already does a great deal. Here are eight real journeys, same person, both phones."),
   (P, "We will say plainly where they match.")])


def _swap(title, role, old_start, new_text):
    sc = _t(title)
    sc['lines'] = [(r, new_text) if (r == role and t.startswith(old_start)) else (r, t) for r, t in sc['lines']]


_swap('5. Watch, ring or scales to your day: the free way', P, "That is the free way", "That is the free way, and it works. In this video the sync log is a stand-in, because the recording machine has no wearable exports. Premium syncs by itself, as you saw earlier.")
_swap('8. Safe in your pocket: the free way', P, "That is everything free gives you", "That is everything free gives you, and it is a lot.")

NOW2 = pn('now_list', [
   (F, "That is what works today. Everything free, and on top of it, Premium: Max in conversation, one door for your questions, the Coach, syncing by itself, daily backups, send by code, locked files, a family licence and a bigger AI allowance."),
   (P, "Now, what is coming, and what we are only exploring. Everything from here on is labelled, because none of it is built yet.")],
   "Working now", 'WORKING NOW',
   [('✅', 'Free', 'Logging, Plan my week, shopping, cupboards, Trends, saved reports, sharing, Max by phrase'), ('⭐', 'Premium: Max in conversation', 'Follow-ups, read aloud, Hey Max. In preview'), ('⭐', 'Premium: one door and the Coach', 'Ask from any tile; a plain-words note'),
    ('⭐', 'Premium: syncing and keeping safe', 'By itself; daily backup, send by code, locked files'), ('⭐', 'Premium: more room', 'Family licence, bigger AI allowance, real help')], kind='now')

_J = [_t(x['title']) if isinstance(x, dict) else x for x in []]
SCENES = [START2, ASKMAX2, ONEDOOR, COACH,
          _t('Premium syncs your devices by itself'), _t('Premium backs up every day, for you'), _t('Send by code, end to end encrypted'), _t('A file locked with your own passphrase'),
          REPORTS2, ALLOW, _t('Quietly working for you'), BRIDGE]
SCENES += [sc for sc in _OLD if sc['title'][:2] in ('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.') or sc['title'] in ('The list is counted once', 'Cupboards topped up, meals logged', 'Fill everything: only what agrees, marked verify', 'It is already in your Trends', 'And it is in your Statistics', 'You choose what is shared')]
SCENES += [NOW2, _t('Coming soon'), _t('Keep in step'), _t('Free is good. Premium goes deeper.')]

if __name__ == '__main__':
    if LINES_ONLY:
        import json; json.dump([[r, t] for sc in SCENES for r, t in sc['lines']], open(os.path.join(HERE, 'flagship_duo_lines.json'), 'w'), indent=1, ensure_ascii=False); print(sum(len(sc['lines']) for sc in SCENES), 'lines written')
    else: run_duo('flagship_duo', SCENES, C[1]['URL'])
