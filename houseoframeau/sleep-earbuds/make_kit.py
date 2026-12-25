"""Flow + TAAFT kit for the Sleep Earbuds twin videos (HofR). A = 2-in-1 sleep + gym, B = Christmas gift. Run: python3 make_kit.py
Routes (Ralph 2026-12-06, tapped): Flow (42 credits) for the 4 in-ear product shots, TAAFT (free, laptop) for talking cutaways,
Ralph's own phone clips for the case shots (his hands only)."""
import json, sys
sys.path.insert(0, "../../ralph/content-batch")
from batch import ACCENT, FACE_LOCK   # FACE_LOCK: Ralph 2026-12-06, every twin prompt
COLOR = "matte black"   # Ralph's photos 2026-12-06
HEAD = ("Vertical 9:16 video, 8 seconds. Image 1 is the man's reference sheet: same face, rimless glasses, smooth bald head and beard, "
        "clean cut exactly as shown. His body is athletic and fit: a completely flat stomach with no belly and no protrusion of any kind, "
        "even from the side, a firm fit chest, toned arms and broad shoulders. His skin is the same deep brown as image 1 on his face and hands, never lighter. "
        "The sheet is only for the man; its grey backdrop never appears. ")
BUD = {"round": ("Image 2 is Ralph's real earbud set: the open black case on top, a close-up of the round sleep earbud bottom-left and the short earbud bottom-right. "
                 "He uses ONLY the round sleep earbud from the bottom-left of image 2, and it MUST match it in shape and colour: a tiny {c} rounded bean-shaped "
                 "in-ear bud about the size of a fingertip, with NO stem, a thin grey ring around the flat black circle on its outer face, and a black silicone tip; it sits flat inside the bowl of the ear and barely shows. "
                 "No long stem, no white parts, no ear hook. Only ONE earbud is in his hand at a time; it keeps the same shape and size the whole time and never turns into a long-stem earbud. "),
       "stem": ("Image 2 is Ralph's real earbud set: the open black case on top, a close-up of the round sleep earbud bottom-left and the short earbud bottom-right. "
                "He uses ONLY the short earbud from the bottom-right of image 2, and it MUST match it in shape and colour: a small {c} rounded pill-shaped bud "
                "about the length of a fingertip, with a thin grey circle on its flat outer face, that sits in the ear with the short rounded end pointing down. "
                "No long stem, no white parts, no ear hook, no ear clip. Only ONE earbud is in his hand at a time; it keeps the same shape and size the whole time. ")}
ROOM = {"bedA": ("Image 3 is the room: the whole background is that bright teal-walled bedroom only, softly out of focus behind him. He wears a plain heather-grey "
                 "crew-neck t-shirt. "),
        "bedB": ("Image 3 is the room: the whole background is that bright white bedroom with tall windows only, softly out of focus behind him. He wears a plain white "
                 "crew-neck t-shirt. "),
        "bedB_am": ("Image 3 is the room: the whole background is that bright white bedroom with tall windows only, in clear morning daylight, softly out of focus behind him. "
                    "He wears a plain black sleeveless training shirt, and a plain black gym bag with no logo sits on the bed. "),
        "gym": ("Image 3 is the room: the whole background is that bright home gym only, softly out of focus behind him. He wears a plain black "
                "sleeveless training shirt. ")}
VOICE = "He says, in a warm, clear American male voice at a quick, upbeat pace with no pauses between sentences, exactly: \"{}\" "
TAIL = ("Bright, even daylight, natural colours, sharp face, real skin texture. He moves naturally, blinks and breathes. His hand enters from the frame "
        "edge with the whole wrist visible and grips the earbud between thumb and index finger. His face and skin tone match image 1 exactly from the "
        "first frame to the last. No jewelry, no rings, no watch. No music, no sound effects, no captions, no on-screen text, no brand names or logos "
        "anywhere, no other people.")
