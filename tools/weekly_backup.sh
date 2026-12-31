#!/data/data/com.termux/files/usr/bin/bash
# Weekly locked backup (Pete, 31 Dec 2026). Uses tools/offline_backup.sh --encrypt and writes to a folder that a sync app can copy to Drive.
# No Google Cloud project, sign-in or rclone: this script never uploads anything itself.
#   bash tools/weekly_backup.sh --setup   once: choose the password (typed hidden, kept only on this phone) and schedule it
#   bash tools/weekly_backup.sh           what the schedule runs: makes a backup only if the last good one is 6 days old or more
#   bash tools/weekly_backup.sh --now     make one straight away
# Test overrides: MH_ROOT MH_HOME MH_PREFIX MH_OUT MH_PASS_NEW
set -u
export PREFIX="${PREFIX:-/data/data/com.termux/files/usr}"; export PATH="$PATH:$PREFIX/bin"
HOME_DIR="${MH_HOME:-$HOME}"
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${MH_OUT:-/storage/emulated/0/MaxedHealthBackups}"
PASSFILE="$HOME_DIR/.mh_backup_pass"
STAMPFILE="$HOME_DIR/.mh_backup_last"
LOG="$HOME_DIR/mh_backup.log"
KEEP=4
say() { echo "$1"; echo "$(date '+%F %T') $1" >> "$LOG"; }
fail() { say "BACKUP FAILED: $1"; command -v termux-notification >/dev/null 2>&1 && timeout 10 termux-notification --title "MaxedHealth backup failed" --content "$1" >/dev/null 2>&1; exit 1; }

if [ "${1:-}" = "--setup" ]; then
  command -v openssl >/dev/null 2>&1 || fail "openssl is missing: pkg install openssl-tool"
  if [ -n "${MH_PASS_NEW:-}" ]; then P1="$MH_PASS_NEW"; P2="$MH_PASS_NEW"
  else
    echo "Choose a backup password (12 characters or more). Write it down somewhere that is NOT this phone."
    read -r -s -p "Password: " P1; echo; read -r -s -p "Same again: " P2; echo
  fi
  [ "$P1" = "$P2" ] || fail "the two passwords did not match"
  [ "${#P1}" -ge 12 ] || fail "use 12 characters or more"
  ( umask 077; printf '%s' "$P1" > "$PASSFILE" ); chmod 600 "$PASSFILE"
  command -v crontab >/dev/null 2>&1 || fail "crontab is missing: pkg install cronie"
  LINE="17 * * * * bash $HERE/weekly_backup.sh >/dev/null 2>&1"   # hourly check, so a phone that was off catches up
  CUR="$(crontab -l 2>/dev/null)"
  if ! printf '%s\n' "$CUR" | grep -qF "weekly_backup.sh"; then
    { [ -n "$CUR" ] && printf '%s\n' "$CUR"; printf '%s\n' "$LINE"; } | crontab - || fail "could not add the schedule"
  fi
  say "Set up. Backups go to $OUT"
  set -- --now
fi

[ -s "$PASSFILE" ] || fail "no password yet: run bash tools/weekly_backup.sh --setup"
if [ "${1:-}" != "--now" ] && [ -f "$STAMPFILE" ]; then
  LAST="$(cat "$STAMPFILE" 2>/dev/null)"; case "$LAST" in ''|*[!0-9]*) LAST=0 ;; esac
  [ $(( $(date +%s) - LAST )) -lt 518400 ] && exit 0
fi
mkdir -p "$OUT" || fail "cannot write to $OUT"
RESULT="$(MH_PASS="$(cat "$PASSFILE")" bash "$HERE/offline_backup.sh" --encrypt --out "$OUT" 2>&1)" || fail "$(printf '%s' "$RESULT" | tail -1)"
NEW="$(ls -1t "$OUT"/maxhealth_offline_*.tar.gz.enc 2>/dev/null | head -1)"
[ -n "$NEW" ] || fail "no backup file was written"
# prove it opens with the saved password before counting it
openssl enc -d -aes-256-cbc -pbkdf2 -pass "file:$PASSFILE" -in "$NEW" 2>/dev/null | tar -tz >/dev/null 2>&1 || fail "the new backup would not open"
date +%s > "$STAMPFILE"
ls -1t "$OUT"/maxhealth_offline_*.tar.gz.enc | tail -n +$((KEEP+1)) | while IFS= read -r OLD; do rm -f "$OLD"; done
say "Backup OK: $(basename "$NEW") ($(du -h "$NEW" | cut -f1))"
