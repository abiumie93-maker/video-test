#!/bin/bash
# Frames for the Hetch vacuum cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg vc 30.4; g nozzle va 77.0
cp assets/img/tank.jpg "$T/tank.jpg"; cp assets/img/carpet.jpg "$T/carpet.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
