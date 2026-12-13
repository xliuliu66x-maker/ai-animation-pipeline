#!/usr/bin/env bash
# Stitch accepted 5s clips into one video with the original audio track.
# Usage: ./stitch_clips.sh clips_dir song.mp3 output.mp4
set -euo pipefail
DIR="$1"; AUDIO="$2"; OUT="$3"
LIST="$(mktemp)"
for f in "$DIR"/*.mp4; do echo "file '$(realpath "$f")'" >> "$LIST"; done
ffmpeg -y -f concat -safe 0 -i "$LIST" -i "$AUDIO" \
  -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest "$OUT"
rm -f "$LIST"
echo "Wrote $OUT"
