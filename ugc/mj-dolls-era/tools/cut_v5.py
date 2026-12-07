"""Cut Video 5 (Big Michael, every shot on its lyric): 7 face-pasted clips -> 1080x1920, hook text from frame 0 and
end text (HofR keeps on-screen text, no captions), Big Michael 15.4-33.5 s then the "Michael, be Michael" chorus
(2:15.2) under the ending, AI finish last.  Lyric times from a local transcript (faster-whisper, 2026-12-03).
Usage: python3 tools/cut_v5.py [--hook-y Y]"""
import subprocess as sp, os, sys
JOB = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = JOB + "/clips/flow5/"
BM = JOB + "/audio/big_michael_michael.mp3"
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FIN = JOB + "/../../.claude/skills/ugc-product-ad/scripts/ai_finish.sh"
HOOK = ["I do not think everyone", "needs this, but I know", "exactly who will", "appreciate it"]  # H110, word for word
END = ["Get all six.", "It's in the orange cart."]
HY = int(sys.argv[sys.argv.index("--hook-y") + 1]) if "--hook-y" in sys.argv else 990
# clip, in-point, length, lyric it lands on (song time at the cut)
SH = [("V5_car_pasted.mp4", 0, 2.8, "15.4 I like Chevy's, I like big cars"),
      ("V5_diner_pasted.mp4", 0, 3.8, "18.2 dressed like he worked at the Waffle House"),
      ("V5_five_face.mp4", 0, 2.2, "22.0 pulling up five deep"),
      ("V5_clout_pasted.mp4", 0, 3.6, "24.2 they know that I am clout"),
      ("V5_moon_rev.mp4", 0, 2.7, "27.8 I moonwalk in the city"),
      ("V5_toe_pasted_lr.mp4", 0, 3.0, "30.5 big, big, big, big Michael"),
      ("V5_end_face.mp4", 0, 3.0, "chorus 2:15.2 Michael, be Michael")]
def esc(t): return t.replace("'", "’").replace(":", "\\:").replace(",", "\\,")
def txt(t, y, size): return (f"drawtext=fontfile={FONT}:text='{esc(t)}':fontsize={size}:fontcolor=white:borderw=7:"
                             f"bordercolor=black@0.6:shadowcolor=black@0.5:shadowx=0:shadowy=4:x=(w-tw)/2:y={y}")
os.makedirs(JOB + "/cut5", exist_ok=True); parts = []
for i, (c, a, l, _) in enumerate(SH):
    vf = ["scale=1080:1920:flags=lanczos", "setsar=1", "fps=30"]
    if i == 0: vf += [f"drawbox=x=130:y={HY - 24}:w=820:h={80 * len(HOOK) + 36}:color=black@0.62:t=fill"] + [txt(t, HY + j * 80, 66) for j, t in enumerate(HOOK)]
    if i == len(SH) - 1: vf += [txt(t, 640 + j * 92, 72) for j, t in enumerate(END)]
    o = f"{JOB}/cut5/seg{i}.mp4"
    sp.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(l), "-i", F + c, "-vf", ",".join(vf), "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", o], check=True); parts.append(o)
open(JOB + "/cut5/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", JOB + "/cut5/list.txt", "-c", "copy", JOB + "/cut5/picture.mp4"], check=True)
sp.run(["bash", FIN, JOB + "/cut5/picture.mp4", JOB + "/cut5/picture_fin.mp4"], check=True)
D = round(sum(s[2] for s in SH), 2); A = round(D - SH[-1][2], 2)
flt = (f"[1:a]atrim=15.4:{15.4 + A},asetpts=PTS-STARTPTS,afade=t=in:d=0.06[a0];"
       f"[2:a]atrim=135.15:{135.15 + SH[-1][2]},asetpts=PTS-STARTPTS,afade=t=out:st={SH[-1][2] - 0.6}:d=0.6[a1];"
       f"[a0][a1]acrossfade=d=0.08,loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
out = JOB + "/cut5/MJ_V5_big_michael.mp4"
sp.run(["ffmpeg", "-v", "error", "-y", "-i", JOB + "/cut5/picture_fin.mp4", "-i", BM, "-i", BM, "-filter_complex", flt,
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(D), out], check=True)
print("CUT_OK", D, "s ->", out)
