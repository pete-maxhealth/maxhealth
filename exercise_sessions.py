"""exercise_sessions.py (25 Nov 2026) - sessions the launcher reads from Health Connect (RingConn, Zepp, Withings...).

The launcher merges them by record id into data/exercise_sessions.json. This module turns that raw list into what the app shows:
  * one clean row per real session: two apps that recorded the same walk (time overlap of at least half of the shorter one)
    become ONE row from the preferred source, with the others named in `also_from`;
  * `type` is a readable label ('Strength training'), `title` is the app's own title when it has one;
  * values nobody recorded stay missing (no zero placeholders).
Pure functions, no I/O except load(): easy to test. Read-only: the app never edits or deletes these rows.
"""
import json, os
from datetime import datetime, timezone

SOURCE_RANK = {'zepp': 0, 'ringconn': 1, 'withings': 2}   # Pete: Zepp for sessions (route, distance), as for activity
SOURCE_LABEL = {'zepp': 'Zepp', 'ringconn': 'RingConn', 'withings': 'Withings'}


def _t(s):
    try:
        return datetime.fromisoformat(str(s).replace('Z', '+00:00')).astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None


def label(t):
    t = (t or 'other_workout').replace('_', ' ').strip()
    return (t[:1].upper() + t[1:]) if t else 'Workout'


def source_label(s):
    return SOURCE_LABEL.get(s, (s or 'Unknown').split('.')[-1].title())


def _overlap_fraction(a, b):
    (s1, e1), (s2, e2) = a, b
    inter = (min(e1, e2) - max(s1, s2)).total_seconds()
    short = min((e1 - s1).total_seconds(), (e2 - s2).total_seconds())
    return inter / short if short > 0 and inter > 0 else 0.0


PIPELINE_KEY = {'zepp': 'amazfit'}   # launcher/Health Connect names -> update_health.py source keys


def _rank_from(order):
    """Rank map from a Device Precedence list (e.g. ['manual','amazfit','withings']); unknown sources go last."""
    order = [o for o in (order or []) if o != 'manual']
    return lambda src: (order.index(PIPELINE_KEY.get(src, src)) if PIPELINE_KEY.get(src, src) in order else 99)


DIFFER_FIELDS = ('distance_m', 'hr_avg', 'kcal')   # numbers the sources can disagree on
DIFFER_PCT = 0.05                                   # more than 5% apart = "Sources differ"


def origin_of(r):
    """Where a raw row came from: manual (typed in the app), file (TCX/FIT/GPX import) or hc (Health Connect)."""
    if r.get('origin') in ('manual', 'file', 'hc'): return r['origin']
    if r.get('source') == 'manual': return 'manual'
    return 'file' if str(r.get('id') or '').startswith(('zepp:', 'file:')) else 'hc'


def session_key(start):
    """Stable key for remembered choices: the earliest start among the copies, to the 10 minute (survives a change of precedence)."""
    return start.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:') + '%02d' % (start.minute // 10 * 10)


ORIGIN_LABEL = {'hc': 'Health Connect', 'file': 'file', 'manual': 'typed in'}


def chan(m):
    """One copy of a session = its source plus the route it arrived by, e.g. 'zepp/hc' and 'zepp/file'."""
    return m['source'] + '/' + m['origin']


def chan_label(c):
    src, _, org = c.partition('/')
    return 'You (typed in)' if org == 'manual' else '%s (%s)' % (source_label(src), ORIGIN_LABEL.get(org, org))


def _val(r, f):
    v = r.get(f)
    return float(v) if isinstance(v, (int, float)) and v > 0 else None


