#!/bin/bash
cd "$(dirname "$0")"
while IFS=$'\t' read -r id name; do
  [ -s "raw/$name" ] && continue
  if [ -s "../vitc/raw/$name" ]; then ln -s "../../vitc/raw/$name" "raw/$name"; continue; fi
  for i in 1 2 3; do curl -sL "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" -o "raw/$name" && [ -s "raw/$name" ] && break; sleep 3; done
  echo "ok $name $(du -h "raw/$name" | cut -f1)"
done < ids.txt
echo ALLDONE
