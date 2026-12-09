#!/bin/bash
# Grab the clean background frames from the source footage and render the 3 covers into covers/.
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
ffmpeg -v error -y -ss 16.1  -i assets/footage/c111125.mp4 -frames:v 1 -q:v 2 $T/bg1.jpg   # hands up: "rehat dulu"
ffmpeg -v error -y -ss 128.3 -i assets/footage/c111546.mp4 -frames:v 1 -q:v 2 $T/bg2.jpg   # out of breath at the stairs
ffmpeg -v error -y -ss 74.4  -i assets/footage/c111834.mp4 -frames:v 1 -q:v 2 $T/bg3.jpg   # monitor beside his face
node tools/covers.cjs $T covers
rm -rf $T
