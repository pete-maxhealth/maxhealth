"""Clip (4 Dec 2026): Language packs - switch the whole app to another language, English always one tap away. Doris demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_language_packs/c_language_packs.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from _settings_group import go
LINES = [
 "MaxedHealth speaks more than English. Search for language, and the Language card lists the languages built in, each with its flag.",
 "Tap one, Spanish for example, and the whole app switches over. Menus, cards and messages all follow, and your demo carries straight on.",
 "Anything not translated yet simply stays in English, and English is always one tap away in the same place. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 1.0); go(h, 'set-language', 'language', dwell=3.0); h.wait(2.0)
def s1(h): h.tap('#mhLangSel button:has-text("Español")', 1.0); h.wait(5.0); h.tap('#maintab-today', 1.0); h.wait(5.0)
def s2(h): h.tap('#maintab-settings', 1.0); h.wait(2.5); h.tap('#mhLangSel button:has-text("English")', 1.0); h.wait(3.5)
if __name__ == '__main__':
    run_clip('language_packs', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=doris')
