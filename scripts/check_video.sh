#!/usr/bin/env bash
# check_video.sh — the "gate" for a finished film.
# Usage: bash check_video.sh your-film.mp4
# What it checks:
#   1. The film opens and tells you its length and size.
#   2. Black frames: how many fully-black frames are in the film (must be 0).
#   3. Loudness: how loud it sounds (aim for about -16 LUFS),
#      and the loudest single moment ("true peak", must stay below -1 dB).
# Needs: ffmpeg and ffprobe installed (both free).
# If a check fails, fix the film — do not share it yet.
set -e
FILE="$1"
if [ -z "$FILE" ]; then
  echo "Usage: bash check_video.sh your-film.mp4"
  exit 1
fi
echo "== File =="
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -of default=noprint_wrappers=1 "$FILE"
echo "== Black frames (must be 0) =="
ffmpeg -v info -i "$FILE" -vf "blackdetect=d=0.1:pic_th=0.98:pix_th=0.10" \
  -an -f null - 2>&1 | grep -c black_start || true
echo "(If the number above is 0, there are no black frames. Good.)"
echo "== Loudness (aim: about -16 LUFS, true peak below -1 dB) =="
ffmpeg -i "$FILE" -vn -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json \
  -f null - 2>&1 | tail -12
