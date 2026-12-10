#!/bin/bash
# Word-level transcripts: whisper.cpp medium, Malay, no context (no repetition loops), 1 word per segment.
#   bash tools/wtr.sh t14 t15 ...   -> assets/w_<clip>.json
cd "$(dirname "$0")/.."
W=/root/.cache/hyperframes/whisper
for c in "$@"; do
  [ -s assets/w_$c.json ] && continue
  $W/whisper.cpp/build/bin/whisper-cli -m $W/models/ggml-medium.bin -l ms -t 4 -mc 0 -ml 1 -sow -oj -of assets/w_$c -f assets/a16_$c.wav >/dev/null 2>&1
  echo "done $c"
done
