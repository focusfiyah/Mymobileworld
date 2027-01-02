#!/bin/bash
# Freestyle hand cut from Grace's one take. usage: cut.sh TAKE OUT.mp4
set -e
T="$1"; OUT="$2"; W=$(mktemp -d); i=0; : > $W/list
# start end (source seconds): spin hook, all rings, base, orange on, spiral spin, yellow, green, full stack, spin in hand
for s in "74.4 76.4" "5.4 6.9" "12.0 13.2" "17.8 19.8" "23.0 25.2" "58.2 60.0" "62.6 64.0" "69.4 70.8" "38.8 41.4"; do
  set -- $s; i=$((i+1)); d=$(python3 -c "print(round($2-$1,3))"); n=$W/p$i.mov
  ffmpeg -v error -y -ss $1 -i "$T" -t $d -vf "scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p" \
    -af "afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(round($d-0.02,3))"):d=0.02" -c:v libx264 -preset veryfast -crf 16 -c:a pcm_s16le -ar 48000 $n
  echo "file '$n'" >> $W/list
done
ffmpeg -v error -y -f concat -safe 0 -i $W/list -c:v copy -af "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16:TP=-3:LRA=11,acompressor=threshold=-20dB:ratio=3:attack=3:release=80,volume=11dB,alimiter=limit=0.8:attack=2:release=60:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$OUT"
rm -rf $W
