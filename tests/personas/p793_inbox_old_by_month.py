"""p793 (19 Dec 2026): inbox/old is filed into YYYY-MM folders (no loose pile), nothing younger than the retention window is deleted, items older than it are, empty month folders go, manual_entry.json stays put, and the app's sync-age indicator still finds a Health Connect export inside a month folder."""
import sys, os, json, time, tempfile, shutil, urllib.request; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
sys.path.insert(0, root_dir)
import update_health as uh
NOW = time.time(); DAY = 86400
def mk(path, age_days, content='x'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if path.endswith('/'): os.makedirs(path, exist_ok=True); path = path.rstrip('/')
    else: open(path, 'w').write(content)
    t = NOW - age_days * DAY; os.utime(path, (t, t))
tmp = tempfile.mkdtemp(prefix='mh_inbox_'); inbox = os.path.join(tmp, 'inbox'); old = os.path.join(inbox, 'old')
mk(f'{old}/keep_160.zip', 160); mk(f'{old}/gone_200.zip', 200); mk(f'{old}/health_connect_export_1.json', 3)
mk(f'{old}/HEALTH_DATA_x/', 100); mk(f'{old}/HEALTH_DATA_x/inner.txt', 100)
os.utime(f'{old}/HEALTH_DATA_x', (NOW - 100 * DAY,) * 2)
mk(f'{old}/2020-01/ancient.zip', 400)           # a month folder whose only item is past retention
mk(f'{inbox}/new_today.json', 0); mk(f'{inbox}/manual_entry.json', 0)
uh.INBOX = inbox; uh.archive_inbox()
loose = [n for n in os.listdir(old) if not (len(n) == 7 and n[4] == '-' and os.path.isdir(os.path.join(old, n)))]
if loose: f.add('BUG', f'loose items left in inbox/old: {loose[:3]}')
def find(name):
    for dp, dn, fn in os.walk(old):
        if name in fn or name in dn: return dp
    return None
if not find('keep_160.zip'): f.add('BUG', 'a 160-day-old export was deleted (window is 180)')
if find('gone_200.zip'): f.add('BUG', 'a 200-day-old export was not trimmed')
if find('ancient.zip'): f.add('BUG', 'a 400-day-old export inside a month folder was not trimmed')
if os.path.exists(f'{old}/2020-01'): f.add('BUG', 'an empty month folder was left behind')
if not find('HEALTH_DATA_x') or not os.path.exists(os.path.join(find('HEALTH_DATA_x'), 'HEALTH_DATA_x', 'inner.txt')): f.add('BUG', 'an export folder was not kept whole')
if not find('new_today.json') or os.path.exists(f'{inbox}/new_today.json'): f.add('BUG', 'the freshly processed file was not archived')
if not os.path.exists(f'{inbox}/manual_entry.json'): f.add('BUG', 'manual_entry.json was archived (must stay in place)')
mk_dir = find('keep_160.zip')
if os.path.basename(mk_dir) != time.strftime('%Y-%m', time.localtime(NOW - 160 * DAY)): f.add('BUG', f'160-day item filed in wrong month: {mk_dir}')
shutil.rmtree(tmp, ignore_errors=True)
with fresh_server() as root:
    d = os.path.join(root, 'data', 'inbox', 'old', time.strftime('%Y-%m')); os.makedirs(d)
    open(f'{d}/health_connect_export_9.json', 'w').write('{}')
    r = json.load(urllib.request.urlopen('http://localhost:5757/sync-status'))
    if r.get('age_minutes') is None: f.add('BUG', f'sync-status cannot see an export filed in a month folder: {r}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
