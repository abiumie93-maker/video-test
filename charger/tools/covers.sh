#!/bin/bash
# Frames for the charger cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g face c261218_160936 66.5
g box c261218_161749 1.0; g lab c261218_161927 0.5; g green h1218 2.0
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
