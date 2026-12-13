#!/bin/bash
# Frames for the 4 deck covers, then render covers/DECK_*_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
# faces
g f1 e1108_122437 9.0; g f2 c1213_125340 8.8; g f3 e1108_122437 82.5; g f4 c1213_125340 116.0
# polaroids
g count e1108_122437 25.0 "crop=1080:1200:0:720"; g chairs c1007_230638 2.0; g lepak c1007_230739 12.0
g night e0917_002816 48.0 "crop=1080:1000:0:920"; g install h0917 10.0; g done c0916_230142 1.0
g rain e1108_122437 91.0 "crop=1080:1200:0:720"; g mop c1012_205413 14.0; g shine c1012_205450 3.0
g edge c0917_185414 1.0; g trims c1213_125554 14.0; g corner c1213_125554 38.0
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
