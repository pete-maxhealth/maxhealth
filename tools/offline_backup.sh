#!/data/data/com.termux/files/usr/bin/bash
# MaxedHealth full offline backup (Pete, 22 Nov 2026).
# One tar.gz with everything needed to rebuild the phone's MaxedHealth setup:
#   system/  crontab, mh_*.sh scripts, mhstart, Termux boot scripts
#   root/    the whole maxhealth folder (app, extractors, data/tables, data/backup, data/inbox)
#   app.bundle  a git bundle of the app repo (full history, restorable with git clone)
# NOT included (by design, keep these separately offline): the release keystore, its passwords,
#   Cloudflare Worker secrets and KV export, GitHub secrets, the launcher project.
# Usage: bash tools/offline_backup.sh [--encrypt] [--with-archive] [--out DIR]
#   --encrypt       protect the archive with a passphrase (openssl AES-256), asked for twice
#   --with-archive  also include data/archive (processed wearable exports; can be large)
# Test overrides: MH_ROOT MH_HOME MH_PREFIX MH_OUT MH_PASS (passphrase, tests only)
set -u
HOME_DIR="${MH_HOME:-$HOME}"
PREFIX_DIR="${MH_PREFIX:-${PREFIX:-}}"
ROOT="${MH_ROOT:-/storage/emulated/0/maxhealth}"
OUT="${MH_OUT:-}"
ENCRYPT=0; ARCHIVE=0
while [ $# -gt 0 ]; do
  case "$1" in
    --encrypt) ENCRYPT=1 ;;
    --with-archive) ARCHIVE=1 ;;
    --out) shift; OUT="$1" ;;
    *) echo "Unknown option: $1"; exit 2 ;;
  esac; shift
done
[ -d "$ROOT" ] || { echo "Cannot find $ROOT"; exit 1; }
if [ -z "$OUT" ]; then
  if [ -d "$HOME_DIR/storage/downloads" ]; then OUT="$HOME_DIR/storage/downloads"; else OUT="/storage/emulated/0/Download"; fi
fi
mkdir -p "$OUT" || { echo "Cannot write to $OUT"; exit 1; }

STAMP="$(date +%Y%m%d_%H%M%S)"
NAME="maxhealth_offline_$STAMP"
WORK="$(mktemp -d)"; trap 'rm -rf "$WORK"' EXIT
STAGE="$WORK/$NAME"; mkdir -p "$STAGE/system/boot"
MISSING=""

# 1. System bits
if command -v crontab >/dev/null 2>&1 && crontab -l > "$STAGE/system/crontab.txt" 2>/dev/null && [ -s "$STAGE/system/crontab.txt" ]; then :; else rm -f "$STAGE/system/crontab.txt"; MISSING="$MISSING crontab"; fi
for f in mh_watchdog.sh mh_autoupdate.sh; do
  if [ -f "$HOME_DIR/$f" ]; then cp -p "$HOME_DIR/$f" "$STAGE/system/$f"; else MISSING="$MISSING $f"; fi
done
if [ -n "$PREFIX_DIR" ] && [ -f "$PREFIX_DIR/bin/mhstart" ]; then cp -p "$PREFIX_DIR/bin/mhstart" "$STAGE/system/mhstart"; else MISSING="$MISSING mhstart"; fi
if [ -d "$HOME_DIR/.termux/boot" ]; then cp -p "$HOME_DIR"/.termux/boot/* "$STAGE/system/boot/" 2>/dev/null; else MISSING="$MISSING termux-boot"; fi

# 2. The whole maxhealth tree (without .git, caches, other backups' archives unless asked)
mkdir -p "$STAGE/root"
EXCL="--exclude=.git --exclude=__pycache__ --exclude=node_modules"
[ "$ARCHIVE" = 1 ] || EXCL="$EXCL --exclude=data/archive"
( cd "$ROOT" && tar $EXCL -cf - . ) | ( cd "$STAGE/root" && tar -xf - )

# 3. App repo as a git bundle (full history)
APP="$ROOT/app/maxhealth"
if [ -d "$APP/.git" ] && command -v git >/dev/null 2>&1; then
  git -C "$APP" bundle create "$STAGE/app.bundle" --all >/dev/null 2>&1 || MISSING="$MISSING app.bundle"
  git -C "$APP" rev-parse HEAD > "$STAGE/app_commit.txt" 2>/dev/null
else MISSING="$MISSING app.bundle"; fi

# 4. Manifest, restore notes, checksums
VER="$(grep -o 'APP_VERSION *= *"[^"]*"' "$APP/maxhealth.html" 2>/dev/null | head -1)"
{ echo "MaxedHealth offline backup $STAMP"; echo "App: ${VER:-unknown}"; echo "Archive data included: $([ "$ARCHIVE" = 1 ] && echo yes || echo no)"
  echo "Not found on this phone (so not saved):${MISSING:- none}"; } > "$STAGE/MANIFEST.txt"
cat > "$STAGE/RESTORE.txt" <<'EOF'
Restoring MaxedHealth on a phone (Termux)
1. Install Termux and Termux:Boot, run termux-setup-storage, pkg install git python cronie termux-services.
2. Unpack:  tar -xzf maxhealth_offline_*.tar.gz   (if it ends .enc: openssl enc -d -aes-256-cbc -pbkdf2 -in FILE.enc | tar -xz)
3. Copy root/ to /storage/emulated/0/maxhealth/   (cp -a root/. /storage/emulated/0/maxhealth/)
   The app folder has no .git: either  git clone app.bundle app/maxhealth  (full history) and copy over, or just run mh_autoupdate.sh once online.
4. Copy system/mh_watchdog.sh and system/mh_autoupdate.sh to ~, system/mhstart to $PREFIX/bin, system/boot/* to ~/.termux/boot/, chmod +x them all.
5. Put the schedule back:  crontab system/crontab.txt
6. Start it:  mhstart
Your health data lives in root/data/tables. Keep this file offline: it holds personal health data.
Not in this archive: release keystore and passwords, Cloudflare Worker secrets and KV export, GitHub secrets, the launcher project.
EOF
( cd "$WORK" && find "$NAME" -type f ! -name SHA256SUMS.txt -print0 | xargs -0 sha256sum > "$STAGE/SHA256SUMS.txt" )

# 5. Pack (and optionally encrypt)
TAR="$WORK/$NAME.tar.gz"
( cd "$WORK" && tar -czf "$TAR" "$NAME" ) || { echo "Packing failed"; exit 1; }
FINAL="$OUT/$NAME.tar.gz"
if [ "$ENCRYPT" = 1 ]; then
  command -v openssl >/dev/null 2>&1 || { echo "openssl missing: pkg install openssl-tool"; exit 1; }
  FINAL="$FINAL.enc"
  if [ -n "${MH_PASS:-}" ]; then openssl enc -aes-256-cbc -pbkdf2 -salt -pass env:MH_PASS -in "$TAR" -out "$FINAL" || exit 1
  else openssl enc -aes-256-cbc -pbkdf2 -salt -in "$TAR" -out "$FINAL" || exit 1; fi
else cp "$TAR" "$FINAL"; fi
SIZE="$(du -h "$FINAL" | cut -f1)"
echo "Backup written: $FINAL ($SIZE)"
echo "Not found and so not saved:${MISSING:- none}"
echo "Copy it off the phone and store it offline. Keystore, Cloudflare and GitHub secrets are separate."
