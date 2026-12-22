#!/bin/bash
# Frames for the Lipo-C ORI vs FAKE cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg c261223_003158 300.5; g cups c261223_003158 295.5
cp assets/img/src/p000612.jpg "$T/front.jpg"; cp assets/img/c_email.jpg "$T/email.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
