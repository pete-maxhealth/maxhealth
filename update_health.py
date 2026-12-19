#!/usr/bin/env python3
"""
update_health.py
MaxedHealth Pipeline — Main Entry Point

Usage:
  python update_health.py                          # process all devices
  python update_health.py --device withings        # specific device
  python update_health.py --device amazfit --password YOUR_PASSWORD
  python update_health.py --dry-run                # preview, no writes
  python update_health.py --restore backup_file.csv

Reads exports from:  /storage/emulated/0/maxhealth/app/data/inbox/
Writes merged data:  /storage/emulated/0/maxhealth/app/data/tables/combined.csv
Backups:             /storage/emulated/0/maxhealth/app/data/backup/
Log:                 /storage/emulated/0/maxhealth/app/pipeline.log
"""

import argparse
import csv
import glob
import json
import os
import re
import shutil
import sys
from datetime import datetime, timedelta

# ── Path constants ────────────────────────────────────────────────────────────
# Derive BASE from script location — update_health.py lives in app/
# so BASE (MaxHealth root) is two levels up: app/ → MaxHealth/
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE       = os.path.dirname(_SCRIPT_DIR)           # /storage/emulated/0/MaxHealth
INBOX      = os.path.join(BASE, 'data', 'inbox')
TABLES     = os.path.join(BASE, 'data', 'tables')
BACKUP_DIR = os.path.join(BASE, 'data', 'backup')
LOG_FILE   = os.path.join(BASE, 'logs', 'pipeline.log')
COMBINED   = os.path.join(TABLES, 'combined.csv')
NUTRITION  = os.path.join(TABLES, 'nutrition.csv')
PREFS_FILE = os.path.join(BASE, 'data', 'pipeline_prefs.json')
# 01/10/26 — user-added devices (names, retired list, file-name patterns) now live
# SERVER-side in data/devices.json (they used to be browser localStorage only, so a
# cleared browser or a new phone lost them). User-written extractors live in
# data/extractors/ - inside the data area so they are backed up with everything else.
DEVICES_FILE   = os.path.join(BASE, 'data', 'devices.json')
USER_EXTRACTORS_DIR = os.path.join(BASE, 'data', 'extractors')
# Tracks exactly which source last set each field, per date - {date: {field: source}}.
# Exists because combined.csv only has ONE 'source' string per ROW (a union across
# every metric that contributed anything that day), which makes it genuinely
# impossible to tell whether, say, RingConn's presence in that string means it set
# the SLEEP field specifically, or just contributed steps while Amazfit's sleep
# reading is what's actually sitting in the field. This file removes that ambiguity
# by tracking attribution at the field level, not the row level.
FIELD_SOURCES_FILE = os.path.join(BASE, 'data', 'field_sources.json')

MAX_BACKUPS   = 7
MAX_LOG_LINES = 500
# Deliberately much longer than MAX_BACKUPS' 7 days — these are raw source
# exports, not backups of already-merged data. They're the only way to
# re-derive history if a future extractor bug is found (exactly what let
# the RingConn date-shift bug get diagnosed and fully backfilled rather
# than just patched going forward) — a short retention here would make that
# kind of fix impossible for anything older than the window.
INBOX_OLD_RETENTION_DAYS = 180

# ── Source precedence (default order, user-configurable via prefs) ─────────────
# health_connect sits last in every list deliberately - it's an aggregate of
# whatever the phone's own sensor or another app already wrote into Health
# Connect, so a device's own direct, more detailed export should always be
# preferred when both exist for the same day. See extractors/health_connect.py
# for the full reasoning.
#
# 'manual' now sits FIRST in every list (28/09/26, raised directly) - not
# just present for weight at position 2 as before. This is a deliberate
# change from the original weight-only, position-2 placement (originally
# reasoned as "there just until an import is done") - the new manual entry
# screen (extractors/manual.py, the /save-manual-entry endpoint) is a
# different, more deliberate act than that: someone opening this screen and
# typing a number for a specific date is making an explicit correction, not
# a casual placeholder, and it was raised directly that it "can overwrite
# anything... regardless of what a device already recorded." Top position is
# how that's expressed through this precedence system - no new mechanism
# needed, since "try sources in order, first one with data for this field
# wins" already does exactly this once manual is first in every list.
# validate_row() still requires a value stay within VALIDATION_RANGES, so
# this doesn't bypass sanity-checking, just device priority.
DEFAULT_PRECEDENCE = {
    'weight':   ['manual', 'withings', 'ringconn', 'amazfit', 'health_connect'],
    # health_connect added to hrv/spo2 30/09/26, same lowest-precedence spot
    # already used for it everywhere else in this table — it can only ever
    # fill a gap none of the other sources reported, never override one of
    # them.
    'hrv':      ['manual', 'ringconn', 'withings', 'garmin', 'amazfit', 'health_connect'],
    'sleep':    ['manual', 'ringconn', 'withings', 'garmin', 'amazfit', 'health_connect'],
    'steps':    ['manual', 'garmin', 'withings', 'ringconn', 'amazfit', 'health_connect'],
    'spo2':     ['manual', 'ringconn', 'withings', 'amazfit', 'health_connect'],
    'hr':       ['manual', 'ringconn', 'amazfit', 'withings', 'garmin', 'health_connect'],
    # 25/11/26 — exercise sessions (launcher / Health Connect). Zepp (amazfit) first: it records the
    # session itself, with route and distance; RingConn auto-detects, so it is the fallback.
    'workouts': ['manual', 'amazfit', 'ringconn', 'withings', 'garmin', 'health_connect'],
}

