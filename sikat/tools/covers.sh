#!/bin/bash
# Frames for the sikat cover, then render covers/SIKAT_*_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g face m 177.6; g oil p123448 1.0; g light m 160.0; g pins p123514 0.6
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
