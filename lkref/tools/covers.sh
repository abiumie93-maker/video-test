#!/bin/bash
# Frames for the Lipo-Kids cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg main 153.0; g baby lv26 18.0; g neb c260806_112825 6.0; g now lv26 55.0
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
