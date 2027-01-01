#!/bin/bash
# Frames/photos for the Monkeys Canopy vlog covers, then render covers/*.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -q:v 2 "$T/$1.jpg" </dev/null; }
g fw s270101_000952 30.0; g dino c261231_204008 16.5; g climb c261231_114401 16.0; g cafe c261231_195324 3.0; g drone dr_aerial_l 2.5
ffmpeg -v error -y -ss 44.0 -i raw/VID_20261230_211433.mp4 -frames:v 1 -q:v 1 "$T/tl.jpg" </dev/null  # family dinner time-lapse (cover bg)
cp assets/img/IMG_261230_180648.jpg "$T/bg.jpg"; cp assets/img/IMG_261231_200853.jpg "$T/bg2.jpg"
cp assets/img/IMG_261230_191401.jpg "$T/pool.jpg"; cp assets/img/fb_54482.jpg "$T/aerial.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
