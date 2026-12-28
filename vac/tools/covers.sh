#!/bin/bash
# Frames for the Hetch vacuum cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg vc 30.4; g nozzle va 77.0; g bg2 vc 5.4; g bg3 vb 82.5; g nozzle2 va 69.7
cp assets/img/tank.jpg "$T/tank.jpg"; cp assets/img/carpet.jpg "$T/carpet.jpg"; cp assets/img/wa_crop.jpg "$T/wa.jpg"; cp assets/img/shop_wet.jpg "$T/product.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