def clean(raw, order=None, choices=None):
    """Raw rows (Health Connect, imported files, manual) -> app rows, newest first.

    Rules (Pete, 25 Nov 2026):
      * manual always comes first; then the person's Device Precedence for Workouts;
      * the same session seen twice (time overlap >= half the shorter one) folds into ONE row when it came from a
        different source OR a different route (a Health Connect copy and a file copy of the same watch fold together);
      * per number the first source that has it wins (fill the gaps), but if two sources are more than 5% apart the row
        carries `differ` = {field: [{source, value, chosen}]} so the app can show "Sources differ" and let the person
        choose; `choices` = {session_id: {field: source}} are the remembered choices;
      * nothing is invented: a number nobody recorded stays missing.
    """
    choices = choices or {}
    rows = []
    for r in raw if isinstance(raw, list) else []:
        if not isinstance(r, dict): continue
        s, e = _t(r.get('start')), _t(r.get('end'))
        if not s or not e or e <= s: continue
        rows.append({'id': str(r.get('id') or ''), 'source': r.get('source') or '', 'origin': origin_of(r), 'start': s, 'end': e, 'raw': r})
    if order:
        base = _rank_from(order)
    else:
        base = lambda src: SOURCE_RANK.get(src, 9)
    rank = lambda x: (-1 if x['origin'] == 'manual' else base(x['source']))
    rows.sort(key=lambda x: (rank(x), x['start']))
    kept = []
    for x in rows:
        for k in kept:
            if _overlap_fraction((x['start'], x['end']), (k['start'], k['end'])) >= 0.5 and (x['source'] != k['source'] or x['origin'] != k['origin']):
                k['members'].append(x)
                break
        else:
            x['members'] = [x]; kept.append(x)
    out = []
    for k in kept:
        members = k['members']                       # best-ranked first
        r = dict(k['raw'])
        if not r.get('route'): r.pop('track', None)          # a track belongs to the route it was recorded with
        for f in ('title', 'hr_max', 'route', 'extra'):
            if not r.get(f):
                for m in members[1:]:
                    if m['raw'].get(f):
                        r[f] = m['raw'][f]
                        if f == 'route' and m['raw'].get('track'): r['track'] = m['raw']['track']
                        break
        differ, chosen_src = {}, {}
        sid = k['id']
        skey = session_key(min(m['start'] for m in members))
        for f in DIFFER_FIELDS:
            have = [(chan(m), _val(m['raw'], f)) for m in members if _val(m['raw'], f) is not None]
            if not have: continue
            pick = have[0]
            want = (choices.get(skey) or choices.get(sid) or {}).get(f)
            if want:
                for h in have:
                    if h[0] == want: pick = h; break
            r[f] = pick[1]; chosen_src[f] = pick[0]
            lo, hi = min(v for _, v in have), max(v for _, v in have)
            if len(have) > 1 and lo > 0 and (hi - lo) / lo > DIFFER_PCT:
                differ[f] = [{'source': chan_label(sn), 'channel': sn, 'value': round(v, 1), 'chosen': sn == pick[0]} for sn, v in have]
        row = {'id': sid, 'key': skey, 'origin': k['origin'], 'date': r.get('date') or k['start'].astimezone().date().isoformat(), 'start': r.get('start'), 'end': r.get('end'),
               'type': label(r.get('type')), 'source': source_label(k['source']),
               'duration_min': int(r.get('duration_min') or round((k['end'] - k['start']).total_seconds() / 60))}
        # Pete, 27 Nov 2026: when a typed session and a device session are the same workout, the device's heart rate / track decides
        # the start and end (typed numbers stay as they were; this is times only). Among devices the one with a track, then heart rate,
        # then the best Device Precedence rank supplies the times.
        devs = [m for m in members if m['origin'] != 'manual']
        if devs and k['origin'] == 'manual':
            tm = sorted(devs, key=lambda m: (0 if m['raw'].get('route') or m['raw'].get('track') else 1, 0 if _val(m['raw'], 'hr_avg') else 1, rank(m)))[0]
            row['start'], row['end'] = tm['raw'].get('start'), tm['raw'].get('end')
            row['date'] = tm['start'].astimezone().date().isoformat()
            row['duration_min'] = int(tm['raw'].get('duration_min') or round((tm['end'] - tm['start']).total_seconds() / 60))
            row['times_from'] = source_label(tm['source'])
            row['_s'], row['_e'] = tm['start'], tm['end']
        if r.get('title') and str(r['title']).strip().lower() != row['type'].lower(): row['title'] = str(r['title']).strip()
        for f in DIFFER_FIELDS + ('hr_max',):
            if isinstance(r.get(f), (int, float)) and r[f] > 0: row[f] = round(r[f], 1)
        for f in ('route', 'track', 'extra', 'effort'):
            if r.get(f): row[f] = r[f]
        if len(members) > 1:
            others = sorted({source_label(m['source']) for m in members[1:]} - {row['source']})
            if others: row['also_from'] = others
            row['routes'] = sorted({ORIGIN_LABEL.get(m['origin'], m['origin']) for m in members})   # e.g. ['Health Connect', 'file']
        if differ: row['differ'] = differ
        if chosen_src: row['value_from'] = {f: chan_label(sn) for f, sn in chosen_src.items()}
        out.append(row)
    # No two sessions may overlap: name any that still do (a late upload that only partly overlaps a typed entry, older data).
    # Back-to-back is fine; under a minute of overlap is clock rounding and is ignored.
    spans = []
    for row, k in zip(out, kept):
        st, en = row.pop('_s', None) or k['start'], row.pop('_e', None) or k['end']
        spans.append((row, st, en))
    for i, (ra, sa, ea) in enumerate(spans):
        for j, (rb, sb, eb) in enumerate(spans):
            if i == j: continue
            if (min(ea, eb) - max(sa, sb)).total_seconds() > 60:
                ra.setdefault('overlaps', []).append({'id': rb['id'], 'key': rb['key'], 'type': rb['type'], 'origin': rb['origin'], 'start': rb['start'], 'end': rb['end']})
    out.sort(key=lambda x: x['start'], reverse=True)
    return out


