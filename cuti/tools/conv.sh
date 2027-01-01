#!/bin/bash
# raw -> assets/footage/<key>.mp4 (1080x1920 30fps -g 30, silent, auto-rotated) + assets/a_<key>.wav when the clip has sound
cd "$(dirname "$0")/.."
key(){ b=$(basename "$1" .mp4); case $b in
  VID_*) echo "c${b:6:6}_${b:13:6}";;
  HnVideoEditor_*) echo "h${b:16:2}${b:19:2}${b:22:2}_${b:25:6}";;
  20[0-9][0-9]-*) echo "s${b:2:2}${b:5:2}${b:8:2}_${b:11:6}";;
  *) echo "";; esac; }
one(){ f=$1; k=$(key "$f"); [ -z "$k" ] && return
  [ -s assets/footage/$k.mp4 ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" \
    -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -c:v libx264 -preset fast -crf 19 -g 30 -pix_fmt yuv420p -an assets/footage/$k.mp4
  if ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$f" | grep -q .; then
    [ -s assets/a_$k.wav ] || ffmpeg -hide_banner -nostdin -y -loglevel error -i "$f" -vn -ac 2 -ar 48000 assets/a_$k.wav
  fi
  echo "$k $(basename "$f")"; }
export -f one key
ls raw/*.mp4 | xargs -P 4 -I{} bash -c 'one {}'
