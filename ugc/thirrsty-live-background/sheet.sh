# sheet.sh OUT names... : 4 frames per loop, frame 2 is mid-fade (ghosts show there)
o=$1;shift;n=$#
for k in "$@"; do ffmpeg -nostdin -v error -y -i loops/$k.mp4 -vf "select='eq(n,2)+eq(n,15)+eq(n,60)+eq(n,110)',scale=360:-2,drawtext=text=$k:fontcolor=yellow:fontsize=28:x=8:y=8,tile=4x1" -fps_mode passthrough -frames:v 1 work/t_$k.png & done; wait
ffmpeg -nostdin -v error -y $(for k in "$@"; do echo -i work/t_$k.png; done) -filter_complex vstack=$n $o
