"""Hooks, sources, delivery notes for the 5 scripts. The spoken lines live only in scripts.md."""
import re, math
from pathlib import Path
J = Path(__file__).parent
U = "https://www.tiktok.com/@shewiththeglow/video/"
def lines():
    out = {}
    for b in re.split(r"(?m)^## V", (J / "scripts.md").read_text())[1:]:
        h, *l = [x.strip() for x in b.strip().splitlines() if x.strip()]
        out[int(h[0])] = (h[2:], [tuple(x.split(": ", 1)) for x in l])
    return out
# per line: (what Grace does, frame, hand, where the line comes from)
D = {
1:[("Lean in like you're telling a friend a secret. Jar in your hand, down low.","close",True,"NEW hook. 'Listen,' is her mice video opener ("+U+"7696617399759555871); the idea is the 2.7M chlorophyll winner @notgabbysanmiguel"),
   ("Shake your head a little.","close",True,"Reddit: 'I shower every day, use deodorant'... 'Nobody has directly told me that I smell'"),
   ("Bring the jar up next to your face. Tip out two capsules on 'two.'","medium",True,"Front of jar: Body Odor Support*; listing: from within, 2 a day with water"),
   ("Drop your voice, look around, then point down.","close",True,"Her line: 'nobody has to know... That's between you and that orange' cart ("+U+"7683324669386132767)")],
2:[("Pull a deodorant out of your bag, brand turned away.","medium",True,"H061; same opener as her Mute video that sold ("+U+"7696231728855223582)"),
   ("Talk with your hands, like you've had enough.","close",False,"TikTok comment [98 likes]: 'been spending 100s on deodorants'"),
   ("Hold the jar up. Tip out two capsules.","close",True,"Front of jar + listing"),
   ("Drop the jar in the bag.","medium",True,"Listing: 60-day supply; her close: 'I linked it in the orange cart for you'")],
3:[("Make a face at a green drink or an empty shaker.","close",True,"H017 + her line 'You could not pay me to drink an energy drink like this' ("+U+"7652914939320880415)"),
   ("Count it on your fingers.","medium",False,"Her greens video: 'people fall off because it's not realistic' ("+U+"7622311561188740383)"),
   ("Hold the jar up, then two capsules close to the lens.","close",True,"Listing: no grassy taste, no blending; panel: chlorophyll, spirulina, chlorella"),
   ("Smile and point down.","medium",True,"Calls back to the fridge line; her close")],
4:[("Pretend to pull a capsule apart, then stop.","close",True,"NEW hook; TikTok comment [80 likes] 'i thought u had to open the capsule and pour them in water'"),
   ("Hold up a glass of plain water and make a face.","medium",True,"TikTok comment [14 likes] 'I thought you had to pour it out from the pill'"),
   ("Take two with water, then set the jar by your toothbrush.","close",True,"Listing: 2 once a day; support fresher breath*"),
   ("Pull the jar in close like you're guarding it.","medium",True,"Her two-unit closes ('grab two bags and do the whole house'); the sharing joke is new")],
5:[("Point at each bottle as you name it, brands turned away.","medium",True,"NEW hook, built like her wag bag video: 'You brought the water, you brought the batteries... But you forgot' ("+U+"7688848730010766622, 17.4K views)"),
   ("Wave your hand over the bottles.","medium",True,"Search data: 'how to smell good all day' is a top question on 3 sites"),
   ("Hold the jar up. Tip out two capsules.","close",True,"Front of jar + listing; her greens video: 'that's it. I'm done.'"),
   ("Set the jar in the middle of the bottles.","medium",True,"Her close: 'Tap that orange car[t] if you wanna add this to your routine' ("+U+"7622311561188740383)")]}
ALT = {1:[("H062","You know that moment when something smells funny and you have to sneak and check if it's you?"),("H065","Does anybody else smell their shirt before they walk in somewhere?")],
2:[("H080","You keep buying stronger deodorant when what you actually want is to stop thinking about it."),("H008","If you also hate when your deodorant gives up on you by lunch, look at this.")],
3:[("H010","Why did nobody make greens this easy sooner?"),("H005","One thing I cannot stand is washing a green smoothie cup.")],
4:[("H028","If you're wondering whether you open these or swallow them, watch."),("H105","I've seen chlorophyll everywhere, but nobody shows you how you're supposed to take it.")],
5:[("H108","I'm not going to tell you this is life changing. It's just really easy."),("H058","If you're a body spray person, you'll understand why I noticed this.")]}
ROOM = {1:"bedroom",2:"by the front door",3:"kitchen",4:"bathroom",5:"vanity or dresser"}
TXT = {1:"they'll never say it to your face 😭",2:"the backup deodorant people 😂",3:"greens without the grass 🌿",4:"do you open them or swallow them? 👀",5:"you forgot one thing ✨"}
def words(n): return sum(len(l.split()) for _, l in lines()[n][1])
def shots(n):
    L = lines()[n][1]; assert len(L) == len(D[n])
    return [{"direction": d, "line": l, "frame": f, "hand": h, "seconds": max(2, math.ceil(len(l.split()) / 3.4))} for (_, l), (d, f, h, _) in zip(L, D[n])]
