"""Per-line direction, source and mark for the 5 scripts. Lines themselves live only in scripts.md."""
import re, math
from pathlib import Path
J = Path(__file__).parent
def lines():
    out = {}
    for b in re.split(r"(?m)^## V", (J / "scripts.md").read_text())[1:]:
        h, *l = [x.strip() for x in b.strip().splitlines() if x.strip()]
        out[int(h[0])] = (h[2:], l)
    return out
# (direction, frame, hand, source)
D = {
1: [("Bathroom mirror. Sniff your shirt collar, then look at the camera.", "close", True, "H062, looser wording; Reddit 'I'll catch a whiff of something and immediately assume it's me'"),
    ("Same spot. Put your deodorant down on the counter, brand turned away.", "medium", True, "Reddit 'I shower every day, use deodorant, wear clean clothes'"),
    ("Step closer to the camera. Say it softly, like to a friend.", "close", False, "Big Fish: take the shame off"),
    ("Reach for the jar at the edge of the frame.", "medium", True, "TikTok Shop: the top chlorophyll pill shows 499,560 sold"),
    ("Hold the jar up, front of the label to the camera.", "close", True, "Listing: 2 capsules a day; front of jar: Body Odor Support*"),
    ("Tip two capsules into your palm, close to the lens.", "close", True, "Supplement panel"),
    ("Pick up a glass of water and turn toward the door.", "medium", True, "Listing: with water"),
    ("Fix your collar once, then drop your hands and smile.", "medium", False, "The desire: stop checking"),
    ("Set the jar down in front of the camera.", "close", True, "House close")],
2: [("Bedroom. Pack your bag and look up at the camera.", "medium", True, "H080, looser wording and turned to 'you'"),
    ("Drop a deodorant into the bag, brand turned away.", "close", True, "TikTok comment 'been spending 100s on deodorants' [98 likes]"),
    ("Lean in and talk to the camera, hands free.", "close", False, "Plain fact, sets up the connection"),
    ("Hold up two capsules between your fingers.", "close", True, "Connection line"),
    ("Turn the jar so the front faces the camera.", "close", True, "Listing + front of jar"),
    ("Tip two capsules into your palm, water beside you.", "close", True, "Listing directions"),
    ("Put the jar in the bag next to the deodorant.", "close", True, "Answers 'so I stop using deodorant?'"),
    ("Zip the bag and look up.", "medium", True, "Real season: January"),
    ("Pull the jar back out and hold it to the camera.", "close", True, "House close")],
3: [("Kitchen. Look at a shaker bottle, then at the camera.", "medium", True, "H017, looser wording and turned to 'you'"),
    ("Shake it, open it, make a face. Put it in the sink.", "medium", True, "TikTok comment 'drinking a whole water bottle of it is just too much for me'"),
    ("Open the cupboard and move a cereal box.", "medium", True, "Relatable moment, written for this script"),
    ("Shut the cupboard door and face the camera.", "medium", True, "Bridge line"),
    ("Turn the jar to the camera, then tip out two capsules.", "close", True, "Supplement panel"),
    ("Hold the two capsules close to the lens.", "close", True, "Listing: no grassy taste, no blending"),
    ("Set the jar beside your coffee cup.", "close", True, "Listing: support fresher breath*"),
    ("Lean on the counter and talk to the camera, hands free.", "medium", False, "Real season: January"),
    ("Pick the jar back up and hold it to the camera.", "close", True, "House close")],
4: [("Living room table. One capsule in each hand, close to the lens.", "close", True, "H028, looser wording; comment 'i thought u had to open the capsule' [80 likes]"),
    ("Look at the camera and nod, hands free.", "medium", False, "TikTok comments [92, 80 and 14 likes]"),
    ("Point at a glass of plain water. Do not open a capsule.", "close", True, "@daqueenceecee pours hers in water"),
    ("Shake your head and smile.", "close", False, "Answer"),
    ("Tip two capsules into your palm and pick up the water.", "close", True, "Listing directions"),
    ("Turn the jar so the front faces the camera.", "close", True, "Supplement panel + front of jar"),
    ("Put the lid on and set the jar down.", "close", True, "Listing: 60-day supply"),
    ("Slide a second jar into frame. If you have one jar, hold up two fingers.", "close", True, "Sells more units, same 60-day fact"),
    ("Hold the jar to the camera.", "close", True, "House close")],
5: [("Parked car, daylight. Hold the jar and start turning it.", "close", True, "H027, looser wording"),
    ("Tap the big gold 600 on the front.", "close", True, "@herfantasybox 'not every brand is the same' angle"),
    ("Look from the jar to the camera.", "medium", True, "600 mg is the total complex"),
    ("Point to each line on the back as you say it.", "close", True, "Supplement panel: 200 mg each"),
    ("Tap the lab test badge on the front.", "close", True, "Listing: every batch third-party lab tested"),
    ("Tip a few capsules into your palm.", "close", True, "Listing: free-from list"),
    ("Put all but two capsules back.", "close", True, "Listing directions + front of jar"),
    ("Look straight at the camera, jar out of frame.", "close", False, "Trust line"),
    ("Turn the front of the jar to the camera.", "close", True, "House close")],
}
def shots(n):
    t, L = lines()[n]
    assert len(L) == len(D[n]), (n, len(L), len(D[n]))
    return [{"direction": d, "line": l, "frame": f, "hand": h, "seconds": max(2, math.ceil(len(l.split()) / 3.4))} for l, (d, f, h, _) in zip(L, D[n])]
