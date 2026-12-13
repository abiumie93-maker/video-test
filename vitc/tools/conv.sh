#!/bin/bash
# raw -> assets/footage/<key>.mp4 (1080x1920 30fps -g 30, silent) + assets/a_<key>.wav / a16_<key>.wav when the clip has sound
cd "$(dirname "$0")/.."
key(){ b=$(basename "$1" .mp4); case $b in
  VID_*) echo "c${b:8:4}_${b:13:6}";; HnVideoEditor_*) echo "h${b:19:2}${b:22:2}";; *) echo "e${b:5:2}${b:8:2}_${b:11:6}";; esac; }
for f in raw/*.mp4; do k=$(key "$f")
  [ -s assets/footage/$k.mp4 ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -preset fast -crf 18 -g 30 -pix_fmt yuv420p -an assets/footage/$k.mp4
  if ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$f" | grep -q .; then
    [ -s assets/a_$k.wav ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" -vn -ac 2 -ar 48000 assets/a_$k.wav
    [ -s assets/a16_$k.wav ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i assets/a_$k.wav -ac 1 -ar 16000 assets/a16_$k.wav
  fi
  echo "$k $(basename $f)"
done
