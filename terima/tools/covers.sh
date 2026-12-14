#!/bin/bash
# Frames for the covers (thank-you + POV video), then render covers/*_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
# faces
g f1 c1211_192843 88.6 "crop=760:1350:160:40,scale=1080:1920"; g f2 c1210_151704 1.0
# polaroids
g wife c1210_222513 66.0 "crop=760:1000:0:300"; g ot c1210_151704 3.0 "crop=1080:1300:0:150"; g nurse c1210_160428 20.0
g ot2 c1210_160655 3.0 "crop=1080:1300:0:450"; g walk c1211_125309 1.0 "crop=1080:1300:0:150"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
