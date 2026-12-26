#!/bin/bash
# Frames for the Lipo-Kids cover, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g bg main 153.0; g baby lv26 18.0; g neb c260806_112825 6.0; g now lv26 55.0
g k2bg main 239.2; g k2a c261215_212203 1.0; g k2c c250312_163524 9.0
g k3bg main 217.2; cp assets/img/picky.jpg "$T/picky.jpg"
python3 -c "from PIL import Image; Image.open('assets/img/sachet5.jpg').convert('RGB').save('$T/k2b.jpg')"
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
