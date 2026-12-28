#!/bin/bash
# bash tools/fin.sh v1 TIMBANG_1_Journey  -> renders/<NAME>.mp4 (render + mix: voice + SFX, NO music by default for TikTok beg kuning; MUSIC: NOMUSIC= bash tools/fin.sh ...)
set -e
cd "$(dirname "$0")/.."
V=$1; NAME=$2
mkdir -p renders
npx hyperframes@0.9.79 render "$V" --quality delivery -o "renders/work_$V.mp4" > "renders/log_$V.txt" 2>&1 </dev/null
NOMUSIC=${NOMUSIC-1} python3 tools/mix.py "$V" "renders/work_$V.mp4" "renders/$NAME.mp4" </dev/null
rm -f "renders/work_$V.mp4"
# safety limiter: AAC can overshoot on bass-heavy SFX (v3 hit +1.3 dBFS at 0.5 s); re-encode from mix.wav with a -3.6 dB ceiling
ffmpeg -hide_banner -nostdin -y -loglevel error -i "renders/$NAME.mp4" -i "$V/mix.wav" -map 0:v -map 1:a -c:v copy \
  -af "alimiter=limit=0.66:attack=3:release=60:level=disabled,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart "renders/lim_$V.mp4"
mv "renders/lim_$V.mp4" "renders/$NAME.mp4"
ffmpeg -hide_banner -nostdin -i "renders/$NAME.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '
echo " $NAME done"
