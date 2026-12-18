#!/bin/bash
# demucs vocals -> assets/a_<key>.wav (the export's CapCut music bed removed; original kept in assets/sep/orig_a_<key>.wav),
# then re-transcribe the clean voice -> assets/tr_<key>.json.   bash tools/vox.sh <key> ...
cd "$(dirname "$0")/.."
for k in "$@"; do v=assets/sep/htdemucs/a_$k/vocals.wav
  [ -s "$v" ] || { echo "no vocals for $k"; continue; }
  [ -s assets/sep/orig_a_$k.wav ] || cp assets/a_$k.wav assets/sep/orig_a_$k.wav
  ffmpeg -v error -y -i "$v" -ac 2 -ar 48000 assets/a_$k.wav
  ffmpeg -v error -y -i assets/a_$k.wav -ac 1 -ar 16000 assets/a16_$k.wav
  npx hyperframes@0.9.79 transcribe assets/a16_$k.wav --model medium --language ms >/dev/null 2>&1 && mv assets/transcript.json assets/tr_$k.json && echo "vox $k"
done