def load(path, order=None, choices=None, extra_rows=None, files_path=None):
    """Device sessions from the launcher's file (none yet = empty) + imported files + typed-in rows, merged by clean()."""
    try:
        with open(path, 'r', encoding='utf-8') as f: raw = json.load(f)
    except (OSError, ValueError):
        raw = []
    if not isinstance(raw, list): raw = []
    imported = [dict(r, origin='file') for r in load_files(files_path)] if files_path else []
    return clean(list(raw) + imported + list(extra_rows or []), order, choices)


# ── File import: TCX (Zepp/Garmin export), 25 Nov 2026 ────────────────────────────────────────────────────────────────
# Written against a real Zepp file (Amazfit Active 2, a 73-minute walk). What that file taught:
#  * <Activity Sport="Other"> - the real type ("Walking") is only in <Notes>;
#  * <TotalTimeSeconds> is shorter than first-to-last trackpoint (paused time), so start/end come from the trackpoints and the
#    recorded active time is kept separately;
#  * <AltitudeMeters> is 0.0 on every point = "no elevation recorded", so it is treated as MISSING, never as 0 m;
#  * heart rate is missing on a few points; cadence 0 at rest; speed is in m/s.
import xml.etree.ElementTree as ET

def _local(tag): return tag.rsplit('}', 1)[-1]

def _kids(el, name): return [c for c in el.iter() if _local(c.tag) == name]

def _num(el, name):
    for c in el.iter():
        if _local(c.tag) == name and (c.text or '').strip():
            try: return float((c.text or '').strip())
            except ValueError: return None
    return None

