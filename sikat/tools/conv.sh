#!/bin/bash
# raw -> assets/footage/*.mp4 (1080x1920 30fps -g 30, silent) + assets/a_m.wav (voice of the main talking clip)
cd "$(dirname "$0")/.."
c(){ ffmpeg -hide_banner -nostdin -y -loglevel error -i "raw/$1" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -preset fast -crf 18 -g 30 -pix_fmt yuv420p -an "assets/footage/$2.mp4"; }
c VID_20261213_123204.mp4 m
ffmpeg -hide_banner -nostdin -y -loglevel error -i raw/VID_20261213_123204.mp4 -vn -ac 2 -ar 48000 assets/a_m.wav
ffmpeg -hide_banner -nostdin -y -loglevel error -i assets/a_m.wav -ac 1 -ar 16000 assets/a16_m.wav
for f in raw/VID_20261213_123[2-6]*.mp4; do n=$(basename $f .mp4 | cut -d_ -f3); [ $n = 123204 ] || c $(basename $f) p$n; done
