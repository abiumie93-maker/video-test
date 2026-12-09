#!/bin/bash
# One song -> one vertical TikTok clip.
#   tools/clip.sh <src.mp4> <start s> <end s> "<song title>" <out.mp4> ["<subtitle>"]
# Layout 1080x1920: blurred+darkened copy of the shot as background, full 16:9 frame (1080x608) in the middle,
# "KOMPANG 5 BERADIK" + song title on top (whole clip), follow card @kompang5beradik_official over the last 5 s.
# Audio: the original live performance, fade in/out, loudnorm -14 LUFS.
set -e
SRC=$1; A=$2; B=$3; TITLE=$4; OUT=$5; SUB=${6:-}
HERE=$(cd "$(dirname "$0")" && pwd)
TMP=$(mktemp -d)
node "$HERE/cards.js" "$TMP" "$TITLE" "$SUB"
D=$(python3 -c "print(round($B-$A,3))")
F0=$(python3 -c "print(round($D-5,3))")
AO=$(python3 -c "print(round($D-1.2,3))")
ffmpeg -v error -y -ss "$A" -t "$D" -i "$SRC" -loop 1 -t "$D" -i "$TMP/title.png" -loop 1 -t "$D" -i "$TMP/follow.png" -filter_complex "
[0:v]fps=30,split[a][b];
[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12:2,eq=brightness=-0.10:saturation=1.1,scale=1080:1920[bg];
[b]scale=1240:698,crop=1080:698[fg];
[bg][fg]overlay=0:611[v1];
[1:v]format=rgba,fade=in:st=0.2:d=0.5:alpha=1[t];
[v1][t]overlay=0:0[v2];
[2:v]format=rgba,fade=in:st=$F0:d=0.5:alpha=1[f];
[v2][f]overlay=0:0,format=yuv420p[v]" \
 -map "[v]" -map 0:a -af "afade=in:d=0.3,afade=out:st=$AO:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 \
 -c:v libx264 -preset veryfast -crf 20 -maxrate 12M -bufsize 24M -c:a aac -b:a 192k -movflags +faststart "$OUT"
rm -r "$TMP"
echo "OK $OUT $D s"
