#!/bin/bash
# Frames for the 10 Lipo-Kids covers, then render covers/LIPOKIDS_NN_Cover.jpg (tools/covers.cjs, specs inside).
set -e
cd "$(dirname "$0")/.."
T=$(mktemp -d)
g() {  # g <name> <clip> <sec> [t2-zoom]
  if [ "$4" = z ]; then vf="scale=1404:2496,crop=1080:1920:162:0"; else vf=null; fi
  ffmpeg -v error -y -ss "$3" -i "assets/footage/$2.mp4" -frames:v 1 -vf "$vf" -q:v 2 "$T/$1.jpg" </dev/null
}
g t14a t14 33;  g t14b t14 58;  g t14c t14 3
g t10a t10 14;  g t10b t10 2.5; g t11a t14 12.5; g t11b t11 35; g t11c t11 20
g sofia t2 33.7 z; g spoon t2 17 z; g spoon2 t2 40 z; g tek t2 1 z
g k3 k3 2.5; g k8 k8 2; g box b17 2; g sachet s7 4; g unbox b18 3
g t14d t14 28.6; g t13 t13 1; g k8b k8 1
ffmpeg -v error -y -ss 1 -i assets/footage/t12.mp4 -frames:v 1 -vf "scale=1620:2880,crop=1080:1920:540:960" -q:v 2 "$T/t12z.jpg" </dev/null
for f in label_nutri label_ingr mesti; do cp assets/img/$f.jpg "$T/$f.jpg"; done
cp assets/img/bahan5.jpg "$T/bahan5.jpg"; cp assets/img/kotak_tangan.jpg "$T/kotak.jpg"
node tools/covers.cjs "$T" covers
rm -rf "$T"
