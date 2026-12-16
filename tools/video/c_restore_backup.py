"""Clip (4 Dec 2026): Back up and restore - make a backup, then bring it back. Tom demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_restore_backup/c_restore_backup.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
from _settings_group import go
LINES = [
 "Your data lives on your phone, so it is worth keeping a copy. Search for backup, and you land in Data, where files move out and come back in.",
 "Choose what to send or save as files, or share with another phone, and keep a copy somewhere safe. The app also saves one for you each day.",
 "When you need it, Restore from backup is its own card, kept apart from the everyday export so nothing is replaced by accident.",
 "Check the daily backups, or choose a backup file from your phone. You are asked to confirm before anything is replaced. Sample data shown. Not medical advice.",
]
def s0(h): h.tap('#maintab-settings', 1.0); go(h, 'set-databackup', 'backup')
def s1(h): h.wait(4.5)
def s2(h): go(h, 'imp-restore', 'restore from', dwell=3.0)
def s3(h): h.smooth('#restoreBackupList', 'center'); h.wait(1.5); h.tap('text=Check the daily backups', 1.5); h.wait(3.0)
if __name__ == '__main__':
    run_clip('restore_backup', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=tom')
