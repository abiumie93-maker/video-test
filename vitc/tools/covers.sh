#!/bin/bash
# Frames for the 3 Narinar LIPO-C covers, then render covers/VITC_*_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
# faces
g f1 c1213_181542 90.0; g f2 c1213_181641 10.0; g f3 c1213_181826 60.0
# polaroids
g bed c1210_214735 3.0; g cast c1211_000425 1.0; g walk c1211_125309 8.0 "crop=1080:1300:0:300"
g box c1213_182353 1.2; g sachet c1213_182408 2.0; g drink c1213_181556 2.0
cp assets/img/art_keys.jpg "$T/keys.jpg"; g open c1213_182401 1.5
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