# Fields each source provides (used for precedence resolution)
SOURCE_FIELDS = {
    'withings': ['weight', 'bmi', 'fat_pct', 'fat_mass_kg', 'muscle_pct', 'muscle_mass_kg',
                 'bone_mass_kg', 'hydration_kg', 'pwv',
                 'hrv', 'hrv_min', 'hrv_max', 'spo2', 'spo2_min', 'spo2_max',
                 'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
                 'sleep_onset', 'sleep_efficiency', 'sleep_hr_avg', 'sleep_hr_min', 'sleep_hr_max',
                 'snoring_min', 'bedtime', 'wake_time',
                 'steps', 'distance_m', 'calories_active', 'calories_passive', 'elevation_m',
                 'hr_avg', 'hr_min', 'hr_max'],
    'ringconn': ['hrv', 'hrv_min', 'hrv_max', 'spo2', 'spo2_min', 'spo2_max',
                 'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
                 'sleep_onset', 'sleep_efficiency', 'bedtime', 'wake_time', 'sleep_nap_min',
                 'steps', 'distance_m', 'calories_active',
                 'hr_avg', 'hr_min', 'hr_max'],
    'garmin':   ['steps', 'distance_m', 'calories_active', 'elevation_m', 'hr_resting',
                 'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
                 'hr_avg', 'hr_min', 'hr_max', 'hrv'],
    'amazfit':  ['steps', 'distance_m', 'calories_active',
                 'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
                 'bedtime', 'wake_time', 'hr_avg', 'hr_min', 'hr_max', 'hrv', 'spo2',
                 'weight', 'bmi', 'fat_pct', 'muscle_pct', 'water_pct', 'bone_mass_kg'],
    # 30/09/26 — widened from the original 4 (steps/sleep_duration/hr_avg/weight)
    # to add hrv, spo2, calories_active — the launcher's HealthConnectBridge.kt
    # now reads and sends these three too (Pete Spence noticed them permanently empty
    # on the Today screen; health_connect had simply never been given permission
    # to carry them, on either side — Kotlin wasn't reading them AND this
    # whitelist would have dropped them even if it had). Same lowest-precedence
    # position as before in every field's source list above: health_connect can
    # never override a real device's own reading, only fill a genuine gap.
    # 01/10/26 (v1.4) — widened again: distance, passive calories, resting HR,
    # per-day min/max for HR/HRV/SpO2, and the sleep stage/time fields. Still
    # last in every precedence list, so it only ever fills gaps.
    'health_connect': ['steps', 'distance_m', 'calories_active', 'calories_passive',
                       'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
                       'sleep_efficiency', 'bedtime', 'wake_time',
                       'hr_avg', 'hr_min', 'hr_max', 'hr_resting',
                       'hrv', 'hrv_min', 'hrv_max', 'spo2', 'spo2_min', 'spo2_max', 'weight'],
    # Widened (28/09/26) from the original 6 headline fields to every real
    # combined.csv column (everything in ALL_FIELDS except 'date' and
    # 'source', which aren't metric values). The Manual Entry screen itself
    # still only shows whichever of these a person has actually chosen into
    # their own template ("construct CSV" picker in maxhealth.html) - most
    # people will still only ever fill in the original 6 - but the pipeline
    # side needs to accept all of them so someone with body-comp or
    # sleep-stage data (an Apple Health export copied over by hand, a scale
    # with no CSV export, etc.) isn't limited to headline figures just
    # because the original build only wired up 6. Same "omit means no
    # override" contract as before - this is a ceiling on what CAN be sent,
    # not a requirement that every field always is.
    'manual': ['weight', 'bmi', 'fat_pct', 'fat_mass_kg', 'muscle_pct', 'muscle_mass_kg',
               'bone_mass_kg', 'hydration_kg', 'water_pct', 'pwv',
               'hrv', 'hrv_min', 'hrv_max', 'spo2', 'spo2_min', 'spo2_max',
               'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
               'sleep_onset', 'sleep_efficiency', 'sleep_hr_avg', 'sleep_hr_min', 'sleep_hr_max',
               'snoring_min', 'bedtime', 'wake_time',
               'steps', 'distance_m', 'calories_active', 'calories_passive', 'elevation_m',
               'hr_avg', 'hr_min', 'hr_max', 'hr_resting'],
}

# Map metric category → combined.csv fields
METRIC_FIELDS = {
    'weight': ['weight', 'bmi', 'fat_pct', 'fat_mass_kg', 'muscle_pct', 'muscle_mass_kg',
               'bone_mass_kg', 'hydration_kg', 'pwv'],
    'hrv':    ['hrv', 'hrv_min', 'hrv_max'],
    'sleep':  ['sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
               'sleep_onset', 'sleep_efficiency', 'bedtime', 'wake_time',
               'sleep_hr_avg', 'sleep_hr_min', 'sleep_hr_max', 'snoring_min', 'sleep_nap_min'],
    'steps':  ['steps', 'distance_m', 'calories_active', 'calories_passive', 'elevation_m'],
    'spo2':   ['spo2', 'spo2_min', 'spo2_max'],
    'hr':     ['hr_avg', 'hr_min', 'hr_max', 'hr_resting'],
}

ALL_FIELDS = [
    'date',
    'steps', 'distance_m', 'calories_active', 'calories_passive', 'elevation_m',
    'sleep_duration', 'sleep_deep', 'sleep_light', 'sleep_rem', 'sleep_wake',
    'sleep_onset', 'sleep_efficiency', 'bedtime', 'wake_time',
    'sleep_hr_avg', 'sleep_hr_min', 'sleep_hr_max', 'snoring_min', 'sleep_nap_min',
    'hr_avg', 'hr_min', 'hr_max', 'hr_resting',
    'hrv', 'hrv_min', 'hrv_max',
    'spo2', 'spo2_min', 'spo2_max',
    'weight', 'bmi',
    'fat_pct', 'fat_mass_kg',
    'muscle_pct', 'muscle_mass_kg',
    'bone_mass_kg', 'hydration_kg', 'water_pct',
    'pwv',
    'source',
]


# ── Logging ───────────────────────────────────────────────────────────────────

_log_buffer = []

def log(device, operation, status, message):
    """Write a structured log entry."""
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"{ts} | {device:<10} | {operation:<8} | {status:<6} | {message}"
    _log_buffer.append(line)
    print(line)

