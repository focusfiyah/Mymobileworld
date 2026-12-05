"""Flow kit for the Tiger Eye twin videos (A = 744K format, B = 625K format). Run: python3 make_kit.py"""
import json, sys
sys.path.insert(0, "../../ralph/content-batch")
from batch import ACCENT
HEAD = ("Vertical 9:16 talking video, 8 seconds. Image 1 is the man's reference sheet: same face, rimless glasses, smooth bald head and beard, "
        "clean cut with the grey at the chin exactly as shown. His body is athletic and fit: a completely flat stomach with no belly and no protrusion "
        "of any kind, even from the side, a firm fit chest, toned arms and broad shoulders. The sheet is only for the man; its grey backdrop never appears. ")
NECK = ("He wears the necklace in image 2 and it MUST match image 2 bead for bead and colour for colour: a long strand of glossy round black beads "
        "with round brown-and-gold tiger eye beads spaced along it, and one chunky, rounded, irregular tiger eye nugget pendant, honey-gold with dark "
        "brown bands, hanging from a small silver loop at the middle of his chest. One necklace only: no rope chain, no metal chain, no cut or "
        "teardrop-shaped stone, no other jewelry. There is only ONE pendant in the whole video: when he holds it, it is that same pendant lifted from his chest on its bead strand, the strand rises with it, and nothing else hangs on his chest. ")
ROOM = {"A": ("Image 3 is the room: the whole background is that room only, a bright living room with white built-in shelves, a tall white "
              "window and a cream sofa with a teal pillow, softly out of focus behind him. He wears a plain cream knit crew-neck sweater; "
              "the necklace hangs over it. "),
        "B": ("Image 3 is the room: the whole background is that room only, a bright daylight living room with a tall green Christmas tree "
              "with red ornaments beside a big window and a wicker chair, softly out of focus behind him. He wears a tan sherpa fleece jacket, "
              "open over a plain black crew-neck t-shirt; the necklace hangs over the t-shirt. ")}
VOICE = "He says, in a warm, clear American male voice at a quick, upbeat pace with no pauses between sentences, exactly: \"{}\" "
TAIL = ("Bright, even daylight, natural colours, sharp face, real skin texture. He moves naturally, blinks and breathes. Hands enter from the "
        "frame edge with whole wrists visible; one steady grip on the necklace, it never flips or changes. {} His face and skin tone match image 1 exactly from the first frame to the last. No stickers, icons, buttons or graphics of any kind. No music, no sound effects, no "
        "captions, no on-screen text, no brand names or logos anywhere, no other people.")
SHOTS = [
 ("A1","A","Low angle: the camera sits below his chest line looking slightly up, medium shot from the waist up, seated on the sofa edge. As he starts talking he lifts the bead strand forward toward the lens with both hands, one hand on each side, the pendant hanging between them, then lets it settle back on his chest.",
  "Okay, if 2027 is the year you want to manifest more, stop scrolling.","No pointing."),
 ("A2","A","Three-quarter side angle: the camera is 45 degrees to his left at chest height, medium shot from the waist up. He turns to the lens, smiles and brings both open hands to his chest on either side of the pendant without covering it.",
  "I wear this every day as my reminder to attract wealth and abundance.","No pointing."),
 ("A3","A","Close-up at chest height: the frame shows his chest and the lower half of his face, mouth at the top edge. His right thumb and index finger pinch the pendant from below and tilt it slightly toward the lens, holding it still while he talks.",
  "Real tiger eye and black obsidian. You can feel the weight when you hold it.","No pointing."),
 ("A4","A","High angle: the camera is a little above his eye line and to his right, medium close-up. He leans back slightly, nods once and talks to camera, hands relaxed in his lap.",
  "It keeps me grounded and focused on what I'm going after.","No pointing."),
 ("A5","A","Eye level, medium shot from the waist up, slow push-in. He talks straight to camera and on the last words points down with his right index finger toward the bottom edge of the frame.",
  "Put it on before New Year's. Tap the orange cart and grab yours.","The only gesture is the one point down at the end."),
 ("B1","B","Selfie: he holds the phone himself at arm's length, a little below eye level, tight shot from mid-chest up, slight natural handheld sway. His free hand rolls two beads of the strand between thumb and finger near his collarbone while he talks.",
  "If y'all don't know about tiger eye yet, let me put you on before the new year.","No pointing."),
 ("B2","B","Selfie: he holds the phone himself at arm's length, tight shot from mid-chest up, slight handheld sway. With his free hand he lifts the pendant by its loop up toward the lens, holds it there a moment, then lets it drop back to his chest.",
  "People wear this stone when they're done chasing money and ready to pull it in.","No pointing."),
 ("B3","B","Selfie: he holds the phone himself at arm's length, tight shot from mid-chest up, slight handheld sway. He smiles while his free hand slides slowly along the bead strand near his collarbone.",
  "Honestly, it's the best gift you can give anybody going into 2027. It's for wealth, abundance and overflow.","No pointing."),
 ("B4","B","Selfie, closer: he holds the phone himself, tight shot of his chest with his chin at the top edge. His free hand holds the pendant between thumb and two fingers toward the lens, then lets go and runs one finger down the bead strand.",
  "Look at this big tiger eye pendant on a long chain of black obsidian and tiger eye beads. It sits right over a sweater.","No pointing."),
 ("B5","B","Selfie: he holds the phone himself at arm's length, tight shot from mid-chest up, slight handheld sway. He lets the necklace rest and talks straight into the lens, steady and confident, a small nod on 'authority'.",
  "Put it on and walk in authority. Go after what you want this year instead of waiting on it.","No pointing."),
 ("B6","B","Selfie: he holds the phone himself at arm's length, tight shot from mid-chest up, slight handheld sway. He talks to the lens and on the last words points down with his free index finger toward the bottom edge of the frame.",
  "Wrap one up for the holidays or start your new year in it. Grab yours in the orange cart before New Year's.","The only gesture is the one point down at the end."),
]
kit, txt = [], []
for sid, v, shot, line, extra in SHOTS:
    p = HEAD + NECK + ROOM[v] + "Shot: " + shot + " " + VOICE.format(line.replace("2027","twenty twenty-seven")) + ACCENT + " " + TAIL.format(extra)
    kit.append({"shot": sid, "video": v, "line": line, "images": ["1 ref_sheet_v3.jpg", "2 necklace_ref.jpg", f"3 room_{v}.jpg"], "prompt": p})
    txt.append(f"===== {sid} (images: 1 ref_sheet_v3.jpg, 2 necklace_ref.jpg, 3 room_{v}.jpg) =====\n{p}\n")
