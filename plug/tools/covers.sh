#!/bin/bash
# Background + insets from the footage -> covers/Plug3Pin_Cover.jpg
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
ffmpeg -v error -y -ss 101.5 -i assets/footage/a.mp4 -frames:v 1 -q:v 2 $T/bg.jpg     # 67W charger + 3 pin converter in hand
cp assets/img/eu.jpg $T/ot.jpg; cp assets/img/wall.jpg $T/epi.jpg; cp assets/img/phone.jpg $T/bed.jpg
node tools/covers.cjs $T covers
rm -rf $T
