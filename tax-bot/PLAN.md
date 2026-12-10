# Tax bot: first plan

**Superseded 2026-12-10 (same day):** Ralph prepares the returns and the firm he works with files them, so sections 2 (preparer IDs, e-file) and 7 (filing costs) no longer apply. He asked for no limits: individuals and businesses, built creatively. What was built: `README.md`.

Written 2026-12-10 by Azariah for Ralph. Plan only: nothing built, no client data used, $0 spent.
Every fact below was checked on irs.gov (or the state or law site named) on 2026-12-10. Anything not checked says "to confirm".

## 1. The short answer

**Build a tax prep assistant, not a filing program.** The bot reads the client's tax forms, puts every number in one organized sheet, works out the return with a tested free tax calculator, and shows you a private review page with the result and the questions to ask the client. The return itself is then filed through approved tax software (or on paper), signed by you or the client.

Why not have the bot file the return itself:

- Filing electronically for other people takes an IRS e-file ID (EFIN) and IRS-approved software. Building approved software is years of IRS testing. Buying it is a yearly subscription.
- IRS Direct File, the free government filing site, was not offered in the 2026 season, its code is archived, and its page now returns "not found". Don't plan around it.
- The real work (and where mistakes happen) is collecting the right forms, putting each number on the right line, and catching what's missing. That's the part the bot does well.

**Order of work:** the retiree client first (Form 1040 with Social Security, pensions and investments), then working people with W-2s, then small businesses filed on the owner's return (Schedule C), and corporations and partnerships last, with a licensed partner signing.

**One rule above all:** client tax data is protected by federal law (section 7216). Nothing personal goes into git, the brain, Telegram or a shared Drive link. Section 3 covers how.

## 2. Before we touch real client data

What you need depends on one question: **are you being paid for this?**

