# Gates: Tax bot build v1 (2026-12-10)

Job: Ralph tapped "Build now": a tax prep assistant for individuals (any type) and businesses (1120-S, 1065, 1120), NY state, entry sheet by form + line (software unknown), review page per client, creative savings ideas, tested on made-up clients. $0.

- [x] G1: Unit tests pass (hand-worked IRS examples, individual and business)
  CHECK: bash tools/run_tests.sh
  EXPECT: TESTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=bad4c800b56f679e8be35b2edcde572497babe6b92a0520c06c0372dfc9106cc; exit=0; EXPECT=matched; output-sha256=304fd0ce18f1c2d7b52b17dbebf58c43817c8bdad3e3226658f9313d367a5b17; output-bytes=108; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
- [x] G2: Our federal engine agrees with PolicyEngine-US (AGI, taxable income, total tax within $25) and NY tax is produced, on every made-up individual client
  CHECK: bash tools/crosscheck.sh
  EXPECT: CROSSCHECK_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=a94009902412a18989aef615b8a6952d5775f0108d1045d8619325b15db2ee15; exit=0; EXPECT=matched; output-sha256=8f3c25f55f33adf5779cc126ee157225392246567218c72c3c2d023d6baef4b6; output-bytes=24; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
- [x] G3: Every example client produces an entry sheet (CSV) and a review page (HTML) with all sections
  CHECK: bash tools/build_examples.sh
  EXPECT: OUTPUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=6289d407e013c60f6b5318994fba775e9771b7b8861d9e3084e23374f04c456c; exit=0; EXPECT=matched; output-sha256=361943c0c5bd91b7a19cd3fd5716a4b5b60b6ce850223a5fb73cae0809eabdf4; output-bytes=14; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
- [x] G4: Every 2026 number in the rules file carries a source link
  CHECK: python3 tools/check_rules.py
  EXPECT: RULES_SOURCED
  EVIDENCE: automatic-evidence=v1; definition-sha256=a5c709f5b0c07569745bc6b7593c0b45815a5359faf15cc546afa16c2a876e5c; exit=0; EXPECT=matched; output-sha256=3f8ae80cb7fea527c91a7ec4089c451fad6daa9a0eeccf232406d2fee12075eb; output-bytes=17; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
- [x] G5: No client data can be committed (clients/ ignored, no SSN-shaped strings in tracked files)
  CHECK: python3 tools/privacy_check.py
  EXPECT: NO_PII
  EVIDENCE: automatic-evidence=v1; definition-sha256=822e2ff7a13e82cfa08499ab12930f257f27d79ef4c8d30d9a540740748855b3; exit=0; EXPECT=matched; output-sha256=e9530f51ec5c644037f5f494bfe7eb735ee8fda113c1ab7f5af98d232786ee45; output-bytes=16; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
- [x] G6: Review page published to Ralph (manual: artifact URL)
  EVIDENCE: https://claude.ai/artifact/WaJqRtRNiHZnYhWvXWbRiP (11 made-up clients, checked at 1000px and 390px with no JS errors, 2026-12-10)
- [x] G7: Brain updated and check passes
  CHECK: cd /home/user/Mymobileworld && python3 tools/brain/check.py --terms "tax bot,PolicyEngine,entry sheet,1120-S"
  EXPECT: BRAIN_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=73b16993defa36c824e4d685bf1592f9089491c7fd957c56047c026bd6a66841; exit=0; EXPECT=matched; output-sha256=0019e71b60c0c4a3c928b1567f80c36f3272f7b3035b1b5e1dda256441163b62; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=e644736afe1e/16 entries
