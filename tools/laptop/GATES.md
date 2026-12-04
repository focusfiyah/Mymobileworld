# Gates: laptop workshop workflow (Ralph 2026-12-04, tapped "Yes, save it")

OWNS: tools/laptop/**, CLAUDE.md, handoff/**

Scope: save the "phone runs it, laptop builds it, Drive carries it" rule everywhere, make the Drive folder and a cheat sheet page.

- [ ] G1: Workflow home README has the 4 steps and the Laptop card template
  CHECK: python3 tools/laptop/gates_check.py G1
  EXPECT: G1_PASSED
  EVIDENCE: pending

- [ ] G2: Rule is in both repos' CLAUDE.md
  CHECK: python3 tools/laptop/gates_check.py G2
  EXPECT: G2_PASSED
  EVIDENCE: pending

- [ ] G3: Rule is in all handoff memory files of both repos, MEMORY_SHORT stays <= 2000 chars, paste copy matches
  CHECK: python3 tools/laptop/gates_check.py G3
  EXPECT: G3_PASSED
  EVIDENCE: pending

- [ ] G4: Drive folder "Laptop handoff" exists and its id is in the README
  CHECK: python3 tools/laptop/gates_check.py G4
  EXPECT: G4_PASSED
  EVIDENCE: pending

- [ ] G5: Live Google Doc refreshed and read back with the rule in it
  EVIDENCE: pending

- [ ] G6: Cheat sheet page published, link in the reply
  EVIDENCE: pending

- [ ] G7: Rule merged to main and pushed in Mymobileworld and Dayone-ai
  CHECK: python3 tools/laptop/gates_check.py G7
  EXPECT: G7_PASSED
  EVIDENCE: pending

- [ ] G8: Brain updated (short memory regenerated, job note, session log) and brain check prints BRAIN_OK
  EVIDENCE: pending
