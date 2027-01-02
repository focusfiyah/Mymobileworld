# Gates: Azariah calls me, plan
- [x] G1: Five scripts
  CHECK: python3 -c "from scripts import V;print('FIVE_SCRIPTS' if len(V)==5 else 'no')"
  EXPECT: FIVE_SCRIPTS
  EVIDENCE: automatic-evidence=v1; definition-sha256=df463f0e456ac496916ceeaae8a0bbc19bf3466eff6e6652b95dcf3f6720509b; exit=0; EXPECT=matched; output-sha256=b9edcd9973b8aa800319c75c6fb493e4ec786ae2a8358bf10c7bd6cf866df663; output-bytes=13; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/azariah-calls; path=34ae6dbaca3f/16 entries
- [x] G2: Every opening line scores 50 or more
  CHECK: python3 /home/user/Mymobileworld/.claude/skills/reels-script/scripts/hookscore.py hooks.txt | awk '/WEAK/{w=1} END{if(!w)print "HOOKS_PASS"; else print "weak"}'
  EXPECT: HOOKS_PASS
  EVIDENCE: automatic-evidence=v1; definition-sha256=2eb13df261594502ba883c53a05065953f3619442c4ed4c3218917f29c3a1950; exit=0; EXPECT=matched; output-sha256=2d7ebfb6adf92e0b12231f5eddec0638e5bc38a54cffa15876f68fc62ba692c9; output-bytes=11; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/azariah-calls; path=34ae6dbaca3f/16 entries
- [x] G3: Every script ends with follow then comment
  CHECK: python3 -c "from scripts import V;print('ENDINGS_PASS' if all(l[3][-1][1].index('Follow')<l[3][-1][1].index('comment') for l in V) else 'no')"
  EXPECT: ENDINGS_PASS
  EVIDENCE: automatic-evidence=v1; definition-sha256=5860f260c0cd55b7a93634316b6f6c1257a025dde68582cc712121549cb0db77; exit=0; EXPECT=matched; output-sha256=602ccaf14cbb76557ba83724c76f7506da7621bb3e46992727950fb29de11703; output-bytes=13; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/azariah-calls; path=34ae6dbaca3f/16 entries
- [x] G4: Review page is dark in a light-mode browser
  CHECK: node render_check.js
  EXPECT: DARK_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=cd6d808c1a95e4a824da6baa04fc9f02b43bbd049af2772ec32e685de7dbaf12; exit=0; EXPECT=matched; output-sha256=5d57417f15cfe7f596b0ffdc2a7f3c20a5b3b71395e0e9e6dd89acd88093ce05; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/azariah-calls; path=34ae6dbaca3f/16 entries