def _route_and_track(pts, start, max_points=300):
    """Sampled route plus a matching `track` for the analysis view. `pts` = dicts with t (datetime), lat, lon, hr (all optional but t).
    track[i] = [seconds since start, heart rate or None, metres travelled so far or None], one per route point, so the two always line up.
    Distance is added up over EVERY point (not just the sampled ones), so the sampling does not shave corners off it."""
    cum, last, run = [], None, 0.0
    for p in pts:
        if p.get('lat') is not None and p.get('lon') is not None:
            if last is not None: run += _haversine(last, (p['lat'], p['lon']))
            last = (p['lat'], p['lon']); cum.append(run)
        else: cum.append(None)
    step = max(1, len(pts) // max_points)
    route, track = [], []
    for i in range(0, len(pts), step):
        p = pts[i]
        if p.get('lat') is None or p.get('lon') is None: continue
        route.append([round(p['lat'], 6), round(p['lon'], 6)])
        track.append([max(0, round((p['t'] - start).total_seconds())), round(p['hr']) if p.get('hr') else None, round(cum[i]) if cum[i] is not None else None])
    return route, track


def parse_tcx(path, max_route_points=300):
    """TCX file -> one raw session in the shared shape (core + known fields + `extra`). Returns None if there is no usable activity."""
    try: root = ET.parse(path).getroot()
    except (OSError, ET.ParseError): return None
    act = next(iter(_kids(root, 'Activity')), None)
    if act is None: return None
    pts = []
    for tp in _kids(act, 'Trackpoint'):
        t = _t(next((c.text for c in tp if _local(c.tag) == 'Time'), None))
        if not t: continue
        hr = None
        for h in tp:
            if _local(h.tag) == 'HeartRateBpm': hr = _num(h, 'Value')
        lat, lon = _num(tp, 'LatitudeDegrees'), _num(tp, 'LongitudeDegrees')
        pts.append({'t': t, 'hr': hr, 'lat': lat, 'lon': lon, 'alt': _num(tp, 'AltitudeMeters'),
                    'cad': _num(tp, 'Cadence'), 'spd': _num(tp, 'Speed')})
    if len(pts) < 2: return None
    lap = next(iter(_kids(act, 'Lap')), None)
    start, end = pts[0]['t'], pts[-1]['t']
    hrs = [p['hr'] for p in pts if p['hr']]
    cads = [p['cad'] for p in pts if p['cad']]
    spds = [p['spd'] for p in pts if p['spd'] is not None]
    alts = [p['alt'] for p in pts if p['alt'] is not None]
    notes = next((c.text for c in act if _local(c.tag) == 'Notes' and c.text), '') or ''
    sport = act.get('Sport') or ''
    dev = next((c.text for c in _kids(act, 'Name') if c.text), '')
    total = _num(lap, 'TotalTimeSeconds') if lap is not None else None
    avg_hr = _num(lap.find('.//{*}AverageHeartRateBpm'), 'Value') if lap is not None and lap.find('.//{*}AverageHeartRateBpm') is not None else None
    max_hr = _num(lap.find('.//{*}MaximumHeartRateBpm'), 'Value') if lap is not None and lap.find('.//{*}MaximumHeartRateBpm') is not None else None
    route, track = _route_and_track(pts, start, max_route_points)
    extra = {}
    if sport: extra['sport_in_file'] = {'value': sport}
    if lap is not None and lap.find('{*}Intensity') is not None: extra['intensity'] = {'value': lap.find('{*}Intensity').text}
    if total and (end - start).total_seconds() - total > 5:
        extra['paused_s'] = {'value': round((end - start).total_seconds() - total), 'unit': 's'}
    if spds: extra['speed_max'] = {'value': round(max(spds), 2), 'unit': 'm/s'}
    if cads: extra['cadence_avg'] = {'value': round(sum(cads) / len(cads)), 'unit': 'steps/min'}
    if alts and any(a != 0 for a in alts): extra['elevation_max'] = {'value': max(alts), 'unit': 'm'}   # all-zero = not recorded
    iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
    out = {'id': 'zepp:' + iso(start), 'source': 'zepp', 'type': (notes.strip() or sport or 'other_workout').lower().replace(' ', '_'),
           'start': iso(start), 'end': iso(end), 'active_s': total,
           'distance_m': _num(lap, 'DistanceMeters') if lap is not None else None,
           'kcal': _num(lap, 'Calories') if lap is not None else None,
           'hr_avg': avg_hr or (round(sum(hrs) / len(hrs)) if hrs else None), 'hr_max': max_hr or (max(hrs) if hrs else None),
           'device': dev, 'route': route, 'track': track if route else [], 'extra': extra}
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}


