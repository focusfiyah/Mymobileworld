# Gates: Tax bot build v1 (2026-12-10)

Job: Ralph tapped "Build now": a tax prep assistant for individuals (any type) and businesses (1120-S, 1065, 1120), NY state, entry sheet by form + line (software unknown), review page per client, creative savings ideas, tested on made-up clients. $0.

- [ ] G1: Unit tests pass (hand-worked IRS examples, individual and business)
  CHECK: bash tools/run_tests.sh
  EXPECT: TESTS_OK
- [ ] G2: Our federal engine agrees with PolicyEngine-US (AGI, taxable income, total tax within $25) and NY tax is produced, on every made-up individual client
  CHECK: bash tools/crosscheck.sh
  EXPECT: CROSSCHECK_OK
- [ ] G3: Every example client produces an entry sheet (CSV) and a review page (HTML) with all sections
  CHECK: bash tools/build_examples.sh
  EXPECT: OUTPUTS_OK
- [ ] G4: Every 2026 number in the rules file carries a source link
  CHECK: python3 tools/check_rules.py
  EXPECT: RULES_SOURCED
- [ ] G5: No client data can be committed (clients/ ignored, no SSN-shaped strings in tracked files)
  CHECK: python3 tools/privacy_check.py
  EXPECT: NO_PII
- [ ] G6: Review page published to Ralph (manual: artifact URL)
- [ ] G7: Brain updated and check passes
  CHECK: cd /home/user/Mymobileworld && python3 tools/brain/check.py --terms "tax bot,PolicyEngine,entry sheet,1120-S"
  EXPECT: BRAIN_OK
