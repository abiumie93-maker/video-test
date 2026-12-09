#!/bin/bash
# Grab the clean background frame + insets from the footage and render covers/MEJA_Cover.jpg.
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
ffmpeg -v error -y -ss 3   -i assets/footage/c152816.mp4 -frames:v 1 -q:v 2 $T/bg.jpg      # Quran on the tilted top, prayer corner
ffmpeg -v error -y -ss 8.5 -i assets/footage/c004fast.mp4 -frames:v 1 -q:v 2 $T/box.jpg    # unboxing: the box
ffmpeg -v error -y -ss 0.4 -i assets/footage/c152135.mp4 -frames:v 1 -q:v 2 $T/tilt.jpg    # hand tilting the top
node tools/covers.cjs $T covers
rm -rf $T