# ── File import: FIT (Zepp/Garmin and most sports watches) ────────────────────────────────────────────────────────────
# Needs the small `fitdecode` package (pip install fitdecode); without it parse_fit() returns None and TCX/GPX still work.
# From a real Zepp file: the session message carries what TCX lacks - exact sport and sub-sport, total ascent/descent (so
# elevation exists even when every per-point altitude is 0.0), training effect, training load, step length, strides and
# time in each heart-rate zone. `local_timestamp` in this file was an hour off the real local time (watch time-zone
# setting), so only the UTC timestamps are used.
def parse_fit(path, max_route_points=300):
    # fitdecode ships with the app (lib/py, pure Python, MIT) so a FIT file needs no pip install on the phone; an installed copy wins.
    try: import fitdecode
    except ImportError:
        try:
            import os, sys
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib', 'py'))
            import fitdecode
        except ImportError: return None
    sess, recs, dev = None, [], ''
    try:
        with fitdecode.FitReader(path) as f:
            for fr in f:
                if fr.frame_type != fitdecode.FIT_FRAME_DATA: continue
                d = {x.name: x.value for x in fr.fields if x.value is not None}
                if fr.name == 'session' and sess is None: sess = d
                elif fr.name == 'record': recs.append(d)
                elif fr.name == 'device_info' and not dev: dev = d.get('product_name') or ''
    except Exception:
        return None
    if not sess or not sess.get('start_time'): return None
    start = sess['start_time']
    end = recs[-1]['timestamp'] if recs and recs[-1].get('timestamp') else sess.get('timestamp')
    if not end or end <= start: return None
    deg = 180.0 / 2 ** 31
    fpts = [{'t': r['timestamp'], 'hr': r.get('heart_rate'),
             'lat': r['position_lat'] * deg if r.get('position_lat') is not None else None,
             'lon': r['position_long'] * deg if r.get('position_long') is not None else None} for r in recs if r.get('timestamp')]
    route, track = _route_and_track(fpts, start, max_route_points)
    sport = sess.get('sport') or ''
    sub = sess.get('sub_sport') or ''
    extra = {}
    def put(key, src, unit=None, rnd=None):
        v = sess.get(src)
        if v is None: return
        extra[key] = {'value': round(v, rnd) if rnd is not None else v, **({'unit': unit} if unit else {})}
    if sub and sub != 'generic': extra['sub_sport'] = {'value': sub}
    paused = (end - start).total_seconds() - (sess.get('total_timer_time') or 0)
    if sess.get('total_timer_time') and paused > 5: extra['paused_s'] = {'value': round(paused), 'unit': 's'}
    put('ascent_m', 'total_ascent', 'm'); put('descent_m', 'total_descent', 'm')
    put('training_effect', 'total_training_effect', None, 1); put('anaerobic_effect', 'total_anaerobic_training_effect', None, 1)
    put('training_load_peak', 'training_load_peak', None, 0); put('step_length_mm', 'avg_step_length', 'mm', 0)
    put('strides', 'total_strides'); put('cadence_avg', 'avg_cadence', 'steps/min'); put('cadence_max', 'max_cadence', 'steps/min')
    put('speed_max', 'max_speed', 'm/s', 2); put('hr_min', 'min_heart_rate', 'bpm')
    z = sess.get('time_in_hr_zone')
    if z and any(z): extra['hr_zone_seconds'] = {'value': [round(x) for x in z], 'unit': 's'}   # zones 0..5 as the device reports them
    alts = [r.get('enhanced_altitude', r.get('altitude')) for r in recs]
    if any(a for a in alts if a is not None): extra['elevation_max'] = {'value': max(a for a in alts if a is not None), 'unit': 'm'}
    iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
    out = {'id': 'zepp:' + iso(start), 'source': 'zepp', 'type': (sub if sub and sub not in ('generic', 'speed_walking') else sport) or 'other_workout',
           'start': iso(start), 'end': iso(end), 'active_s': sess.get('total_timer_time'),
           'distance_m': sess.get('total_distance'), 'kcal': sess.get('total_calories'),
           'hr_avg': sess.get('avg_heart_rate'), 'hr_max': sess.get('max_heart_rate'),
           'device': dev, 'route': route, 'track': track if route else [], 'extra': extra}
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}


# ── File import: GPX (route only) and the one entry point ─────────────────────────────────────────────────────────────
# GPX carries a track, not a summary: start/end come from the first and last point, heart rate from the Garmin extension when
# present, and the distance is CALCULATED from the points (straight lines between them), so it is labelled as calculated in
# `extra` and never passed off as the watch's own figure. Altitude 0.0 on every point = not recorded = missing.
import math

def _haversine(a, b):
    r = 6371000.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    x = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(x))


