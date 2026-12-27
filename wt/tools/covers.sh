#!/bin/bash
# Frames for the White Tomato covers, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g b1 wa 37.4; g b2 wa 112.9; g b3 wb 20.6; g pour wb 38.2; g front c261227_144718 1.5; g sach c261227_144802 3.3
cp assets/img/web_150903.jpg "$T/delima.jpg"; cp assets/img/collagen.jpg "$T/coll.jpg"; cp assets/img/mall_title.jpg "$T/mall.jpg"
g b4 wa 35.3; g b5 wa 77.9; g sip wa 34.0
cp assets/img/shop_145159.jpg "$T/nutri.jpg"; cp assets/img/shop_145121.jpg "$T/trio.jpg"; cp assets/img/web_150907.jpg "$T/uv.jpg"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
