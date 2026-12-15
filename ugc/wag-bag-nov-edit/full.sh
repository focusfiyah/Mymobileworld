#!/bin/bash
# render NAME: gap loop + sliver drop until clean (max 3 rounds)
n=$1
for i in 1 2 3; do
  ./loop.sh $n >/dev/null 2>&1
  r=$(python3 drop_slivers.py $n | tail -1)
  case "$r" in *": 0 slivers"*) break;; esac
done
python3 gapmeter.py out/wagbag_$n.mp4 2>/dev/null | head -1 | sed 's/top=.*//'
