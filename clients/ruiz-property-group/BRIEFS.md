# BRIEFS: Ralph's $10k brief, converted and checked (2026-12-06, nothing built)
Source: brief/BRIEF.md (relayed from session_01Y1Pt3r7psMDVgN7UwzY977), converted with markitdown (MD_OK, 4630 chars). Three markdowns: Project Rules, Design System, Site Architecture. Usable: yes, complete enough to build from. Colors are Ruiz's own (brick #B7432A, bluestone #1D3646, ink #14212B, stone #F3F4F1), NOT Day One blue (#1F4FE0, proposal only).

## Conflicts and gaps (for Ralph to rule on)
1. Eyebrow/kicker labels: brief requires them; Impeccable craft floor bans them (gate G1 of round 1). Needs his call.
2. Stack: Next.js + Tailwind + framer-motion + shadcn vs our static HTML on Netlify zip deploys. A Next static export can deploy the same way; confirm. Build/test is local, deploy stays 15 credits each (backup ~120/300).
3. Motion: brief has reveals on every section + card image zoom; our motion budget allows one authored scroll moment, transitions only on state changes. framer-motion vs GSAP/Transitions.dev (free-only stack). Needs his call.
4. Invented numbers: 4.9 stars, 1,200+ units, 98.4% occupancy, <14 days lease-up, $0 hidden fees, 3 reviews, 8%/10% fee tiers, neighborhood rent/vacancy. None are Luigi's. Proposal: clearly marked SAMPLE on the review page, real or removed before any live deploy.
5. Business mismatch: blueprint is a pure rental manager. Luigi also buys, fixes and flips; his We Buy Houses page and seller flow (round 1) are absent from the blueprint. Keep as a third audience?
6. /portals needs a property-management system (AppFolio/Buildium); unknown if Luigi has one. Resident/Owner Portal button would be a dead link.
7. Scope: homepage + /properties + /owners + /portals + keeping the two round-1 pages is more than the $750 (+$200 per extra page).
8. Fonts: brief Plus Jakarta Sans + Inter vs live Archivo + Hanken Grotesk. Ralph kept the colors only; fonts unconfirmed.
9. Unsplash URLs in the brief vs our rule (licensed files saved locally via free-assets, SOURCES.md); I would use local Pexels/Unsplash downloads, not hotlinks.
10. Listings: sample properties are fake addresses. Luigi gave no real listings.
11. Reference screenshots (Webflow Showcase/Land-book): free via camofox; used as study only, never copied.

## Plan once he rules (all $0, no deploy)
Build locally -> Impeccable detect, Polish review, motion_check, Playwright 390/1440 -> private review artifact -> deploy only on his tap with credit count.
