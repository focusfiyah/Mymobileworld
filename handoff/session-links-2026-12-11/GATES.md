# GATES: Session links rule (Ralph 2026-12-11)

- [x] G1: Mymobileworld CLAUDE.md has the Session links stub and working-rules.md the full text
  CHECK: grep -c "Session links: sessions talk to each other" CLAUDE.md rules/working-rules.md | grep -c ":1" | grep -q 2 && echo G1_OK
  EXPECT: G1_OK
  CWD: /home/user/Mymobileworld
  EVIDENCE: automatic-evidence=v1; definition-sha256=5be244309f696298be92301be0562271ff6f9919e8ba0a9ce3dffc6c3b8b09bd; exit=0; EXPECT=matched; output-sha256=12f841018a5fb79f124a27a4fae08421644bf1e3d94346a382aff5761ae59efb; output-bytes=6; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=295cdf990c4f/16 entries
- [x] G2: Dayone-ai CLAUDE.md has the rule
  CHECK: grep -q "Session links: sessions talk to each other" CLAUDE.md && echo G2_OK
  EXPECT: G2_OK
  CWD: /home/user/Dayone-ai
  EVIDENCE: automatic-evidence=v1; definition-sha256=4b6b78880db6c066aeec442c5cb6b34ab19949a664186568e2371c5429b17d80; exit=0; EXPECT=matched; output-sha256=e08b6024499f7063fc7e93eefd5be0951553d7144840d659c4857e5c5c167691; output-bytes=6; shell=/bin/sh; cwd=/home/user/Dayone-ai; path=295cdf990c4f/16 entries
- [x] G3: Laptop README card asks for the send_message allow rule and says the cloud reads results itself
  CHECK: grep -q "mcp__claude-code-remote__send_message" tools/laptop/README.md && grep -q "reads the laptop session" tools/laptop/README.md && echo G3_OK
  EXPECT: G3_OK
  CWD: /home/user/Mymobileworld
  EVIDENCE: automatic-evidence=v1; definition-sha256=9e705ad0aa2e1cdd58fcedc348c689077b9ec247eafb072b2a7e4e6dd96d0c7a; exit=0; EXPECT=matched; output-sha256=0bfc4273b320f03e14e34bfa2b5ef6d79dc9a76d7611258d18443e32b2bd1c80; output-bytes=6; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=295cdf990c4f/16 entries
- [x] G4: All handoff memory files in both repos carry the rule; MEMORY_SHORT stays <= 2000 chars
  CHECK: out=$(for r in Mymobileworld Dayone-ai; do for f in REMEMBER_ME.txt REMEMBER_ME_paste.txt GLOBAL_MEMORY.md CLAUDE_PREFERENCES.txt MEMORY_SHORT.txt; do grep -qi "session links\|sess links" $r/handoff/$f || echo MISSING $r/$f; done; [ $(wc -c < $r/handoff/MEMORY_SHORT.txt) -le 2000 ] || echo TOO_LONG $r; done); [ -z "$out" ] && echo G4_OK || echo "$out"
  EXPECT: G4_OK
  CWD: /home/user
  EVIDENCE: automatic-evidence=v1; definition-sha256=4ce12a928259ca768900ecc0ce1cca37debe4a83238e6c04bf9eb2d7a6318ce1; exit=0; EXPECT=matched; output-sha256=b8f5e465482816c1bfe95bcea44066b3332753a330cc8df76406aee3cf99109a; output-bytes=6; shell=/bin/sh; cwd=/home/user; path=295cdf990c4f/16 entries
- [x] G5: Short memory regenerated and has the rule
  CHECK: grep -q "Session links" "Brain/Short memory.md" && echo G5_OK
  EXPECT: G5_OK
  CWD: /home/user/obsidian-vault
  EVIDENCE: automatic-evidence=v1; definition-sha256=41c4ed1db7737099372053e54555e08f1ad862cf928888e22e4a449b7d8b0938; exit=0; EXPECT=matched; output-sha256=3d5b7ab8be7a5a18bf0bc2e395bb5828a8970dd3f5f4f8278dc6353d48e84023; output-bytes=6; shell=/bin/sh; cwd=/home/user/obsidian-vault; path=295cdf990c4f/16 entries
- [x] G6: Both repos pushed: origin/main contains the rule
  CHECK: for r in Mymobileworld Dayone-ai; do (cd $r && git fetch -q origin main && git show origin/main:CLAUDE.md | grep -q "Session links: sessions talk" && echo PUSHED_$r); done | sort | tr '\n' ' ' | grep -q "PUSHED_Dayone-ai PUSHED_Mymobileworld" && echo G6_OK
  EXPECT: G6_OK
  CWD: /home/user
  EVIDENCE: automatic-evidence=v1; definition-sha256=1543abf6d753eda608e578d993fc47323974ef292f0b5625d44820f89c957a12; exit=0; EXPECT=matched; output-sha256=b3b483628088f72e369972e5dd469414996a30e264b483a209f9f414fc410b72; output-bytes=6; shell=/bin/sh; cwd=/home/user; path=295cdf990c4f/16 entries
- [x] G7: Live Google Doc refreshed with the rule (manual: read back the new doc, id in LIVE_DOC.txt)
  EVIDENCE: 2026-12-11 06:56 UTC doc 1Dd0OLr-zkYr6ha0UJFdkR54cP7ma7XYbGl7Rtd5CBUE read back with the Drive connector; text "Session links: sessions talk to each other" found; old doc 1S36eje3... trashed (Composio success).
- [x] G8: Brain check passes
  CHECK: python3 tools/brain/check.py --terms "session links, laptop done, trust tap, send_message, copy and paste" 2>&1 | tail -1
  EXPECT: BRAIN_OK
  CWD: /home/user/Mymobileworld
  EVIDENCE: automatic-evidence=v1; definition-sha256=8a41d3a2288529b334acb7b087fc21f44710d09e74cc4c7a635970dc484784e2; exit=0; EXPECT=matched; output-sha256=f0f932cf76602ab464e992a60ff6314522865a1af9a2e4f94455681426d70c87; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=295cdf990c4f/16 entries
- [x] G9: Anthropic feedback note written in the brain note
  CHECK: grep -q "## Note to Anthropic" "Brain/Jobs/Session links.md" && echo G9_OK
  EXPECT: G9_OK
  CWD: /home/user/obsidian-vault
  EVIDENCE: automatic-evidence=v1; definition-sha256=9f005920606195364e565263e61fbe8b07c88102368edc571be55ed0b7db77b0; exit=0; EXPECT=matched; output-sha256=d44b06f1accc5f056eddfe9c1f5a953c0e354a925f8e57cbdeb8e236ca0896dd; output-bytes=6; shell=/bin/sh; cwd=/home/user/obsidian-vault; path=295cdf990c4f/16 entries
