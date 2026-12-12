#!/bin/bash
# raw/ -> assets/footage/<name>.mp4  (H.264 1080x1920 30fps, keyframe every 1 s, silent)
cd "$(dirname "$0")/.."
c(){ ffmpeg -v error -y -nostdin -i "raw/$1" -vf "${3:-null},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" \
     -c:v libx264 -preset fast -crf 18 -g 30 -an "assets/footage/$2.mp4" && echo "$2 ok"; }
c 2024-07-11-220525174.mp4 u24 &
c 2025-07-30-184715424.mp4 hw &
c 2025-10-31-183757425.mp4 sg &
c VID_20250813_185258.mp4 w0813 &
c VID_20250823_160635.mp4 w0823 &
c VID_20250905_001059.mp4 w0905 &
wait
c VID_20251031_185352.mp4 w1031 &
c VID_20251109_113106.mp4 w1109 transpose=1 &
c VID_20251110_202446.mp4 w1110 &
c VID_20251116_230314.mp4 w1116 &
c VID_20260218_152452.mp4 w0218 &
c HnVideoEditor_2026_12_12_131134930.mp4 w1212 &
wait
c VID_20260722_071358.mp4 pu1 &
c VID_20260722_073557.mp4 pu2 &
c VID_20261028_090134.mp4 fw &
c VID_20261028_104721.mp4 md &
c VID_20261102_142943.mp4 wk &
c VID_20251110_202457.mp4 w1110b &
wait
