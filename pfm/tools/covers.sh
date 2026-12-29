#!/bin/bash
# Frames for the Republika perfume cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg c261229_094158 42.4; g bottle c261229_094026 13.6; g spray c261229_094455 3.2
cp assets/img/r_citrus.jpg "$T/review.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
