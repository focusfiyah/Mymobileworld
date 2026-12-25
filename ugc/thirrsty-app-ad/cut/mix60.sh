set -e
cd "$(dirname "$0")"; O="hook land1 music people sunset sunset2 logo bars clubs lounges brew near drive trip la chi hou man hands mic friends crew1 walkin qr pour golive crew2 cheers taxi1 taxi2 ride3 beach2 crowd pool toast end"
rm -f l60.txt; for s in $O; do echo "file 'seg60/$s.mp4'" >> l60.txt; done
ffmpeg -v error -y -f concat -safe 0 -i l60.txt -c copy v60.mp4
python3 - <<'P' > vo_args60.txt
import json
v=json.load(open('vo60.json'));print(' '.join(f"-i vo60/{o['i']}.wav" for o in v)); print(';'.join(f"[{o['i']}]adelay={int(o['start']*1000)}:all=1[a{o['i']}]" for o in v)+';'+''.join(f"[a{o['i']}]" for o in v)+'amix=13:normalize=0,apad=whole_dur=57,highpass=70[vo]')
P
ffmpeg -v error -y $(sed -n 1p vo_args60.txt) -filter_complex "$(sed -n 2p vo_args60.txt)" -map "[vo]" -ar 48000 -ac 1 -t 57 vo60.wav
# music: drop (15.5 s in the track) lands at 3.75 s; muffled "party next door" until the dive
ffmpeg -v error -y -ss 11.15 -t 57 -i ../music/129.mp3 -filter_complex "[0]asplit[a][b];[a]atrim=0:4.35,lowpass=f=320,volume=0.75,afade=t=in:d=0.4[p];[b]atrim=4.35,asetpts=PTS-STARTPTS[q];[p][q]concat=n=2:v=0:a=1,afade=t=out:st=55.9:d=1.1[m]" -map "[m]" -ar 48000 -ac 2 mus60.wav
# whoosh into the phone + soft hits
ffmpeg -v error -y -f lavfi -i "anoisesrc=d=1.5:c=pink:a=0.6:r=48000" -af "volume='pow(t/1.25,3)*lt(t,1.25)+exp(-(t-1.25)*14)*gte(t,1.25)':eval=frame,bandpass=f=900:w=1400,volume=1.2" w.wav
ffmpeg -v error -y -f lavfi -i "aevalsrc='sin(2*PI*(48*t+22*(1-exp(-t*9))/9*2))*exp(-t*4.5)':d=1.1:s=48000" -af volume=0.75 b.wav
ffmpeg -v error -y -f lavfi -i "anoisesrc=d=0.35:c=pink:a=0.5:r=48000" -af "volume='sin(PI*t/0.35)':eval=frame,highpass=f=700,lowpass=f=6000,volume=0.35" s.wav
ffmpeg -v error -y -i v60.mp4 -i vo60.wav -i mus60.wav -i w.wav -i b.wav -i s.wav -filter_complex "[1]pan=stereo|c0=c0|c1=c0,volume=1.55,asplit[v1][k];[2]volume=0.62[m];[m][k]sidechaincompress=threshold=0.035:ratio=5:attack=15:release=260[md];[3]aformat=channel_layouts=stereo,adelay=3100:all=1[w];[4]aformat=channel_layouts=stereo,adelay=4350:all=1[b];[5]aformat=channel_layouts=stereo,asplit=4[s1][s2][s3][s4];[s1]adelay=10050:all=1[x1];[s2]adelay=23200:all=1[x2];[s3]adelay=34400:all=1[x3];[s4]adelay=37300:all=1[x4];[v1][md][w][b][x1][x2][x3][x4]amix=8:normalize=0:duration=longest,volume=${G:-0}dB,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -t 57 -movflags +faststart rough60.mp4
[ -n "$AUDIO_ONLY" ] && exit 0
bash /home/user/Mymobileworld/.claude/skills/ugc-product-ad/scripts/ai_finish.sh rough60.mp4 ${OUT:-thirrsty_long.mp4}
