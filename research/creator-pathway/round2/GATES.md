# Gates: Creator Pathway round 2 (Skool re-pull + mycreatorpathway.com portal pull + USE)

OWNS: research/creator-pathway/round2/**

Scope (Ralph 2026-11-29): pull everything from skool.com/creator-pathway-9391 (all classroom sections, community, files, videos) and everything from mycreatorpathway.com/portal (Grace's login, every tool and page) into ONE searchable set in Drive + Brain, then USE it: new findings go into the playbooks, gates and skills the same session. Logins come from Ralph's Telegram, never printed or stored. Work files live in the scratchpad; course content goes to Drive, not git.

- [x] G1: Skool login works and the classroom tree is crawled (every section, every lesson listed with id)
  CHECK: python3 verify.py skool_tree
  EXPECT: SKOOL_TREE_OK

  EVIDENCE: 2026-11-29 re-run printed SKOOL_TREE_OK
- [x] G2: every Skool lesson has its text, files and video transcript (or a stated reason)
  CHECK: python3 verify.py skool_content
  EXPECT: SKOOL_CONTENT_OK

  EVIDENCE: 2026-11-29 re-run printed SKOOL_CONTENT_OK
- [x] G3: Skool community posts saved (coaching + everything new since 2026-11-09)
  CHECK: python3 verify.py community
  EXPECT: COMMUNITY_OK

  EVIDENCE: 2026-11-29 re-run printed COMMUNITY_OK
- [x] G4: portal logged in and every /portal page and sub-page crawled, text saved
  CHECK: python3 verify.py portal
  EXPECT: PORTAL_OK

  EVIDENCE: 2026-11-29 re-run printed PORTAL_OK
- [x] G5: what is NEW since 2026-11-09 listed (lessons, files, posts, portal tools) against the old pull
  CHECK: python3 verify.py whatsnew
  EXPECT: WHATSNEW_OK

  EVIDENCE: 2026-11-29 re-run printed WHATSNEW_OK
- [x] G6: one master set built (one doc per area + one INDEX with every item and where it is), in Drive folder "Creator Pathway (Skool course)" under 2026-11-29
  CHECK: python3 verify.py master
  EXPECT: MASTER_OK

  EVIDENCE: 2026-11-29 re-run printed MASTER_OK
- [x] G7: findings written for the new material, each item with its source; ANALYSIS.md gets a Round 3 section
  CHECK: python3 verify.py analysis
  EXPECT: ANALYSIS_OK

  EVIDENCE: 2026-11-29 re-run printed ANALYSIS_OK
- [x] G8: USE: new rules wired into grace/PLAYBOOK.md, RALPH.md, hook library or gate where they fit, listed in USED.md with the file and line changed
  CHECK: python3 verify.py used
  EXPECT: USED_OK

  EVIDENCE: 2026-11-29 re-run printed USED_OK
- [x] G9: Brain note updated, tools/brain/check.py prints BRAIN_OK, push + email + Telegram sent to Ralph with the links
  EVIDENCE:
  EVIDENCE: 2026-11-29 BRAIN_OK (526 notes); vault merged to main 584cc32; Mymobileworld b6aeb54 and Dayone-ai 067d873 merged to main; review page https://claude.ai/artifact/SsB2zpvdHzSAAujiDSmrwr ; Drive https://drive.google.com/drive/folders/1Hn9BE7g3Y7CZgMmWsjXNl2ZJEQ1DZU9e ; push + email + Telegram sent (no done/checkmark: waiting on Ralph)
