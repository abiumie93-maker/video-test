#!/bin/bash
cd "$(dirname "$0")/.."
for b in "$@"; do [ -s tr/$b.json ] && continue
  npx -y hyperframes@0.9.79 transcribe tr/$b.wav --model medium --language ms >/dev/null 2>&1
  [ -s tr/transcript.json ] && mv tr/transcript.json tr/$b.json; echo "done $b"; done