def flush_log():
    """Append buffered log entries to the log file, keeping max lines."""
    if not _log_buffer:
        return
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    # Read existing
    existing = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            existing = f.read().splitlines()
    combined = existing + _log_buffer
    # Trim to max
    if len(combined) > MAX_LOG_LINES:
        combined = combined[-MAX_LOG_LINES:]
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(combined) + '\n')


# ── Preferences ───────────────────────────────────────────────────────────────

def load_prefs():
    """Load user preferences (source precedence etc.) from JSON file."""
    if os.path.exists(PREFS_FILE):
        try:
            with open(PREFS_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def get_precedence(prefs):
    """Return effective source precedence, merging user overrides with defaults."""
    prec = dict(DEFAULT_PRECEDENCE)
    user_prec = prefs.get('source_precedence', {})
    for metric, order in user_prec.items():
        if metric in prec:
            prec[metric] = order
    # 01/10/26 — manual is ALWAYS first, whatever order was saved. The Settings
    # editor used to append "Manual" to the bottom of most lists and send that to
    # pipeline_prefs.json, which would have made a typed-in correction lose to
    # every device. A manual entry is the person overruling the machines; it is
    # not a rankable source.
    # 01/10/26 — user extractors for devices that aren't built in take part too: they
    # are appended after everything the order already lists (lowest priority, so a
    # new device can only fill gaps until the person ranks it higher).
    extra = [k for k in user_extractor_keys() if k not in BUILTIN_DEVICES]
    for metric, order in prec.items():
        order = list(order) + [k for k in extra if k not in order]
        prec[metric] = ['manual'] + [src for src in order if src != 'manual']
    return prec


def load_field_sources():
    """Load per-date, per-field source attribution. Returns {date: {field: source}}.
    Missing/corrupt file is treated as empty - existing rows from before this
    tracking existed simply have no recorded attribution yet, which is handled
    as "unknown" (lowest priority, always safely overwritable) in the merge."""
    if os.path.exists(FIELD_SOURCES_FILE):
        try:
            with open(FIELD_SOURCES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {}


def save_field_sources(field_sources):
    """Persist per-date, per-field source attribution."""
    os.makedirs(os.path.dirname(FIELD_SOURCES_FILE), exist_ok=True)
    tmp_path = FIELD_SOURCES_FILE + '.tmp'
    with open(tmp_path, 'w', encoding='utf-8') as f:
        json.dump(field_sources, f, indent=2, sort_keys=True)
    os.replace(tmp_path, FIELD_SOURCES_FILE)  # atomic, same pattern as write_combined


# ── Backup ────────────────────────────────────────────────────────────────────

def backup_files():
    """Copy combined.csv, nutrition.csv, master.csv, library.json, recipes.csv,
    routines.csv and strength.csv to backup dir with timestamp."""
    os.makedirs(BACKUP_DIR, exist_ok=True)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    backed_up = []

    MASTER      = os.path.join(TABLES, 'master.csv')
    LIBRARY_CSV     = os.path.join(TABLES, 'library.csv')
    SUPPLEMENTS_CSV = os.path.join(TABLES, 'supplements.csv')
    # Added along with strength.csv below - all three have their own
    # server-side save endpoint (protecting against browser data loss) but
    # were never actually included in this 7-day rotation, unlike their
    # sibling tables here. Found while checking exactly this gap directly.
    RECIPES_CSV     = os.path.join(TABLES, 'recipes.csv')
    ROUTINES_CSV    = os.path.join(TABLES, 'routines.csv')
    STRENGTH_CSV    = os.path.join(TABLES, 'strength.csv')

    for src_path, name, ext in [
        (COMBINED,       'combined',     'csv'),
        (NUTRITION,      'nutrition',    'csv'),
        (MASTER,         'master',       'csv'),
        (LIBRARY_CSV,    'library',      'csv'),
        (SUPPLEMENTS_CSV,'supplements',  'csv'),
        (RECIPES_CSV,    'recipes',      'csv'),
        (ROUTINES_CSV,   'routines',     'csv'),
        (STRENGTH_CSV,   'strength',     'csv'),
        (FIELD_SOURCES_FILE, 'field_sources', 'json'),
        (PREFS_FILE,     'pipeline_prefs', 'json'),
        (DEVICES_FILE,   'devices',      'json'),
        (os.path.join(INBOX, 'manual_entry.json'), 'manual_entry', 'json'),
        (os.path.join(BASE, 'data', 'error_log.json'), 'error_log', 'json'),
    ]:
        if os.path.exists(src_path):
            dst = os.path.join(BACKUP_DIR, f"{name}_{ts}.{ext}")
            shutil.copy2(src_path, dst)
            backed_up.append(dst)

    # Trim backups older than 7 days per file type
    cutoff = datetime.now().timestamp() - (7 * 24 * 3600)
    for prefix, ext in [('combined','csv'),('nutrition','csv'),('master','csv'),('library','csv'),('supplements','csv'),('recipes','csv'),('routines','csv'),('strength','csv'),('field_sources','json'),('pipeline_prefs','json'),('devices','json'),('manual_entry','json'),('error_log','json'),('extractors','zip')]:
        pattern = os.path.join(BACKUP_DIR, f"{prefix}_*.{ext}")
        for f in glob.glob(pattern):
            if os.path.getmtime(f) < cutoff:
                os.remove(f)

    # User-written extractors (data/extractors/*.py plus any legacy app/extractors/*.py
    # that isn't one of the repo's own) go into one small zip.
    try:
        import zipfile
        files = []
        for d, tag in ((USER_EXTRACTORS_DIR, 'data'), (os.path.join(BASE, 'extractors'), 'legacy')):
            if os.path.isdir(d):
                for fn in os.listdir(d):
                    if fn.endswith('.py'):
                        files.append((os.path.join(d, fn), f'{tag}/{fn}'))
        if files:
            dst = os.path.join(BACKUP_DIR, f"extractors_{ts}.zip")
            with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zf:
                for full, arc in files:
                    zf.write(full, arc)
            backed_up.append(dst)
    except Exception as e:
        log('pipeline', 'backup', 'warn', f"Could not back up extractors: {e}")

    if backed_up:
        log('pipeline', 'backup', 'ok', f"Backed up {len(backed_up)} file(s) to {BACKUP_DIR}")
    return backed_up


def restore_backup(backup_path):
    """Restore a backup file to its original location."""
    fname = os.path.basename(backup_path)
    # Was only ever handling combined/nutrition - master, library, supplements,
    # recipes, routines and strength could all be backed up via backup_files()
    # above (some since the rotation started, some just added alongside it)
    # but none of them were actually restorable through this function at all.
    # One shared mapping now, matching the same prefixes backup_files() writes.
    prefix_map = {
        'combined_':     COMBINED,
        'nutrition_':    NUTRITION,
        'master_':       os.path.join(TABLES, 'master.csv'),
        'library_':      os.path.join(TABLES, 'library.csv'),
        'supplements_':  os.path.join(TABLES, 'supplements.csv'),
        'recipes_':      os.path.join(TABLES, 'recipes.csv'),
        'routines_':     os.path.join(TABLES, 'routines.csv'),
        'strength_':     os.path.join(TABLES, 'strength.csv'),
    }
    if fname.startswith('extractors_') and fname.endswith('.zip'):
        import zipfile
        os.makedirs(USER_EXTRACTORS_DIR, exist_ok=True)
        with zipfile.ZipFile(backup_path) as zf:
            for arc in zf.namelist():
                tag, _, fn = arc.partition('/')
                if fn.endswith('.py') and '/' not in fn and '..' not in fn:
                    target = USER_EXTRACTORS_DIR if tag == 'data' else os.path.join(BASE, 'extractors')
                    os.makedirs(target, exist_ok=True)
                    with open(os.path.join(target, fn), 'wb') as out:
                        out.write(zf.read(arc))
        log('pipeline', 'restore', 'ok', f"Restored extractors from {fname}")
        flush_log()
        print("\nRestored user extractors")
        return
    prefix_map.update({'pipeline_prefs_': PREFS_FILE, 'devices_': DEVICES_FILE, 'manual_entry_': os.path.join(INBOX, 'manual_entry.json'), 'error_log_': os.path.join(BASE, 'data', 'error_log.json')})
    dest = None
    for prefix, path in prefix_map.items():
        if fname.startswith(prefix):
            dest = path
            break
    if dest is None:
        print(f"Error: Cannot determine destination for {fname}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy2(backup_path, dest)
    log('pipeline', 'restore', 'ok', f"Restored {fname} → {dest}")
    flush_log()
    print(f"\nRestored: {dest}")


# ── CSV helpers ───────────────────────────────────────────────────────────────

def read_combined():
    """Read existing combined.csv into dict keyed by date."""
    if not os.path.exists(COMBINED):
        return {}
    rows = {}
    with open(COMBINED, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows[row['date']] = dict(row)
    return rows

def write_combined(rows_by_date, dry_run=False, existing_count=0):
    """Write merged data to combined.csv."""
    all_rows = sorted(rows_by_date.values(), key=lambda r: r.get('date', ''))

    if dry_run:
        print(f"\n[dry-run] Would write {len(all_rows)} rows to {COMBINED}")
        for row in all_rows[:5]:
            print(f"  {row.get('date')} | steps={row.get('steps')} | "
                  f"sleep={row.get('sleep_duration')} | source={row.get('source')}")
        if len(all_rows) > 5:
            print(f"  ... and {len(all_rows)-5} more rows")
        return

    # Safety check — never write fewer rows than we started with
    if existing_count > 0 and len(all_rows) < existing_count:
        log('pipeline', 'write', 'error',
            f"ABORTED: would write {len(all_rows)} rows but existing file has {existing_count} — refusing to shrink")
        log('pipeline', 'write', 'error',
            f"This usually means validation dropped rows. Check pipeline.log for validation warnings.")
        return

    os.makedirs(TABLES, exist_ok=True)
    tmp_path = COMBINED + '.tmp'
    with open(tmp_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=ALL_FIELDS, extrasaction='ignore')
        writer.writeheader()
        for row in all_rows:
            writer.writerow({k: row.get(k, '') for k in ALL_FIELDS})
    # Atomic rename — prevents partial writes from corrupting the file
    os.replace(tmp_path, COMBINED)

    log('pipeline', 'write', 'ok', f"combined.csv written ({len(all_rows)} rows)")


# ── Data validation ───────────────────────────────────────────────────────────

VALIDATION_RANGES = {
    'weight':         (30, 300),
    'steps':          (0, 100000),
    'sleep_duration': (0, 1440),
    'sleep_deep':     (0, 720),
    'sleep_light':    (0, 720),
    'sleep_rem':      (0, 720),
    'hr_avg':         (20, 250),
    'hr_min':         (20, 250),
    'hr_max':         (20, 300),
    'hr_resting':     (20, 200),
    'distance_m':     (0, 200000),
    'calories_passive': (0, 10000),
    'hrv':            (0, 300),
    'spo2':           (50, 100),
    'bmi':            (10, 70),
    'fat_pct':        (1, 70),
}

def validate_row(row, device):
    """Validate a data row. Returns (cleaned_row, warnings).
    Only returns None for rows with completely invalid dates.
    Never drops a row just because a field value is out of range — clears the field instead.
    """
    warnings = []
    cleaned = dict(row)

    # Date format — only hard failure
    date = row.get('date', '')
    try:
        parsed_date = datetime.strptime(date, '%Y-%m-%d')
    except (ValueError, TypeError):
        warnings.append(f"Invalid date format: '{date}' — skipping row")
        return None, warnings
    # 01/10/26 - a far-future date (bad export, wrong phone clock) used to be stored
    # as a real row and then sit at the end of every chart. One day of slack covers
    # timezone differences between the phone and this server.
    if parsed_date.date() > (datetime.now() + timedelta(days=1)).date():
        warnings.append(f"Date {date} is in the future — skipping row")
        return None, warnings

    # Value ranges — clear bad values but keep the row
    for field, (lo, hi) in VALIDATION_RANGES.items():
        val = row.get(field, '')
        if val == '' or val is None:
            continue
        try:
            fval = float(val)
            if not (lo <= fval <= hi):
                warnings.append(f"{field}={val} out of range [{lo},{hi}] — cleared")
                cleaned[field] = ''
        except (ValueError, TypeError):
            warnings.append(f"{field}='{val}' not numeric — cleared")
            cleaned[field] = ''

    return cleaned, warnings


# ── Source precedence merge ───────────────────────────────────────────────────

def load_provisional_manual():
    """{date: {field, ...}} for manual entries saved as a same-day catch-up ("provisional": [fields]) - see
    merge_with_precedence(). Missing or unreadable file means none."""
    out = {}
    try:
        with open(os.path.join(INBOX, 'manual_entry.json'), 'r', encoding='utf-8') as f:
            for e in json.load(f):
                pf = e.get('provisional') if isinstance(e, dict) else None
                if pf and e.get('date'):
                    out[e['date']] = set(pf) if isinstance(pf, list) else set()
    except Exception:
        pass
    return out


def load_plan_manual():
    """{date: {field, ...}} for typed values the person marked as a PLAN (intention, not a measurement). Missing file means none."""
    out = {}
    try:
        with open(os.path.join(INBOX, 'manual_entry.json'), 'r', encoding='utf-8') as f:
            for e in json.load(f):
                pf = e.get('plan') if isinstance(e, dict) else None
                if pf and e.get('date'):
                    out[e['date']] = set(pf) if isinstance(pf, list) else set()
    except Exception:
        pass
    return out


def merge_with_precedence(existing_rows, new_rows_by_source, precedence, field_sources=None, provisional=None, today_iso=None, plan=None):
    """
    Merge new data into existing rows using source precedence rules.

    existing_rows: dict {date: row_dict}
    new_rows_by_source: dict {source_name: {date: row_dict}}
    precedence: dict {metric_category: [source, ...]}
    field_sources: dict {date: {field: source}} - tracks which source actually
        set each field, mutated in place and also returned. Pass {} (or None)
        on a fresh run; existing fields with no recorded attribution (rows
        written before this tracking existed) are treated as "unknown" and
        can always be overwritten by any prioritised source, since there's no
        reliable way to know what actually set them.

    For each date and each field:
    - If existing row has no value: fill from highest-priority source that has it
    - If existing row has a value: only overwrite if a higher-priority source provides it
    - Never leave a field empty if any source has data for it

    provisional: {date: {field, ...}} - manual values typed as a same-day catch-up (the Today "Daily Steps" box), not as a
        deliberate correction. v3.10.966: for these, on today_iso the manual value is only a FLOOR - it shows while it is
        greater than what the devices report, and a device figure equal to or above it takes over, Health Connect included
        (v3.10.1003: Health Connect is the daytime snapshot, the typed total the fallback when it is not reporting). On any earlier date a real device (ring / watch) wins outright; Health Connect (which
        double-counts phone + watch) never replaces a typed total, so the manual value fills a field only Health Connect (or nothing) reported. Manual Entry screen values are not provisional and stay absolute.

    Returns (merged rows dict, field_sources dict).
    """
    provisional = provisional or {}
    plan = plan or {}   # v3.10.1464: provisional values that are plans: the first device figure replaces them, even a lower one, on any date
    merged = dict(existing_rows)
    field_sources = field_sources if field_sources is not None else {}

    # Collect all dates across all sources
    all_dates = set(merged.keys())
    for source_rows in new_rows_by_source.values():
        all_dates.update(source_rows.keys())

    for date in all_dates:
        if date not in merged:
            merged[date] = {'date': date}

        row = merged[date]
        date_field_sources = field_sources.setdefault(date, {})
        sources_used = set()
        if row.get('source'):
            sources_used = set(row['source'].split('+'))

        # For each metric category, apply precedence field by field
        for metric, prio_sources in precedence.items():
            fields = METRIC_FIELDS.get(metric, [])

            for field in fields:
                existing_val = row.get(field)
                _prov = field in provisional.get(date, ()) and 'manual' in prio_sources
                _plan = _prov and field in plan.get(date, ())
                _prov_manual = None
                if _prov:
                    _prov_manual = (new_rows_by_source.get('manual', {}).get(date) or {}).get(field)
                    if date_field_sources.get(field) == 'manual':
                        date_field_sources.pop(field, None)   # an earlier provisional value: any device may replace it now

                # Try sources in priority order
                for source in prio_sources:
                    if _prov and source == 'manual':
                        continue                                  # handled as a floor below, never as the top source
                    if _prov and not _plan and _prov_manual and source == 'health_connect' and date != today_iso:
                        continue                                  # v3.10.1003: after the day ends, a typed total is only replaced by a real device (ring / watch), never by Health Connect
                    source_rows = new_rows_by_source.get(source, {})
                    if date not in source_rows:
                        continue
                    src_val = source_rows[date].get(field)
                    if not src_val:
                        continue

                    if not existing_val:
                        # Field is empty — fill it from this source
                        row[field] = src_val
                        sources_used.add(source)
                        date_field_sources[field] = source
                        break
                    else:
                        # Field already has a value — only overwrite if this is
                        # a higher-priority source than whatever ACTUALLY set
                        # it, per the field-level tracking above (not a guess
                        # from the row's combined multi-metric source string,
                        # which can't tell sleep's real source apart from
                        # steps' or HRV's on a day multiple devices touched).
                        current_source = date_field_sources.get(field)
                        current_priority = (
                            prio_sources.index(current_source)
                            if current_source in prio_sources
                            else 999  # unknown/untracked - always safely overwritable
                        )
                        new_priority = prio_sources.index(source)
                        # <= (not <): the SAME source re-reporting a field is a
                        # fresher reading of the same thing and must win. With
                        # strict < a source could never correct itself, so a
                        # wrong Health Connect sleep total (01/10/26: 13h32m)
                        # stayed forever even after the launcher was fixed.
                        if new_priority <= current_priority:
                            row[field] = src_val
                            sources_used.add(source)
                            date_field_sources[field] = source
                        break  # Don't check lower-priority sources for this field

                # Provisional manual value: floor on today, gap-filler on earlier days.
                if _prov and _prov_manual:
                    try:
                        cur = float(row.get(field) or 0); man = float(_prov_manual)
                    except (TypeError, ValueError):
                        cur, man = 0.0, 0.0
                    if _plan:
                        take = man > 0 and not row.get(field)        # a plan only fills a gap: it is never a floor over a device figure
                    else:
                        take = man > 0 and ((date == today_iso and man > cur) or not row.get(field)
                                    or (date != today_iso and date_field_sources.get(field) == 'health_connect')
                                    or (field not in date_field_sources and cur == man))
                    if take:
                        row[field] = _prov_manual
                        sources_used.add('manual')
                        date_field_sources[field] = 'manual'

        row['source'] = '+'.join(sorted(sources_used)) if sources_used else row.get('source', '')
        merged[date] = row

    return merged, field_sources


# ── Device extractors ─────────────────────────────────────────────────────────

# v3.10.964: ringconn and withings joined the list. A phone's own app/extractors/ringconn.py (outside git) kept
# winning, so repo fixes to how RingConn nights are grouped never ran there (a nap replaced Zepp's night) and the
# old withings.py went on claiming RingConn's zip. A person's own data/extractors/<device>.py still beats both.
REPO_PREFERRED_EXTRACTORS = {'health_connect', 'manual', 'ringconn', 'withings'}
BUILTIN_DEVICES = ['withings', 'ringconn', 'garmin', 'amazfit', 'health_connect', 'manual']


def load_devices_file():
    """data/devices.json -> {'custom': [names], 'retired': [names], 'patterns': [...]}."""
    try:
        with open(DEVICES_FILE, 'r', encoding='utf-8') as f:
            d = json.load(f)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def device_key(name):
    """'My Oura Ring' -> 'my_oura_ring' (the extractor file / source key)."""
    return re.sub(r'[^a-z0-9]+', '_', str(name).lower()).strip('_')


def user_extractor_keys():
    """Device keys with a .py in data/extractors/ (built-in or custom)."""
    try:
        return sorted(f[:-3] for f in os.listdir(USER_EXTRACTORS_DIR)
                      if f.endswith('.py') and not f.startswith('_'))
    except Exception:
        return []


def run_extractor(device, inbox, password=None, dry_run=False):
    """
    Run a device extractor. Returns {date: row_dict} or {} on failure.
    Extractors live in extractors/ subdirectory.
    """
    extractor_path = os.path.join(BASE, 'extractors', f'{device}.py')
    # 01/10/26 — the repo's own extractors/ folder wins when it has one for this
    # device. app/extractors/ (BASE) sits OUTSIDE the git repo, so nothing ever
    # updated it and nothing ever created the files in it for a new user (the
    # launcher's provision.sh only makes the empty folder). Shipping health_connect.py
    # in the repo and preferring it means a plain `git pull` is enough, for Pete Spence
    # and for every new install, with no hand-copy step.
    repo_extractor = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extractors', f'{device}.py')
    # Which copy wins (01/10/26): health_connect and manual always use the repo's (the phone's
    # older hand-copied one dropped fields). For withings/ringconn/amazfit the
    # extractors only ever lived in app/extractors/, OUTSIDE git, so a brand-new
    # install had none and silently got "No extractor found". They now ship in the
    # repo as a FALLBACK ONLY: an existing app/extractors/<device>.py is left in
    # charge so a working install never changes behaviour on `git pull`.
    if os.path.exists(repo_extractor) and (device in REPO_PREFERRED_EXTRACTORS or not os.path.exists(extractor_path)):
        extractor_path = repo_extractor
    # 01/10/26 — a user's own extractor in data/extractors/ beats everything (it is the
    # one place a person's own work lives, and it is backed up). It is logged every run
    # when it overrides a built-in so a stale copy can't silently hide a good one.
    user_extractor = os.path.join(USER_EXTRACTORS_DIR, f'{device}.py')
    if os.path.exists(user_extractor):
        if device in BUILTIN_DEVICES:
            log(device, 'extract', 'warn', f"Using YOUR extractor data/extractors/{device}.py instead of the built-in one")
        extractor_path = user_extractor

    if not os.path.exists(extractor_path):
        # 01/10/26 - manual entries go through manual.py / /save-manual-entry and
        # Garmin has no pipeline extractor (parser library only; use the in-app CSV
        # import). Both used to log a 'warn' "No extractor found" on EVERY sync for
        # EVERY user, which read like a broken install in the Sync log.
        log(device, 'extract', 'warn',  f"No extractor found at {extractor_path}")
        return {}

    import importlib.util
    spec = importlib.util.spec_from_file_location(f'extractors.{device}', extractor_path)
    mod  = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:
        log(device, 'extract', 'error', f"Failed to load extractor: {e}")
        return {}

    try:
        # Each extractor exposes run(inbox, password=None) → list of dicts
        rows_list = mod.run(inbox, password=password, dry_run=dry_run)
        if not rows_list:
            log(device, 'extract', 'warn', 'No data returned')
            return {}

        # Validate rows
        rows_by_date = {}
        warn_count = 0
        for row in rows_list:
            cleaned, warnings = validate_row(row, device)
            for w in warnings:
                log(device, 'validate', 'warn', w)
                warn_count += 1
            if cleaned:
                rows_by_date[cleaned['date']] = cleaned

        log(device, 'extract', 'ok',
            f"{len(rows_by_date)} days extracted" +
            (f", {warn_count} validation warnings" if warn_count else ""))
        return rows_by_date

    except Exception as e:
        log(device, 'extract', 'error', f"Extractor raised exception: {e}")
        import traceback
        traceback.print_exc()
        return {}


# ── Integrity check ───────────────────────────────────────────────────────────

def check_integrity(rows_by_date):
    """
    Check for duplicate dates and corrupted entries in combined.csv.
    Returns list of issue strings.
    """
    issues = []
    seen_dates = {}
    for date, row in rows_by_date.items():
        # Duplicate check (shouldn't happen in a dict, but catches re-imports)
        if date in seen_dates:
            issues.append(f"Duplicate date: {date}")
        seen_dates[date] = True

        # Corrupted: date key doesn't match row date field
        if row.get('date') != date:
            issues.append(f"Date mismatch: key={date} row.date={row.get('date')}")

        # Corrupted: non-numeric value in numeric field
        for field in ['weight', 'steps', 'sleep_duration', 'hr_avg']:
            val = row.get(field, '')
            if val and val != '':
                try:
                    float(val)
                except (ValueError, TypeError):
                    issues.append(f"{date}: {field}='{val}' is not numeric")

    return issues


# ── Main ──────────────────────────────────────────────────────────────────────

KNOWN_DEVICES = ['withings', 'ringconn', 'garmin', 'amazfit', 'health_connect', 'manual']

def main():
    parser = argparse.ArgumentParser(description='MaxedHealth Data Pipeline')
    parser.add_argument('--device',   help='Run specific device extractor only')
    parser.add_argument('--password', help='Password for encrypted exports (e.g. Amazfit/Zepp)')
    parser.add_argument('--dry-run',  action='store_true', help='Preview only — no files written')
    parser.add_argument('--restore',  help='Restore a backup file (path to backup CSV)')
    parser.add_argument('--check',    action='store_true', help='Run integrity check on existing combined.csv')
    args = parser.parse_args()

    print("MaxedHealth Pipeline", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    print(f"  Inbox:  {INBOX}")
    print(f"  Tables: {TABLES}")
    print()

    # ── Restore mode ──
    if args.restore:
        restore_backup(args.restore)
        return

    # ── Integrity check mode ──
    if args.check:
        existing = read_combined()
        if not existing:
            print("No combined.csv found.")
            return
        issues = check_integrity(existing)
        if issues:
            print(f"Found {len(issues)} issue(s):")
            for issue in issues:
                print(f"  ⚠ {issue}")
                log('pipeline', 'integrity', 'warn', issue)
        else:
            print(f"✓ Integrity check passed — {len(existing)} rows, no issues found")
            log('pipeline', 'integrity', 'ok', f"{len(existing)} rows checked, no issues")
        flush_log()
        return

    # ── Normal pipeline run ──
    prefs = load_prefs()
    precedence = get_precedence(prefs)
    field_sources = load_field_sources()

    # Determine which devices to run
    if args.device:
        devices = [args.device]
    else:
        # Auto-detect: run all devices that have files in inbox
        devices = []
        for device in KNOWN_DEVICES:
            # Check if inbox has any likely file for this device
            inbox_files = os.listdir(INBOX) if os.path.exists(INBOX) else []
            # Always try all known devices — extractors handle missing files gracefully
            devices.append(device)
        # user-written extractors for non-built-in devices
        for key in user_extractor_keys():
            if key not in devices:
                devices.append(key)

    if not devices:
        print("No devices to process.")
        flush_log()
        return

    # Read existing combined.csv
    existing = read_combined()
    if existing:
        log('pipeline', 'read', 'ok', f"Loaded existing combined.csv ({len(existing)} rows)")

        # Integrity check on load
        issues = check_integrity(existing)
        if issues:
            for issue in issues:
                log('pipeline', 'integrity', 'warn', issue)
            print(f"\n⚠ {len(issues)} integrity issue(s) found in existing data — see log.")

    # Run extractors
    new_rows_by_source = {}
    for device in devices:
        password = args.password if device == 'amazfit' else None
        # Also check env var
        if not password and device == 'amazfit':
            password = os.environ.get('ZEPP_PASSWORD')

        rows = run_extractor(device, INBOX, password=password, dry_run=args.dry_run)
        if rows:
            new_rows_by_source[device] = rows

    if not new_rows_by_source:
        print("\nNo new data extracted from any device.")
        print("Check that export files are in the inbox folder:")
        print(f"  {INBOX}")
        # Only archive on a full run (no --device filter) - a single-device
        # run (e.g. --device manual from a Manual Entry save) must NEVER
        # sweep the whole inbox, since it only ever looked at its own
        # extractor. Real incident (28/09/2026): a --device manual run
        # found no manual extractor, yielded nothing, then archived
        # health_connect_export.json anyway as collateral damage - that
        # day's real Health Connect export sat unprocessed in inbox/old/
        # and never made it into combined.csv, with nothing in the log
        # calling out that a genuine, unrelated file had just been silently
        # archived unread.
        if not args.dry_run and not args.device:
            archive_inbox()
        flush_log()
        return

    _old_steps = {d: (r or {}).get('steps') for d, r in existing.items()}   # rows are mutated in place by the merge, so snapshot first
    # Merge with precedence
    merged, field_sources = merge_with_precedence(existing, new_rows_by_source, precedence, field_sources,
                                                  provisional=load_provisional_manual(), today_iso=datetime.now().strftime('%Y-%m-%d'), plan=load_plan_manual())

    # v3.10.1005: say what happened to recent steps, so "my typed total was replaced" can be answered from the log
    try:
        _cut = (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d')
        for _d in sorted(merged):
            if _d < _cut: continue
            _old = _old_steps.get(_d); _new = (merged.get(_d) or {}).get('steps')
            if str(_old or '') != str(_new or '') and _new:
                _offer = ' '.join(f"{src}={(rows.get(_d) or {}).get('steps') or '-'}" for src, rows in new_rows_by_source.items() if (rows.get(_d) or {}).get('steps'))
                log('pipeline', 'steps', 'ok', f"steps {_d}: {_old or 'none'} -> {_new} (chosen: {(field_sources.get(_d) or {}).get('steps', 'unknown')}; offered: {_offer or 'nothing new'})")
    except Exception as _e:
        log('pipeline', 'steps', 'warn', f"could not summarise steps changes: {_e}")

    new_dates = len(merged) - len(existing)
    log('pipeline', 'merge', 'ok',
        f"{len(merged)} total rows ({new_dates:+d} new dates, "
        f"{len(merged)-len(existing)-new_dates} supplemented)")

    # Backup before writing
    if not args.dry_run:
        backup_files()

    # Write output
    write_combined(merged, dry_run=args.dry_run, existing_count=len(existing))

    # Persist field-level source attribution - only after a real (non-dry-run)
    # write, so a dry-run preview never mutates state that a real run would rely on
    if not args.dry_run:
        save_field_sources(field_sources)
        log('pipeline', 'field_sources', 'ok', f"Saved attribution for {len(field_sources)} date(s)")

    # Archive processed inbox files to data/inbox/old/ - same guard as the
    # "no new data" branch above: only a full run (no --device filter) may
    # sweep the whole inbox, since a single-device run only ever looked at
    # its own extractor and has no business archiving every other device's
    # untouched export.
    if not args.dry_run and not args.device:
        archive_inbox()

    if not args.dry_run:
        print(f"\n✓ Done. Import {COMBINED} in the MaxedHealth app → Import tab.")

    flush_log()


def archive_inbox():
    """
    Move all files and folders from inbox to inbox/old/ after a successful run.
    Creates inbox/old/ if needed. Logs each move. Leaves files in place on error.
    """
    old_dir = os.path.join(INBOX, 'old')
    os.makedirs(old_dir, exist_ok=True)

    moved = 0
    for item in os.listdir(INBOX):
        if item == 'old':
            continue  # Never move the old/ folder itself
        if item == 'manual_entry.json':
            # 01/10/26 — the typed-in corrections are the record of what the person
            # overruled. Archiving them meant a correction saved while a sync was
            # running was moved away before it was ever applied, and the device value
            # came back ("overwritten again"). They stay in place and are re-applied
            # (manual is always first) on every run.
            continue
        src = os.path.join(INBOX, item)
        dst = os.path.join(old_dir, item)

        # If destination already exists, add timestamp suffix
        if os.path.exists(dst):
            ts = datetime.now().strftime('%Y%m%d_%H%M%S')
            name, ext = os.path.splitext(item)
            dst = os.path.join(old_dir, f"{name}_{ts}{ext}")

        try:
            shutil.move(src, dst)
            log('pipeline', 'archive', 'ok', f"Moved {item} → inbox/old/")
            moved += 1
        except Exception as e:
            log('pipeline', 'archive', 'warn', f"Could not move {item}: {e}")
            print(f"  [warn] Could not archive {item}: {e}", file=sys.stderr)

    if moved:
        print(f"  [archive] {moved} item(s) moved to inbox/old/")

    group_old_by_month()
    trim_inbox_old()


MONTH_DIR_RE = re.compile(r'^\d{4}-\d{2}$')


def group_old_by_month():
    """
    19/12/26 (Pete: inbox/old was hard to use, 3,000+ loose items): file every loose item in
    inbox/old/ into a YYYY-MM folder chosen by its own modified date. Nothing is deleted and
    nothing is renamed (a name clash gets a timestamp suffix, same as archive_inbox). Runs after
    every archive, so the existing pile is tidied on the next full update with no extra command.
    """
    old_dir = os.path.join(INBOX, 'old')
    if not os.path.isdir(old_dir):
        return 0
    grouped = 0
    for item in os.listdir(old_dir):
        path = os.path.join(old_dir, item)
        if os.path.isdir(path) and MONTH_DIR_RE.match(item):
            continue
        try:
            month = datetime.fromtimestamp(os.path.getmtime(path)).strftime('%Y-%m')
            mdir = os.path.join(old_dir, month)
            os.makedirs(mdir, exist_ok=True)
            dst = os.path.join(mdir, item)
            if os.path.exists(dst):
                name, ext = os.path.splitext(item)
                dst = os.path.join(mdir, f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}")
            shutil.move(path, dst)
            grouped += 1
        except Exception as e:
            log('pipeline', 'group', 'warn', f"Could not file {item} by month: {e}")
    if grouped:
        log('pipeline', 'group', 'ok', f"Filed {grouped} item(s) in inbox/old/ into month folders")
        print(f"  [archive] {grouped} item(s) in inbox/old/ filed into month folders")
    return grouped


def trim_inbox_old():
    """
    Delete items in inbox/old/ older than INBOX_OLD_RETENTION_DAYS (by each item's own modified date).
    Items live in YYYY-MM folders (see group_old_by_month); a month folder is removed once it is empty.
    Loose items from before the month folders are still handled. A dated export folder
    (e.g. HEALTH_DATA_20260803_140813/) is removed as a whole once its own mtime crosses the cutoff.
    """
    old_dir = os.path.join(INBOX, 'old')
    if not os.path.exists(old_dir):
        return
    cutoff = datetime.now().timestamp() - (INBOX_OLD_RETENTION_DAYS * 24 * 3600)
    removed = 0

    def drop(path):
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    for item in os.listdir(old_dir):
        path = os.path.join(old_dir, item)
        try:
            if os.path.isdir(path) and MONTH_DIR_RE.match(item):
                for child in os.listdir(path):
                    cp = os.path.join(path, child)
                    try:
                        if os.path.getmtime(cp) < cutoff:
                            drop(cp); removed += 1
                    except Exception as e:
                        log('pipeline', 'trim', 'warn', f"Could not remove {item}/{child}: {e}")
                if not os.listdir(path):
                    os.rmdir(path)
            elif os.path.getmtime(path) < cutoff:
                drop(path); removed += 1
        except Exception as e:
            log('pipeline', 'trim', 'warn', f"Could not remove {item}: {e}")
    if removed:
        log('pipeline', 'trim', 'ok', f"Removed {removed} item(s) from inbox/old/ older than {INBOX_OLD_RETENTION_DAYS} days")
        print(f"  [trim] {removed} item(s) older than {INBOX_OLD_RETENTION_DAYS} days removed from inbox/old/")


if __name__ == '__main__':
    main()
