#!/bin/bash
# Frames for the 6 Nakamichi wiper covers, then render covers/<NAME>_Cover.jpg (tools/covers.cjs, spec inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() { ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "${4:-null}" -q:v 2 "$T/$1.jpg" </dev/null; }
g axs c261222_225032 41; g ax37 h1222 37; g ax13 h1222 13; g ps44 c251110_182910 44; g ps7 c251110_183014 7; g ps12 c251110_183014 12.5
g rain c261116_193115 3; g box c261222_225320 1.2; g clr c261222_224939 29; g old h1222 35.5; g wet c251110_182910 6; g lab c251110_173458 1.5
g wtest c251110_174402 20; g soap c251110_174509 3; g inside c251110_174509 30; g klip h1222 22; g ins c261222_224751 15
g off c251110_174155 18; g on c251110_174259 31
mkdir -p covers
node tools/covers.cjs "$T" covers
rm -rf "$T"
