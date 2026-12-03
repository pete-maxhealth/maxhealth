"""Clip (overnight batch, 3 Dec 2026): Settings for looking after the app - Notifications, Idle timeout, Organisation branding, Keep it running, Screen check, Redo setup wizard. Tom demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_settings_setup/c_settings_setup.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from _settings_group import go
LINES = [
 "A few settings keep the app running the way you like. Notifications are your reminders. Choose which ones you want, and when.",
 "Idle timeout pauses the app after a while of doing nothing, which saves your battery.",
 "Organisation branding is for coaches and clinics. Add a name and logo, and your reports carry them.",
 "Keep it running explains how to stop your phone closing the app in the background, so your data keeps arriving.",
 "Screen check is for when something looks cut off. It tests your screen, and tells you what to change.",
 "And if you want a fresh start, Redo setup wizard walks you through the questions again. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 1.0); go(h, 'set-notifications', 'notif')
def s1(h): go(h, 'set-idletimeout', 'idle')
def s2(h): go(h, 'set-orgbrand', 'branding')
def s3(h): go(h, 'set-about', 'keep running')
def s4(h): go(h, 'set-healthcheck', 'screen check')
def s5(h): go(h, 'set-setup', 'redo setup', 3.0)
if __name__ == '__main__':
    run_clip('settings_setup', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=tom')
