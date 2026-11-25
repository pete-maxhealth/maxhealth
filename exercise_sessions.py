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


def clean(raw, order=None):
    """Raw launcher list -> app rows, newest first, duplicates across apps folded together."""
    rows = []
    for r in raw if isinstance(raw, list) else []:
        if not isinstance(r, dict): continue
        s, e = _t(r.get('start')), _t(r.get('end'))
        if not s or not e or e <= s: continue
        rows.append({'id': str(r.get('id') or ''), 'source': r.get('source') or '', 'start': s, 'end': e, 'raw': r})
    rank = _rank_from(order) if order else (lambda src: SOURCE_RANK.get(src, 9))
    rows.sort(key=lambda x: (rank(x['source']), x['start']))
    kept = []
    for x in rows:
        for k in kept:
            if _overlap_fraction((x['start'], x['end']), (k['start'], k['end'])) >= 0.5 and x['source'] != k['source']:
                k['also'].append(x['source'])
                for f in ('hr_avg', 'distance_m', 'kcal', 'title'):      # fill what the kept row lacks from the folded one
                    if not k['raw'].get(f) and x['raw'].get(f): k['raw'] = dict(k['raw'], **{f: x['raw'][f]})
                break
        else:
            x['also'] = []; kept.append(x)
    out = []
    for k in kept:
        r = k['raw']
        row = {'id': k['id'], 'date': r.get('date') or k['start'].astimezone().date().isoformat(), 'start': r.get('start'), 'end': r.get('end'),
               'type': label(r.get('type')), 'source': source_label(k['source']),
               'duration_min': int(r.get('duration_min') or round((k['end'] - k['start']).total_seconds() / 60))}
        if r.get('title') and str(r['title']).strip().lower() != row['type'].lower(): row['title'] = str(r['title']).strip()
        for f in ('hr_avg', 'distance_m', 'kcal'):
            if isinstance(r.get(f), (int, float)) and r[f] > 0: row[f] = round(r[f], 1)
        if k['also']: row['also_from'] = sorted({source_label(a) for a in k['also']})
        out.append(row)
    out.sort(key=lambda x: x['start'], reverse=True)
    return out


def load(path, order=None):
    try:
        with open(path, 'r', encoding='utf-8') as f: return clean(json.load(f), order)
    except (OSError, ValueError):
        return []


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
    step = max(1, len(pts) // max_route_points)
    route = [[round(p['lat'], 6), round(p['lon'], 6)] for p in pts[::step] if p['lat'] is not None and p['lon'] is not None]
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
           'device': dev, 'route': route, 'extra': extra}
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}


# ── File import: FIT (Zepp/Garmin and most sports watches) ────────────────────────────────────────────────────────────
# Needs the small `fitdecode` package (pip install fitdecode); without it parse_fit() returns None and TCX/GPX still work.
# From a real Zepp file: the session message carries what TCX lacks - exact sport and sub-sport, total ascent/descent (so
# elevation exists even when every per-point altitude is 0.0), training effect, training load, step length, strides and
# time in each heart-rate zone. `local_timestamp` in this file was an hour off the real local time (watch time-zone
# setting), so only the UTC timestamps are used.
def parse_fit(path, max_route_points=300):
    try: import fitdecode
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
    step = max(1, len(recs) // max_route_points)
    route = [[round(r['position_lat'] * deg, 6), round(r['position_long'] * deg, 6)] for r in recs[::step]
             if r.get('position_lat') is not None and r.get('position_long') is not None]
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
           'device': dev, 'route': route, 'extra': extra}
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}
