# GATES: Session links rule (Ralph 2026-12-11)

- [ ] G1: Mymobileworld CLAUDE.md has the Session links stub and working-rules.md the full text
  CHECK: grep -c "Session links: sessions talk to each other" CLAUDE.md rules/working-rules.md | grep -c ":1" | grep -q 2 && echo G1_OK
  EXPECT: G1_OK
  CWD: /home/user/Mymobileworld
- [ ] G2: Dayone-ai CLAUDE.md has the rule
  CHECK: grep -q "Session links: sessions talk to each other" CLAUDE.md && echo G2_OK
  EXPECT: G2_OK
  CWD: /home/user/Dayone-ai
- [ ] G3: Laptop README card asks for the send_message allow rule and says the cloud reads results itself
  CHECK: grep -q "mcp__claude-code-remote__send_message" tools/laptop/README.md && grep -q "reads the laptop session" tools/laptop/README.md && echo G3_OK
  EXPECT: G3_OK
  CWD: /home/user/Mymobileworld
- [ ] G4: All handoff memory files in both repos carry the rule; MEMORY_SHORT stays <= 2000 chars
  CHECK: for r in Mymobileworld Dayone-ai; do for f in REMEMBER_ME.txt REMEMBER_ME_paste.txt GLOBAL_MEMORY.md CLAUDE_PREFERENCES.txt MEMORY_SHORT.txt; do grep -qi "session links\|sess links" $r/handoff/$f || echo MISSING $r/$f; done; done; for r in Mymobileworld Dayone-ai; do [ $(wc -c < $r/handoff/MEMORY_SHORT.txt) -le 2000 ] || echo TOO_LONG $r; done; echo G4_DONE
  EXPECT: ^G4_DONE\s*$
  CWD: /home/user
- [ ] G5: Short memory regenerated and has the rule
  CHECK: grep -q "Session links" "Brain/Short memory.md" && echo G5_OK
  EXPECT: G5_OK
  CWD: /home/user/obsidian-vault
- [ ] G6: Both repos pushed: origin/main contains the rule
  CHECK: for r in Mymobileworld Dayone-ai; do (cd $r && git fetch -q origin main && git show origin/main:CLAUDE.md | grep -q "Session links: sessions talk" && echo PUSHED_$r); done
  EXPECT: PUSHED_Mymobileworld\s+PUSHED_Dayone-ai
  CWD: /home/user
- [ ] G7: Live Google Doc refreshed with the rule (manual: read back the new doc, id in LIVE_DOC.txt)
- [ ] G8: Brain check passes
  CHECK: python3 tools/brain/check.py --terms "session links, laptop done, trust tap, send_message, copy and paste" 2>&1 | tail -1
  EXPECT: BRAIN_OK
  CWD: /home/user/Mymobileworld
- [ ] G9: Anthropic feedback note written in the brain note
  CHECK: grep -q "## Note to Anthropic" "Brain/Jobs/Session links.md" && echo G9_OK
  EXPECT: G9_OK
  CWD: /home/user/obsidian-vault
