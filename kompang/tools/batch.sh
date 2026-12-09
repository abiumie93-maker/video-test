#!/bin/bash
# Render every row of segments.tsv (src start end title out) -> renders/<out>.mp4, "Lagu N / 10" pill per wedding.
cd "$(dirname "$0")/.."
grep -v '^#' segments.tsv | while IFS=$'\t' read -r src a b title out; do
  n=$(echo "$out" | sed -E 's/.*_([0-9]+)_.*/\1/' | sed 's/^0//')
  [ -s "renders/$out.mp4" ] && continue
  tools/clip.sh "$src" "$a" "$b" "$title" "renders/$out.mp4" "Lagu $n / 10" < /dev/null || echo "FAIL $out"
done
echo ALLDONE
