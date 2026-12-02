#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-base}"
mkdir -p evidence
exec > >(tee evidence/install-blender-ffmpeg.log) 2>&1
START_EPOCH="$(date +%s)"
VERSION="4.0.2"
ARCHIVE="blender-${VERSION}-linux-x64.tar.xz"
BASE_URL="https://download.blender.org/release/Blender4.0"
ARCHIVE_PATH="$RUNNER_TEMP/$ARCHIVE"
CHECKSUM_PATH="$RUNNER_TEMP/blender-${VERSION}.sha256"
INSTALL_ROOT="$RUNNER_TEMP/blender-${VERSION}-linux-x64"
BLENDER_BIN="$INSTALL_ROOT/blender"

echo "BLENDER_CI_INSTALL_BEGIN version=$VERSION mode=$MODE"
echo "Official source: $BASE_URL/$ARCHIVE"
curl --fail --location --retry 3 --retry-all-errors "$BASE_URL/$ARCHIVE" --output "$ARCHIVE_PATH"
curl --fail --location --retry 3 --retry-all-errors "$BASE_URL/blender-${VERSION}.sha256" --output "$CHECKSUM_PATH"

EXPECTED_LINE="$(grep -E "[[:space:]]\\*?${ARCHIVE}$" "$CHECKSUM_PATH" || true)"
if [[ -z "$EXPECTED_LINE" ]]; then
  echo "BLENDER_OFFICIAL_CHECKSUM_ENTRY_MISSING:$ARCHIVE"
  cat "$CHECKSUM_PATH"
  exit 71
fi
printf '%s\n' "$EXPECTED_LINE" | tee evidence/blender-official-sha256.txt
printf '%s\n' "$EXPECTED_LINE" | sed "s|$ARCHIVE|$ARCHIVE_PATH|" | sha256sum --check -
sha256sum "$ARCHIVE_PATH" | tee evidence/blender-sha256.txt
stat --printf='BLENDER_ARCHIVE_SIZE_BYTES=%s\n' "$ARCHIVE_PATH" | tee evidence/blender-archive-size.txt

tar -xJf "$ARCHIVE_PATH" -C "$RUNNER_TEMP"
test -x "$BLENDER_BIN" || { echo "BLENDER_EXECUTABLE_MISSING:$BLENDER_BIN"; exit 72; }
"$BLENDER_BIN" --version | tee evidence/blender-version.txt
"$BLENDER_BIN" -b --factory-startup --python-expr "import numpy; print('BLENDER_NUMPY_OK', numpy.__version__)" 2>&1 | tee evidence/blender-python-smoke.log

sudo apt-get update -y
if [[ "$MODE" == "eevee" ]]; then
  sudo apt-get install -y --no-install-recommends ffmpeg xvfb libgl1-mesa-dri libegl1
else
  sudo apt-get install -y --no-install-recommends ffmpeg
fi
ffmpeg -version | sed -n '1p' | tee evidence/ffmpeg-version.txt
ffmpeg -buildconf 2>&1 | tee evidence/ffmpeg-buildconf.txt
if grep -q -- '--enable-libx264' evidence/ffmpeg-buildconf.txt; then
  echo "FFMPEG_LIBX264=present"
else
  echo "FFMPEG_LIBX264=not-detected"
fi | tee evidence/ffmpeg-license-classification.txt
python3 --version | tee evidence/runner-python-version.txt

END_EPOCH="$(date +%s)"
DURATION="$((END_EPOCH - START_EPOCH))"
printf '%s\n' "$DURATION" | tee evidence/install-duration-seconds.txt
echo "BLENDER_CI_INSTALL_OK version=$VERSION duration_seconds=$DURATION"
echo "BLENDER_BIN=$BLENDER_BIN" >> "$GITHUB_ENV"
