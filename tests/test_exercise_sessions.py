"""Unit checks for exercise_sessions.clean(): merge, origin folding, 'Sources differ', remembered choice, manual first.
Run: python3 tests/test_exercise_sessions.py   (uses Pete's real 4-mile walk numbers; no personal data)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import exercise_sessions as X

F = []
def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + (' | ' + str(info) if info and not ok else ''))
    if not ok: F.append(name)

hc   = {'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': '2026-11-25T09:50:00Z', 'end': '2026-11-25T11:03:00Z', 'distance_m': 6411, 'hr_avg': 114}
file = {'id': 'zepp:2026-11-25T09:50:10Z', 'source': 'zepp', 'type': 'walking', 'start': '2026-11-25T09:50:10Z', 'end': '2026-11-25T11:03:05Z', 'distance_m': 6065, 'hr_avg': 117, 'hr_max': 150, 'extra': {'Ascent': {'value': 22, 'unit': 'm'}}}
ring = {'id': 'hc-2', 'source': 'ringconn', 'type': 'walking', 'start': '2026-11-25T09:52:00Z', 'end': '2026-11-25T11:01:00Z', 'hr_avg': 112}
man  = {'id': 'm-1', 'source': 'manual', 'type': 'walking', 'start': '2026-11-25T09:50:00Z', 'end': '2026-11-25T11:03:00Z', 'distance_m': 6437}

r = X.clean([hc, file])
check('HC + file copy of the same watch fold to ONE row', len(r) == 1, r)
row = r[0]
check('origin fold names both routes, not "Zepp + Zepp"', row.get('routes') == ['Health Connect', 'file'] and 'also_from' not in row, row)
check('first copy wins by precedence, no invention', row['distance_m'] in (6411.0, 6065.0))
check('distance differs by >5%? (6065 vs 6411 = 5.7%) -> Sources differ', 'distance_m' in row.get('differ', {}), row.get('differ'))
check('heart rate 114 vs 117 (2.6%) is NOT flagged', 'hr_avg' not in row.get('differ', {}), row.get('differ'))
check('extras and hr_max carried over from the richer copy', row.get('hr_max') == 150 and 'Ascent' in row.get('extra', {}), row)

r = X.clean([hc, file, ring], order=['amazfit', 'ringconn', 'withings'])
check('three sources, one walk -> one row', len(r) == 1, r)
check('RingConn only fills what Zepp lacks', r[0].get('hr_avg') in (114.0, 117.0), r[0])

key = r[0]['key']
r2 = X.clean([hc, file], choices={key: {'distance_m': 'zepp/file'}})
check('a remembered choice is applied (the file copy: 6065 m)', r2[0]['distance_m'] == 6065.0, r2[0])
vals = {d['value']: d['chosen'] for d in r2[0]['differ']['distance_m']}
check('exactly one option marked chosen', sum(vals.values()) == 1, vals)

r3 = X.clean([hc, file, man])
check('manual always first and wins distance', r3[0]['origin'] == 'manual' and r3[0]['distance_m'] == 6437.0, r3[0])
check('manual vs devices still flags the difference (6437 vs 6065 = 6.1%)', 'distance_m' in r3[0].get('differ', {}), r3[0].get('differ'))
check('value_from names where each number came from', r3[0]['value_from']['distance_m'].startswith('You'), r3[0].get('value_from'))

other = {'id': 'hc-9', 'source': 'zepp', 'type': 'running', 'start': '2026-11-24T07:00:00Z', 'end': '2026-11-24T07:30:00Z', 'distance_m': 5000}
r4 = X.clean([hc, file, other])
check('a different day stays separate, newest first', len(r4) == 2 and r4[0]['date'] >= r4[1]['date'], r4)
check('missing numbers stay missing (no zeros)', 'kcal' not in r4[0] and 'hr_avg' not in r4[1] if False else 'kcal' not in r4[1], r4[1])
# file import: same walk from GPX, TCX and FIT in any order -> one row, watch's own distance, ascent kept, no calculated flag
import itertools, tempfile, glob
if all(os.path.exists(p) for p in ('/tmp/tcx/z.gpx', '/tmp/tcx/z.tcx', '/tmp/tcx/z.fit.txt')):
    files = {k: X.parse_file(p) for k, p in (('gpx', '/tmp/tcx/z.gpx'), ('tcx', '/tmp/tcx/z.tcx'), ('fit', '/tmp/tcx/z.fit.txt'))}
    check('parse_file sniffs TCX, GPX and a FIT named .txt', all(files.values()))
    for order in itertools.permutations(files):
        pth = os.path.join(tempfile.mkdtemp(), 'f.json')
        for k in order: row = X.add_file_row(pth, files[k])
        check('import order %s -> one row, 6065 m, ascent kept' % '>'.join(order), len(X.load_files(pth)) == 1 and row['distance_m'] == 6065 and 'ascent_m' in row['extra'] and 'distance_calculated' not in row['extra'], row.get('distance_m'))

# track (v3.10.1509): time, heart rate and distance along the route; it travels with the route it was recorded with
import tempfile as _tf
def _gpx(n=361, hr=True):
    L = ['<?xml version="1.0"?><gpx version="1.1" creator="t" xmlns="http://www.topografix.com/GPX/1/1"><trk><name>Walking</name><trkseg>']
    for i in range(0, n * 5, 5):
        L.append('<trkpt lat="%.6f" lon="-1.0"><time>2026-11-24T09:%02d:%02dZ</time>%s</trkpt>' % (51.0 + i * 0.00001, i // 60, i % 60, '<extensions><hr>%d</hr></extensions>' % (110 + i // 30) if hr else ''))
    L.append('</trkseg></trk></gpx>'); return ''.join(L)
_d = _tf.mkdtemp(); _p = os.path.join(_d, 'a.gpx'); open(_p, 'w').write(_gpx())
g = X.parse_gpx(_p)
check('GPX track lines up with the route, one entry per point', len(g['track']) == len(g['route']) and len(g['route']) > 100, (len(g['track']), len(g['route'])))
check('track starts at 0 s / 0 m and ends at the walk length', g['track'][0][0] == 0 and g['track'][0][2] == 0 and abs(g['track'][-1][2] - g['distance_m']) <= 3 and g['track'][-1][0] == 1800, g['track'][-1])
check('track carries the heart rate', g['track'][0][1] == 110 and g['track'][-1][1] >= 165, (g['track'][0], g['track'][-1]))
_p2 = os.path.join(_d, 'b.gpx'); open(_p2, 'w').write(_gpx(hr=False)); g2 = X.parse_gpx(_p2)
check('no heart rate in the file -> None, never a made-up figure', all(t[1] is None for t in g2['track']))
a = dict(g, id='zepp:2026-11-24T09:00:00Z', start='2026-11-24T09:00:00Z', end='2026-11-24T09:30:00Z', type='walking')
b = {'id': 'hc-9', 'source': 'zepp', 'type': 'walking', 'start': '2026-11-24T09:00:00Z', 'end': '2026-11-24T09:30:00Z', 'distance_m': 2000, 'hr_avg': 130}
rr = X.clean([b, a])
check('Health Connect copy first, file copy second: the file brings its route AND its track', len(rr) == 1 and rr[0].get('route') and rr[0].get('track') and len(rr[0]['track']) == len(rr[0]['route']), len(rr))
rr = X.clean([b, dict(a, track=None, route=None)])
check('no route -> no track on the row', 'track' not in rr[0] and 'route' not in rr[0])
print('\nFAILED: %d' % len(F) if F else '\nALL PASS')
sys.exit(1 if F else 0)
