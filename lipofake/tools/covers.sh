#!/bin/bash
# Frames for the 3 Lipo-C FAKE covers, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg c261223_003158 300.5; g cups c261223_003158 295.5
cp assets/img/src/p000612.jpg "$T/front.jpg"; cp assets/img/c_email.jpg "$T/email.jpg"
g s1bg c261223_023708 0.9; g s1a c261223_023708 17.5; g s1c c261223_023708 92.0
g s2bg c261223_003158 405.3; g s2a c261223_003158 412.0; g s2c c261223_003158 237.0; cp assets/img/c_sachet.jpg "$T/sachet.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
