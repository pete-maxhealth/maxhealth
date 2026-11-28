"""Clip (batch E, 28 Nov 2026): Make it yours: text size, four looks, icon packs, light and dark, accent colour. Raj demo persona (sample data only). Taps only.
Output /home/claude/voice/clip/out_make_it_yours/c_make_it_yours.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Make it yours. In Settings, open the Customise tab. Start with text size, normal, large, or larger, so it is easy to read.",
 "Then pick a look. Classic, Vital, Pulse, or Forge. Each one changes the whole feel of the app, with the same features underneath.",
 "Choose an icon pack, from outline to neon to mono, and switch between light, dark, auto, or a sunny day theme for bright light.",
 "Finish with an accent colour, and everything picks it up. Hide what you do not use, and move the rest where you like, on every screen. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-settings', 1.0); h.tap('#settingstab-customise', 1.5)
    h.tap('#tsBtn-1\\.1', 1.4); h.tap('#tsBtn-1\\.2', 1.4); h.tap('#tsBtn-1\\.0', 1.2)
def s1(h):
    h.tap('#vt-vital', 2.2); h.tap('#vt-pulse', 2.2); h.tap('#vt-forge', 2.2); h.tap('#vt-none', 1.5)
def s2(h):
    h.tap('#ip-outline', 1.6); h.tap('#ip-neon', 1.6); h.tap('#ip-classic', 1.0)
    h.tap('#swatch-light', 2.0); h.tap('#swatch-sun', 2.0); h.tap('#swatch-midnight', 1.5)
def s3(h):
    h.tap('[onclick*="applyCustomAccent(\'#f87171\')"]', 2.0); h.tap('[onclick*="applyCustomAccent(\'#38bdf8\')"]', 2.0); h.tap('[onclick*="applyCustomAccent(\'#a78bfa\')"]', 2.0)
    h.tap('#maintab-today', 2.5)
run_clip('make_it_yours', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=raj')
