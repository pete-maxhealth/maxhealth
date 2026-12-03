"""Clip (overnight batch, 3 Dec 2026): Settings for your records - Lab results, Report profiles, Settings change log, Missing data and coverage, Wearable history. Tom demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_settings_records/c_settings_records.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from _settings_group import go
LINES = [
 "Some settings look after your records. Search finds each one, and takes you straight there. Start with Lab results, where your blood tests live, so you can see them next to everything else.",
 "Report profiles are saved sets of what to share, for a clinician or a coach. Set one up once, and use it again whenever a report is due.",
 "The Settings change log remembers what you changed, and when, so nothing shifts without a trace.",
 "Missing data and coverage shows how much history you have, and where the gaps are, so you know what to trust.",
 "And Wearable history keeps the steps, sleep, heart rate and weight your devices brought in. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 1.0); go(h, 'set-labresults', 'lab')
def s1(h): go(h, 'set-reportprofiles', 'report prof')
def s2(h): go(h, 'set-changelog', 'change log')
def s3(h): go(h, 'imp-gaps', 'missing data')
def s4(h): go(h, 'imp-combined', 'wearable hist')
if __name__ == '__main__':
    run_clip('settings_records', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=tom')
