#!/bin/bash
# Frames for the 3 pembalut buku covers, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g fa c261222_154727 55.0; g fb c261222_161831 0.6; g fc c261222_161831 35.6
cp assets/img/lab_161101.jpg "$T/lab.jpg"; g hand c261222_155225 50.0; g green c261222_154520 3.0; g bm c261222_155225 64.0; g stack c261222_161831 5.2
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