def parse_gpx(path, max_route_points=300):
    try: root = ET.parse(path).getroot()
    except (OSError, ET.ParseError): return None
    pts = []
    for tp in _kids(root, 'trkpt'):
        t = _t(next((c.text for c in tp if _local(c.tag) == 'time'), None))
        try: lat, lon = float(tp.get('lat')), float(tp.get('lon'))
        except (TypeError, ValueError): continue
        if not t: continue
        hr = None
        for c in tp.iter():
            if _local(c.tag) == 'hr':
                try: hr = float(c.text)
                except (TypeError, ValueError): pass
        ele = _num(tp, 'ele')
        pts.append({'t': t, 'lat': lat, 'lon': lon, 'hr': hr, 'ele': ele})
    if len(pts) < 2: return None
    start, end = pts[0]['t'], pts[-1]['t']
    if end <= start: return None
    dist = sum(_haversine((a['lat'], a['lon']), (b['lat'], b['lon'])) for a, b in zip(pts, pts[1:]))
    hrs = [p['hr'] for p in pts if p['hr']]
    name = next((c.text for c in _kids(root, 'name') if c.text), '') or ''
    creator = root.get('creator') or ''
    typ = 'other_workout'
    for w in ('walking', 'running', 'cycling', 'swimming', 'hiking'):
        if w in name.lower(): typ = w
    route, track = _route_and_track(pts, start, max_route_points)
    extra = {'distance_calculated': {'value': True}}
    eles = [p['ele'] for p in pts if p['ele'] is not None]
    if eles and any(e != 0 for e in eles): extra['elevation_max'] = {'value': max(eles), 'unit': 'm'}
    iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
    out = {'id': 'zepp:' + iso(start), 'source': 'zepp', 'type': typ, 'start': iso(start), 'end': iso(end),
           'distance_m': round(dist), 'hr_avg': round(sum(hrs) / len(hrs)) if hrs else None, 'hr_max': max(hrs) if hrs else None,
           'device': creator, 'route': route, 'track': track if route else [], 'extra': extra}
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}


def parse_file(path):
    """Any workout file (.tcx / .fit / .gpx, whatever it is named) -> one raw session, or None. Sniffs the content, not the name."""
    try:
        with open(path, 'rb') as f: head = f.read(600)
    except OSError:
        return None
    if head[8:12] == b'.FIT': return parse_fit(path)
    low = head.lower()
    if b'<trainingcenterdatabase' in low or b'<activity' in low: return parse_tcx(path)
    if b'<gpx' in low: return parse_gpx(path)
    return None


# Imported files live in their own list (data/exercise_files.json), kept apart from what the launcher writes, so neither overwrites the other.
def load_files(path):
    try:
        with open(path, 'r', encoding='utf-8') as f: v = json.load(f)
        return v if isinstance(v, list) else []
    except (OSError, ValueError):
        return []


def _richness(r):
    """FIT (summary + zones + ascent) > TCX (summary) > GPX (route only, distance calculated)."""
    ex = r.get('extra') or {}
    if any(k in ex for k in ('ascent_m', 'training_effect', 'sub_sport', 'hr_zone_seconds')): return 2
    if 'sport_in_file' in ex: return 1
    return 0 if 'distance_calculated' in ex else 1


def add_file_row(path, row):
    """Add one imported session. The same walk imported twice (say the TCX and the FIT) keeps the richer file's values and only
    fills its gaps from the poorer one. Returns the stored row."""
    rows = load_files(path)
    same = next((r for r in rows if r.get('id') == row.get('id')), None)
    if same:
        hi, lo = (row, same) if _richness(row) >= _richness(same) else (same, row)
        merged = dict(hi)
        for k, v in lo.items():
            if k == 'extra':
                merged['extra'] = {**v, **(hi.get('extra') or {})}
                if _richness(hi) > 0: merged['extra'].pop('distance_calculated', None)   # the richer file has the watch's own distance
            elif k not in merged or merged[k] in (None, '', [], {}): merged[k] = v
        row = merged
    rows = [r for r in rows if r.get('id') != row.get('id')] + [row]
    with open(path, 'w', encoding='utf-8') as f: json.dump(rows, f)
    return row


def remove_file_row(path, sid):
    rows = load_files(path); keep = [r for r in rows if r.get('id') != sid]
    if len(keep) != len(rows):
        with open(path, 'w', encoding='utf-8') as f: json.dump(keep, f)
    return len(rows) - len(keep)
