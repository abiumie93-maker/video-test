#!/bin/bash
# raw -> assets/footage/<key>.mp4 (1080x1920 30fps -g 30, silent) + assets/a_<key>.wav / a16_<key>.wav when the clip has sound
# explainer clips (square / landscape: howto, liposomal, serap90) keep their aspect (1080 wide) for cards on the canvas.
cd "$(dirname "$0")/.."
key(){ b=$(basename "$1" .mp4); case $b in
  VID_20261228_145808) echo va;; VID_20261228_150857) echo vb;; VID_20261228_145605) echo vc;; VID_20261228_145900) echo vd;; VID_20261119_123412) echo rain;;
  VID_*) echo "c${b:6:2}${b:8:4}_${b:13:6}";;
  lv_0_20241206142116) echo main;; lv_0_20260807113201) echo lv26;; ref_*) echo "";;
  howto_lipoc) echo xhowto;; liposomal_vitc) echo xlipo;; serap90) echo xserap;; HnVideoEditor_*) echo "h${b:19:2}${b:22:2}";; *) echo "";; esac; }
for f in raw/*.mp4; do k=$(key "$f"); [ -z "$k" ] && continue
  if [ "${k:0:1}" = x ]; then VF="scale=1080:-2,fps=30"; else VF="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"; fi
  [ -s assets/footage/$k.mp4 ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" -filter_complex "$VF" -c:v libx264 -preset fast -crf 18 -g 30 -pix_fmt yuv420p -an assets/footage/$k.mp4
  if ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$f" | grep -q .; then
    [ -s assets/a_$k.wav ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" -vn -ac 2 -ar 48000 assets/a_$k.wav
  fi
  echo "$k $(basename "$f")"
done
