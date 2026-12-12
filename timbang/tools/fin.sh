#!/bin/bash
# bash tools/fin.sh v1 TIMBANG_1_Journey  -> renders/<NAME>.mp4 (render + mix WITH the CC0 music bed, ducked under the voice)
set -e
cd "$(dirname "$0")/.."
V=$1; NAME=$2
mkdir -p renders
npx hyperframes@0.9.79 render "$V" --quality delivery -o "renders/work_$V.mp4" > "renders/log_$V.txt" 2>&1 </dev/null
python3 tools/mix.py "$V" "renders/work_$V.mp4" "renders/$NAME.mp4" </dev/null
rm -f "renders/work_$V.mp4"
ffmpeg -hide_banner -nostdin -i "renders/$NAME.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tr -s ' ' | tr '\n' ' '
echo " $NAME done"