| If you... | You need | Cost | Source |
|---|---|---|---|
| Help for free | Nothing from the IRS. A PTIN is not required for unpaid help. | $0 | [IRS: Do I need a PTIN?](https://www.irs.gov/tax-professionals/frequently-asked-questions-do-i-need-a-ptin) |
| Get paid, even a little | A PTIN (preparer tax ID) before you prepare any return. Renew every calendar year. Online, about 15 minutes. | $18.75 a year | [IRS: PTIN requirements](https://www.irs.gov/tax-professionals/ptin-requirements-for-tax-return-preparers) |
| Get paid and want to e-file for clients | An EFIN: apply in IRS e-Services as an "ERO". Background suitability check and fingerprints. Takes up to 45 days. | IRS fee not shown; fingerprint vendor fee to confirm | [IRS: Become an e-file provider](https://www.irs.gov/e-file-providers/become-an-authorized-e-file-provider) |
| Expect to file 11+ returns a year | You must e-file them (the client can still choose paper). Under 11, paper filing is fine. | - | [IRS: e-file requirement FAQ](https://www.irs.gov/e-file-providers/frequently-asked-questions-e-file-requirements-for-specified-tax-return-preparers-sometimes-referred-to-as-the-e-file-mandate) |
| Are paid and prepare New York returns | Register with NY Tax every calendar year. At 10+ paid NY returns you are a "commercial preparer": $100 fee plus free online coursework (16 hours the first year). Not registering: $250 a year penalty. | $0 or $100 | [NY Tax: preparer registration](https://www.tax.ny.gov/tp/reg/tpreg.htm) |

Optional, later: the IRS **Annual Filing Season Program** (18 hours of courses a year, including a 6-hour course with a test). It lets you speak to the IRS for clients whose returns you prepared. [IRS: AFSP](https://www.irs.gov/tax-professionals/annual-filing-season-program)

Paperwork for every client (I'll draft these in phase 0):

1. **Engagement letter:** what you do, what you don't, the fee, that the client is responsible for the numbers they give you.
2. **Section 7216 consent:** written OK from the client to use their tax information with our tools (an AI assistant and cloud storage). Required for any use beyond preparing the return. Penalties for misuse: up to $1,000 and a year in jail (criminal), $250 per disclosure (civil). [26 USC 7216](https://www.law.cornell.edu/uscode/text/26/7216), [26 USC 6713](https://www.law.cornell.edu/uscode/text/26/6713)
3. **Form 8879** (e-file signature OK), only if you e-file.

**Free options worth knowing for retirees:** TCE (Tax Counseling for the Elderly) and AARP Tax-Aide do free returns for people 60+, and they "specialize in questions about pensions and retirement-related issues unique to seniors". VITA is free for incomes around $70,000 or less. [IRS: free tax help](https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers). IRS Free File is closed until January 2027 (income limit $95,000; which year that applies to is to confirm). [IRS Free File](https://www.irs.gov/filing/irs-free-file-do-your-taxes-for-free)

## 3. Keeping client data safe

The law treats us like a tax office. The FTC Safeguards Rule names tax preparers and requires a **written security plan** (WISP), and the IRS says so too in Pub 4557. [IRS Pub 4557](https://www.irs.gov/pub/irs-pdf/p4557.pdf), [FTC Safeguards Rule](https://www.ftc.gov/business-guidance/resources/ftc-safeguards-rule-what-your-business-needs-know)

How we'll handle it:

- **The WISP:** I fill in the IRS's free template for small offices with our real setup. [IRS Pub 5708 (WISP template)](https://www.irs.gov/pub/irs-pdf/p5708.pdf)
- **No full Social Security numbers to the bot.** The math never needs them. You send forms with the SSN covered or cut off (last 4 digits are fine). You type full SSNs only into the filing software. Tax law also bars an SSN from going outside the US, even with consent.
- **One private Drive folder per client** inside a new "Tax clients (private)" folder: never "anyone with the link", shared only with you. (Grace's folders are open links. These must not be.)
- **Nothing personal in git, the brain, Telegram or review pages that leave your account.** The brain and the repo say "Client A (retiree)", never a name. Code is tested on made-up people only.
- **Work copies deleted** from the cloud session when a return is done. Final PDFs stay in the private Drive folder.
- A data breach of 500+ people must be reported to the FTC within 30 days (we will never hold that many, but the plan says what to do).

## 4. How the bot works

**Documents → Organizer → Calculator → Review page → Filing sheet → File**

1. **Intake.** You send photos or PDFs (SSN covered). The bot reads each form (PDFs through MarkItDown, photos by reading the image) and writes one **organizer**: every box of every form, with which document it came from. It also lists what's missing, compared with last year's return.
2. **Calculator.** The return is worked out by **PolicyEngine-US**, a free, open-source tax calculator that already has the 2026 numbers, the new senior deduction and New York tax (updated today, 2026-12-10). Our own code follows the IRS worksheets line by line (Social Security worksheet, pension taxable amount, capital gains) and the two must agree to the dollar. If they don't, it stops and shows why.
3. **Review page (your dashboard).** One private page per client: income by source, deductions, taxable income, tax, payments, refund or amount owed, compared with last year. Every number links to the form it came from and the IRS line it goes on. Flags and "questions for the client" at the top. A what-if box for planning (for example, giving to charity straight from an IRA).
4. **Filing sheet.** A line-by-line list (Form 1040 line, schedule, amount) to type into the filing software, or a filled 1040 PDF to print and mail.
5. **Checks before you see it:** the totals match the forms, nothing on the forms is left unused, last year's carryovers (capital losses) are carried, and the return passes the same tests every time (made-up test people built from the IRS examples in the publications).

**Where it lives:**

- A new private repo **focusfiyah/tax-bot**: the code, the IRS rules notes (each with its source link and tax year), and tests with made-up people. No client data, ever.
- A **tax-prep skill** in claude-skills, so any session (phone, laptop, claude.ai) follows the same steps.
- A **brain note** with status and lessons (no client names).

**Individuals and businesses are separate modules on one calculator:** "Individual (1040)" first, "Sole business (Schedule C)" second, "Companies (1120-S, 1065)" last. Each has its own intake checklist and review page layout.

**Kept current every year:** the IRS publishes the next year's numbers each fall and the forms in December and January. Each January the bot's rules notes are re-checked against the new publications before the first return.

## 5. The retiree return (first client)

**Which year:** tax year 2026, due **April 15, 2027**. Clients usually get their 2026 forms (SSA-1099, 1099-R, brokerage 1099s) by early February. If any earlier years were never filed, say so: those come first.

**Do now:** if the client has no tax taken out of their Social Security or pension, the last 2026 estimated payment is due **January 15, 2027**. [IRS Form 1040-ES](https://www.irs.gov/forms-pubs/about-form-1040-es). The bot can work out whether one is needed from their 2025 return.

**Forms to collect:**

- SSA-1099 (Social Security; also shows Medicare premiums paid)
- 1099-R (pensions, IRA and 401(k) withdrawals, annuities)
- 1099-INT, 1099-DIV, 1099-B (or one combined brokerage 1099), 1099-OID
- K-1s, if they own part of a partnership or trust
- Form 1098 (mortgage interest), property tax bills, large medical costs, charity receipts
- Estimated tax payments made in 2026 (dates and amounts)
- Their 2025 federal and state returns (for carryovers and comparison)
- Anything new in 2026: a home sold, a part-time job, a move, a spouse's death or a marriage

**What the bot works out:**

| Item | How it works | Source |
|---|---|---|
| Social Security | Up to 85% can be taxable, depending on other income plus half of benefits, over $25,000 (single) or $32,000 (married filing jointly). | [Pub 915](https://www.irs.gov/publications/p915) |
| Pensions and IRA withdrawals | Usually fully taxable; less if they paid in after-tax money (Simplified Method). | [Pub 575](https://www.irs.gov/publications/p575) |
| Required withdrawals (RMDs) | Checks the required IRA withdrawal was taken; a missed one carries a penalty. | [Pub 590-B](https://www.irs.gov/publications/p590b) |
| Interest, dividends, sales of stock | Qualified dividends and long-term gains get lower rates; losses carry forward. | [Pub 550](https://www.irs.gov/publications/p550) |
| Standard deduction 2026 | $16,100 single, $32,200 married filing jointly, $24,150 head of household. | [IRS 2026 numbers](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill) |
| Extra deduction for 65+ | $2,050 single, $1,650 per married person (to confirm on the IRS PDF itself). | same |
| **New senior deduction** | $6,000 per person 65+ ($12,000 for a couple), tax years 2025 to 2028, on top of the above, even when itemizing. Shrinks by 6% of income over $75,000 (single) or $150,000 (joint). Needs a valid SSN; married couples must file jointly. Claimed on Schedule 1-A. | [IRS: senior deduction](https://www.irs.gov/newsroom/one-big-beautiful-bill-act-tax-deductions-for-working-americans-and-seniors), [Schedule 1-A](https://www.irs.gov/newsroom/schedule-1-a-additional-deductions-what-to-know-about-the-new-form) |
| Itemize or not | Compares itemized deductions with the standard deduction and picks the bigger. | [Pub 17](https://www.irs.gov/publications/p17) |
| State return | Depends on the state. New York, for example, doesn't tax Social Security and has a pension exclusion for 59½+ (to confirm when we know the state). | - |

2026 tax brackets (single / married filing jointly): 10% from $0, 12% over $12,400 / $24,800, 22% over $50,400 / $100,800, 24% over $105,700 / $211,400, 32% over $201,775 / $403,550, 35% over $256,225 / $512,450, 37% over $640,600 / $768,700.

The IRS guide written for this client: [Pub 554, Tax Guide for Seniors](https://www.irs.gov/publications/p554).

## 6. Businesses (later)

- **Step 1, sole businesses and one-owner LLCs:** Schedule C (profit and loss), Schedule SE (self-employment tax), the 20% business income deduction (Form 8995). The bot can also sort bank and card statements into Schedule C lines every month, so April is easy. That monthly bookkeeping could be a paid service of its own.
- **Step 2, S-corps, partnerships and corporations** (Forms 1120-S, 1065, 1120): separate returns with their own rules and deadlines. My advice: partner with an Enrolled Agent or CPA who reviews and signs these, while the bot does the prep. We can grow into it once the individual side runs smoothly.

## 7. Cost

| Item | Cost |
|---|---|
| Building the bot (PolicyEngine-US, MarkItDown, our code, review pages) | $0 |
| Each return (reading forms, calculating, review page) | $0 |
| PTIN, only if paid | $18.75 a year |
| NY registration, only if paid NY returns (10+ = $100) | $0 or $100 a year |
| E-filing for clients: EFIN + professional tax software | EFIN application, plus a software subscription (prices to check before you decide) |
| Cheapest start | $0 to $18.75: we prepare it, the return goes on paper or the client files it with our filing sheet |

## 8. Decisions for you (I'll ask as tap questions when you're done reading)

1. **Paid or free?** Are you charging this client? (Decides the PTIN and state registration.)
2. **Which state** does the client live in? (Adds the state return.)
3. **How it gets filed:** paper / client files with our sheet (cheapest), you get an EFIN and pro software (takes up to 45 days, so apply in December), or a licensed partner signs.
4. **Home for the code:** a new private repo focusfiyah/tax-bot (recommended), or a folder in Mymobileworld.
5. **Any past years unfiled**, and is the client still in time for the January 15 estimated payment?

**Next steps once you answer:**

- **Phase 0, this week:** paperwork drafts (engagement letter, 7216 consent, WISP), the private Drive folder, the client's form checklist to send them.
- **Phase 1, 1-2 sessions:** build the intake + calculator + review page and test it on made-up retirees until it matches the IRS examples to the dollar.
- **Phase 2, late January to February:** the client's forms arrive, the bot drafts the return, you review it on the page, we file.
- **Phase 3:** W-2 workers, then Schedule C businesses.