json.dump(kit, open("kit/kit.json", "w"), indent=1)
open("kit/PROMPTS.txt", "w").write("\n".join(txt))
open("kit/in/PROMPTS_REMAKE.txt","w").write("\n".join(t for t in txt if t.split()[1] in ("A3","A5","B2","B4")))
# Round 3 (2026-12-05): Veo drew a second pendant in 6 of 6 lift shots, so the pendant never leaves his chest.
NECK3 = NECK.split(" There is only ONE pendant")[0] + " The pendant rests on the middle of his chest for the whole video and never leaves it; his hand only touches it there. "
R3 = {"A3": "Close-up at chest height: the frame shows his chest and the lower half of his face, mouth at the top edge. He presses two fingertips of his right hand gently on the front of the pendant where it rests on his chest, keeps them there while he talks, then lowers the hand.",
      "B2": "Selfie: he holds the phone himself at arm's length, tight shot from mid-chest up, slight handheld sway. While he talks he taps the pendant twice with his free index finger where it rests on his chest, then lowers the hand.",
      "B4": "Selfie, closer: he holds the phone himself, tight shot of his chest with his chin at the top edge. His free index finger traces slowly down the bead strand from his collarbone to the pendant and rests on the pendant where it hangs on his chest."}
t3 = []
for sid, v, shot, line, extra in SHOTS:
    if sid in R3:
        p = HEAD + NECK3 + ROOM[v] + "Shot: " + R3[sid] + " " + VOICE.format(line.replace("2027","twenty twenty-seven")) + ACCENT + " " + TAIL.format(extra).replace("one steady grip on the necklace, it never flips", "the necklace never flips")
        t3.append(f"===== {sid} (save as {sid}_v3.mp4; images: 1 ref_sheet_v3.jpg, 2 necklace_ref.jpg, 3 room_{v}.jpg) =====\n{p}\n")
open("kit/in/PROMPTS_REMAKE3.txt","w").write("\n".join(t3))
# Round 4 (2026-12-05, Ralph tapped "Remake A1 + A3"): A1 lifted a second strand from his lap; A3's close-up gave a lighter, narrower face twice.
SKIN = "His skin is the same deep brown as image 1 on his face and hands, never lighter. "
R4 = {"A1": "Low angle: the camera sits below his chest line looking slightly up, medium shot from the waist up, seated on the sofa edge, his hands resting on his knees. As he starts talking he leans a little toward the lens and taps the pendant twice with his right index finger where it rests on his chest, then puts the hand back on his knee.",
      "A3": "Eye level, medium shot from the waist up, the same distance as a normal seated conversation, his whole face and chest in frame. He presses two fingertips of his right hand gently on the front of the pendant where it rests on his chest, keeps them there while he talks, then lowers the hand to his knee."}
t4 = []
for sid, v, shot, line, extra in SHOTS:
    if sid in R4:
        p = HEAD + SKIN + NECK3 + ROOM[v] + "Shot: " + R4[sid] + " " + VOICE.format(line.replace("2027","twenty twenty-seven")) + ACCENT + " " + TAIL.format(extra).replace("one steady grip on the necklace, it never flips", "the necklace never flips")
        t4.append(f"===== {sid} (save as {sid}_v4.mp4; images: 1 ref_sheet_v3.jpg, 2 necklace_ref.jpg, 3 room_{v}.jpg) =====\n{p}\n")
open("kit/in/PROMPTS_REMAKE4.txt","w").write("\n".join(t4))
print(len(kit), "prompts;", max(len(k["line"].split()) for k in kit), "max words in a line")
