"""Clip (overnight batch, 3 Dec 2026): Move deep dive - What if, Exercise over time, Your Journey. Alex demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_move_insights/c_move_insights.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Before you commit to a workout, ask What if. Pick walking, type forty minutes, and see what it would earn. Change the effort from easy to hard, and the number moves. Nothing is saved until you tap Log it.",
 "Exercise over time turns your sessions into a picture. Choose the date range along the top, a week, a month, or longer, and see your minutes and effort build up.",
 "Your Journey puts your whole weight history in one chart, set against your carb target, with treatment markers along the way. Tap any point to see that day.",
 "Every one of these cards can be hidden, or moved up and down, so Move shows what matters to you. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-today', 0.8); h.tap('#todaytab-move', 1.2)
    h.smooth('#whatIf', 'start'); h.wait(1.0)
    h.tap('#whatIf input >> nth=0', 0.4); h.page.keyboard.type('40', delay=300); h.wait(1.2)
    h.tap('#whatIf >> text=Easy', 1.4); h.tap('#whatIf >> text=Hard', 2.0)
def s1(h):
    h.smooth('#moveExerciseCard', 'start'); h.wait(2.0)
    pills = h.page.locator('#moveRange-exercise >> text=/^(1M|3M|6M|1Y|All|30d|90d)/')
    try:
        n = pills.count()
        for i in range(min(n, 3)):
            pills.nth(i).click(); h.wait(1.8)
    except Exception: pass
    h.wait(1.5)
def s2(h):
    h.smooth('#moveJourneyCard', 'start'); h.wait(3.0)
    h.page.evaluate("document.getElementById('moveJourneyCard').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s3(h):
    h.smooth('#moveExerciseCard', 'start'); h.wait(3.0)
if __name__ == '__main__':
    run_clip('move_insights', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex')
    sheet('move_insights', [3, 10, 20, 28, 34, 38])
