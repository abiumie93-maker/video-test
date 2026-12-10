#!/bin/bash
# Grab the background selfie + insets from the footage and render covers/EPFR_Cover.jpg.
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
ffmpeg -v error -y -ss 145.5 -i assets/footage/c000133.mp4 -frames:v 1 -q:v 2 $T/bg.jpg   # selfie, peace, hospital gown
ffmpeg -v error -y -ss 4.6   -i assets/footage/clv.mp4     -frames:v 1 -q:v 2 $T/ot.jpg   # OT bed + nurse
ffmpeg -v error -y -ss 7.5   -i assets/footage/clv.mp4     -frames:v 1 -q:v 2 $T/bed.jpg  # after the op, bandaged foot
cp assets/img/epidural.jpg $T/epi.jpg
node tools/covers.cjs $T covers
rm -rf $T
