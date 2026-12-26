#!/bin/bash
# Frames for the JisuLife cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg c261226_221516 19.0; g cu c261226_221516 3.0; g box c261226_221839 6.0; g lan c261226_221647 1.0
g gift main 12.0; g wow main 151.8; g pull main 151.0
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
