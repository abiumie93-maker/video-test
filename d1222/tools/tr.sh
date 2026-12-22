#!/bin/bash
# transcribe every assets/a16_<key>.wav -> assets/tr_<key>.json (hyperframes whisper medium, ms)
cd "$(dirname "$0")/.."
for w in assets/a16_*.wav; do k=$(basename $w .wav); k=${k#a16_}
  [ -s assets/tr_$k.json ] && continue
  npx hyperframes@0.9.79 transcribe $w --model medium --language ms >/dev/null 2>&1 && mv assets/transcript.json assets/tr_$k.json && echo "tr $k"
done