# (id, video, route, bud, room, shot, line)
SHOTS = [
 ("A1","A","TAAFT",None,None,"Lying in bed on his side, head on a white pillow, medium close-up, he lifts his head and talks to camera.",
  "Stop sleeping in big earbuds. Your ear hurts by 2 a.m."),
 ("A2","A","REAL",None,None,"Ralph's own clip: his hand opens the case lid on a bright table and taps each bud as he counts (no face).",
  "One, two, three, four. Two pairs in one tiny case."),
 ("A3","A","FLOW","round","bedA","Medium close-up from his right side at pillow height. Sitting on the bed edge, he presses the tiny round earbud into his right ear with his right hand, then lies down on that side, his ear on the pillow, and smiles at the lens.",
  "These little round ones sit inside your ear, so you can sleep on your side all night."),
 ("A4","A","FLOW","stem","gym","Three-quarter angle at chest height, medium shot. He pushes the short earbud into his left ear with his left hand, then grabs a dumbbell from the rack with the same hand and starts a curl.",
  "The short ones are for the gym. Sweat doesn't bother them."),
 ("A5","A","REAL",None,None,"Ralph's own clip, different angle and surface: close-up of the closed case in his palm, the green battery number lit on the front, he tilts it to the lens.",
  "Honestly, I forget they're in. And the case shows the battery on the front."),
 ("A6","A","TAAFT",None,None,"Eye-level medium shot in a bright bedroom, seated on the bed edge, talking straight to camera with a small nod.",
  "One pair for bed, one for the gym. Grab yours in the orange cart before Christmas."),
 ("B1","B","TAAFT",None,None,"Low angle, medium shot in a bright living room with a decorated Christmas tree behind him, he leans toward the lens.",
  "Don't gift big earbuds this Christmas. They can't sleep in them."),
 ("B2","B","REAL",None,None,"Ralph's own clip, new surface and light: the case sits on a soft blanket, his hand flips the mirror lid open slowly to show all four buds.",
  "This set comes with two pairs in one little case."),
 ("B3","B","FLOW","round","bedB","High angle from above the bed, close-up of his head and shoulder. Lying on his back, he slips the tiny round earbud into his left ear, turns onto his left side so that ear rests on the pillow, and closes his eyes with a calm smile.",
  "The tiny round ones sit flat inside the ear, so they can sleep on their side."),
 ("B4","B","FLOW","stem","bedB_am","Low angle walk-in: in the morning he walks toward the lens past the bed, pushes the short earbud into his right ear with his right hand, picks up the gym bag from the bed with his left hand and swings it onto his shoulder, then nods to the lens.",
  "Then the short ones go to the gym in the morning."),
 ("B5","B","REAL",None,None,"Ralph's own clip: his hand clicks the lid shut and holds the case out toward the lens (no box, no wrapping paper).",
  "It's the gift they'll use every single night."),
 ("B6","B","TAAFT",None,None,"Selfie at arm's length by the Christmas tree, tight shot from mid-chest up, slight handheld sway, talking to the lens.",
  "Get one set to gift and one for you. Orange cart, before Christmas."),
]
LIGHT = "Soft, bright, even front light on his face, no shadows across the eyes."
TAAFT_HEAD = ("A fit, athletic bald Black man with a short black beard and rimless glasses, flat stomach and fit chest, exactly like the reference images, "
              "bare hands with no jewelry and no rings, plain clothes with no logos. ")
kit, txt = [], []
for sid, v, route, bud, room, shot, line in SHOTS:
    spoken = line.replace("2 a.m.", "two a.m.")
    if route == "FLOW":
        p = HEAD + FACE_LOCK + " " + BUD[bud].format(c=COLOR) + ROOM[room] + "Shot: " + shot + " " + VOICE.format(spoken) + ACCENT + " " + TAIL
        imgs = ["1 Reference Sheet v3", "2 earbuds_ref.jpg (Ralph's real set)", f"3 room_{room.split('_')[0]}.jpg"]
    elif route == "TAAFT":
        p = TAAFT_HEAD + FACE_LOCK + " " + shot + " " + LIGHT + " He says: " + spoken          # spoken line LAST (TAAFT reads any text after it aloud)
        imgs = ["Reference Sheet v3", "Glasses 01"]
    else:
        p = shot; imgs = []
    kit.append({"shot": sid, "video": v, "route": route, "line": line, "images": imgs, "prompt": p})
    txt.append(f"===== {sid} [{route}] (images: {', '.join(imgs) or 'none'}) =====\n{p}\n")
json.dump(kit, open("kit/kit.json", "w"), indent=1)
open("kit/PROMPTS.txt", "w").write("\n".join(txt))
json.dump({"shots":[{"id":k["shot"],"clip":k["prompt"],"clip_refs":len(k["images"])} for k in kit if k["route"]=="FLOW"]}, open("kit/flow_shots.json","w"), indent=1)
w = {v: sum(len(k["line"].split()) for k in kit if k["video"]==v) for v in "AB"}
print(len(kit), "shots; words", w, "; flow", sum(k["route"]=="FLOW" for k in kit), "taaft", sum(k["route"]=="TAAFT" for k in kit), "real", sum(k["route"]=="REAL" for k in kit))
