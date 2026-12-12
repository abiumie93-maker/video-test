#!/bin/bash
# Frames for the 3 timbang covers, then render covers/TIMBANG_N_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g wk wk 5.0; g fw fw 3.2; g u24b u24 135.5; g hw hw 82.8; g hw2 hw 47; g pu pu1 14; g md md 1.2
g w0813 w0813 1.5; g sg sg 13; g app u24 117.0 "scale=1404:2496,crop=1080:1920:162:0"
cp assets/img/w1212_f.jpg "$T/w1212.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
