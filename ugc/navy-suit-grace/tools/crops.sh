#!/bin/bash
# Faceless crops of the suit-twin clips (Ralph 2026-12-16: crop each clip below the chin, drop S6).
# Crop tops come from tools/chin.py (max beard line + margin); bicubic, not lanczos (lanczos rings on the source's sharp edges).
cd "$(dirname "$0")/.." && C=../../ralph/suit-twin/clips && V="scale=1080:1920:flags=bicubic,fps=25,format=yuv420p" && mkdir -p crops
r(){ ffmpeg -v error -y -ss $2 -t $3 -i $C/$1.mp4 -vf "crop=$4,$V" -c:v libx264 -preset veryfast -crf 14 -an crops/$1.mp4; }
r S1 1.0 6.8 630:1120:225:800 &    # beard max 740 px -> top 800, 1.71x
r S2 0   6.5 585:1040:248:880 &    # beard max 833 (0-6.5 s) -> top 880, 1.85x
r S3 0   3.9 596:1060:262:860 &    # beard max 795 (0-3.9 s; he leans in after 4 s) -> top 860, 1.81x
r S4 5   3   416:740:171:540 &     # 720p; beard max 474 (5-8 s) -> top 540, 2.6x (softest)
r S5 1.5 6.5 684:1216:18:64 &      # beard shows only in the first 1.2 s -> start 1.5 s
wait; echo CROPS_OK
