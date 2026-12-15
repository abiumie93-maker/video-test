#!/bin/bash
# Frames for the 6 lipo6 covers, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
# faces
g k1 e1107_125353 113.6; g k2 e1223_205447 16.1; g k3 e0511_205554 2.0
g c1 e0617_131552 79.0; g c2 e0617_184503 47.5; g c3 e0617_180539 34.4
# polaroids
g gula e1107_125353 15.0; g cup e1107_125353 46.0; g girl c250312_163524 1.0
g box c261215_212225 1.0; g picky c250312_163642 8.0; g dad c250215_144351 1.0
g k3s e0511_205554 13.0; g ksachet c261215_212203 1.0; g csachet c260616_080644 6.0
g lipo p4 4.5; g cclose e0617_150952 4.0; g hotel c261213_181556 2.0
g pour e0617_180539 6.0; g cupc e0617_180539 9.0; g drinkc e0617_180539 48.0
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
