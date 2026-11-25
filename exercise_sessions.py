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

SOURCE_RANK = {'zepp': 0, 'withings': 1, 'ringconn': 2}   # Pete: Zepp for sessions (route, distance), as for activity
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
