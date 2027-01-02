# BF-DMI-01 — Cross-Case Decision Patterns (Public Cohort Only)

**Synthesis Date (UTC):** `2026-12-30`  
**Source Corpus:** [`public-case-register.md`](public-case-register.md) — **18 verified public cases** (`DMI-C1-01` through `DMI-C8-02`) across 8 purchasing-decision categories  
**Denominator Rule:** Every prevalence count below uses the **exact public cohort denominator `n = 18`** (e.g., `5 / 18` public cases). Zero patterns are generalized to all firms or extrapolated beyond this purposive public sample.  
**Data Integrity Rule:** Facts are separated explicitly from analytical inference. All numbers come verbatim from `public-case-register.md`; undisclosed values are stated as `Not publicly disclosed`. No excluded candidates are counted in denominators.

---

## 1. Cohort Scope & Analytical Guardrails

This synthesis covers **only** the `18` verified public organizational purchasing decisions documented in `public-case-register.md` (`13` Tier 1 primary regulatory/audit/procurement records [`72.2%`] and `5` Tier 2 primary engineering/intergovernmental records [`27.8%`]; `0` Tier 3/4-only cases).

Key sample-composition guardrails that bound all claims below:
- **Purposive, non-random sample (`n = 18`):** Cases were selected to populate 8 specific decision categories with high public evidence transparency. **Prevalence counts measure presence in this register, not population base rates.**
- **Sector skew:** Only `2 / 18` (`11.1%`) are software/cloud companies (`Dropbox`, `37signals`); `16 / 18` span public agencies/municipalities (`6`), banking/fintech (`2`), aviation/maritime/transit (`3`), higher education/EdTech (`2`), healthcare (`1`), scientific research (`1`), and public media (`1`).
- **Survivorship & disclosure skew:** Disasters, regulatory filings, and public-sector procurements leave far denser paper trails than quiet private-sector renewals. Unaudited figures (`DMI-C4-01`, early `DMI-C2-02` estimates, `DMI-C7-01` counterfactual AI savings) are flagged explicitly.
- **No universal rules:** **Every** pattern below carries evidence confidence of **`Moderate`** or **`Limited`**. None supports claiming universal validity from `n = 18`.
- **Minor secondary-link flag carried forward:** One secondary link in `DMI-C6-03` (`zdnet.com`) returned HTTP 404 during the `2026-12-30` URL audit; all `DMI-C6-03` facts used here are anchored in Tier 2 EU OSOR / RIS München and live corroborating reports.

---

## 2. Pattern × Category Coverage Matrix (`DMI-C1-01`..`DMI-C8-02`)

**Key:** `●` = Primary supporting case (counted in denominator) · `◐` = Partial / adjacent nuance (not counted) · `×` = Documented counter-tension or negative contrast (not counted) · `·` = Not directly evidenced

| Case ID | Cat. | Organization (Short) | `PAT-01` | `PAT-02` | `PAT-03` | `PAT-04` | `PAT-05` | `PAT-06` | `PAT-07` | `PAT-08` | `PAT-09` | `PAT-10` |
|---|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `DMI-C1-01` | 1 | UK DVLA (`PACT` exit) | ● | ● | · | ◐ | · | · | · | · | ● | ● |
| `DMI-C1-02` | 1 | Monzo Bank (FPS gateway) | ● | · | · | ● | ● | · | · | ● | · | · |
| `DMI-C1-03` | 1 | Dropbox (Magic Pocket) | · | · | ● | ● | ● | · | · | ● | ● | · |
| `DMI-C2-01` | 2 | CERN (`MAlt` / Workplace) | · | ● | ● | · | ● | · | · | · | · | · |
| `DMI-C2-02` | 2 | French Gendarmerie (`GendBuntu`) | · | ● | ● | ● | ● | · | · | · | ● | · |
| `DMI-C3-01` | 3 | Maine DMR (Dam design RFP) | ● | · | · | · | · | ● | · | · | · | · |
| `DMI-C3-02` | 3 | Newark, DE (Audit RFP) | ● | · | · | · | · | ● | · | · | · | · |
| `DMI-C4-01` | 4 | 37signals (Cloud exit) | · | ● | ◐ | ● | ● | · | · | · | ● | · |
| `DMI-C4-02` | 4 | Schleswig-Holstein (MS exit) | · | ● | ● | ● | · | ◐ | · | ● | ● | ◐ |
| `DMI-C5-01` | 5 | U.S. VA (`VistA` → Cerner) | × | · | · | × | · | × | · | ● | ● | ● |
| `DMI-C5-02` | 5 | BBC (`DMI` → modular) | × | · | · | × | · | · | · | ● | · | ● |
| `DMI-C6-01` | 6 | UW System (`PeopleSoft` → Workday) | · | · | · | × | · | ◐ | · | ● | ● | ● |
| `DMI-C6-02` | 6 | Southwest (Sabre → Altéa) | · | ● | ◐ | ● | · | · | · | ◐ | · | · |
| `DMI-C6-03` | 6 | City of Munich (`LiMux` → Win 10) | · | · | ● | · | · | · | ● | ● | ● | ● |
| `DMI-C7-01` | 7 | Klarna (OpenAI CS + SaaS) | ● | · | ● | · | ● | · | · | · | ● | · |
| `DMI-C7-02` | 7 | Duolingo (GenAI content) | ◐ | · | ● | · | ● | · | ◐ | · | ● | · |
| `DMI-C8-01` | 8 | USMX / ILA (Port automation) | · | ● | · | · | × | · | ● | · | · | ◐ |
| `DMI-C8-02` | 8 | NY State / MTA (Congestion) | · | · | · | · | · | · | ● | · | · | ● |
| **Primary Count** | — | **`n = 18` Public Cases** | **`5/18`** | **`7/18`** | **`7/18`** | **`6/18`** | **`7/18`** | **`2/18`** | **`3/18`** | **`7/18`** | **`10/18`** | **`6/18`** |
| **Confidence** | — | *(None universal at `n = 18`)* | Mod. | Mod. | Mod. | Mod. | Mod. | Ltd. | Ltd. | Mod. | Mod. | Mod. |

**Pattern Legend:**
- `PAT-01` — Residual Accountability Asymmetry Overrides Low-Bid / Delegation Economics
- `PAT-02` — Natural Contract Expiries & Pricing/Upgrade Cliffs Time Major Exits
- `PAT-03` — Hybrid Boundaries & Last-Mile Exceptions Persist (Healthy Perimeter vs. Dual-Stack Tax)
- `PAT-04` — Staged / Perimeter-First Sequencing De-Risks Core Transitions
- `PAT-05` — Scale-Threshold Unit-Economics Reversal (Rent → Own / Automate)
- `PAT-06` — Scope Normalization & Blinded Technical-First Scoring Defeat Headline Low-Bid Anchoring
- `PAT-07` — Credible Hold-Up Leverage & Concentrated-Cost Asymmetry Block Positive-NPV Changes
- `PAT-08` — Switching Delivery Mode or Vendor Transfers Rather Than Eliminates Execution Risk
- `PAT-09` — Bundled Savings, Unpriced Internal Labor & Counterfactual Gaps Distort Financial Narratives
- `PAT-10` — Leadership Turnover, "Clean-Slate" Mandates & Electoral Transitions Trigger Pivots

*(Every one of the `18` public cases participates as a primary `●` instance in at least `2` patterns; range `2` to `5` patterns per case.)*

---

## 3. Detailed Cross-Case Decision Patterns

### `PAT-01`: Residual Accountability Asymmetry Overrides Low-Bid / Delegation Economics

1. **Supporting public case IDs:** **`5 / 18` public cases** (`DMI-C1-01`, `DMI-C1-02`, `DMI-C3-01`, `DMI-C3-02`, `DMI-C7-01`) across 3 categories (Cats 1, 3, 7; 4 Tier 1 + 1 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C1-01` (DVLA): Managing `45M+` driver records and collecting `£6B+/yr` in VED, GDS explicitly stated *"Government always carries the risk"* regardless of vendor SLAs; every minor service tweak required a change order under bundled `PACT`.
     - `DMI-C1-02` (Monzo): When an outsourced gateway corrupted `~25%` of payment messages on May 30, 2019 (delaying `25%` of outbound and reversing `44%` of inbound payments), PRA/FCA-regulated Monzo—not the unnamed vendor—bore customer-facing fallout and had to wait for vendor restarts.
     - `DMI-C3-01` (Maine DMR): Paid a `+25.06%` normalized premium (`$198,835` vs. `$158,994`) to assign 2 critical-path dams to Inter-Fluve after low bidder ACW proposed a `5–6 month` schedule slip on Farwell Dam (June/July 2021 vs. January 2021 deadline).
     - `DMI-C3-02` (Newark, DE): Paid `+$1,775/yr` (`+3.18%`) combined / `+$2,900/yr` (`+5.69%`) financial-audit premium to top-ranked CLA (`91/100` avg) against a `$31.5M` city cash balance and statutory A-133 deadlines.
     - `DMI-C7-01` (Klarna): Despite `80%` AI chat share, codified a *"dual-track approach"* guaranteeing human access after CEO acknowledged cost had become *"a too predominant evaluation factor"* hurting complex-dispute quality.
   - **Analytical inference:** When SLA penalties, lower bids, or automation savings fail to transfer *reputational, statutory, or regulatory liability* off the buyer, decision-makers rationally sacrifice headline price savings to regain direct operational control, schedule assurance, or human escalation buffers.
3. **Observable pre-decision indicators:**
   - Direct regulatory license or statutory mandate tied to service availability/accuracy (PRA/FCA, A-133, tax collection, public deadlines).
   - "Black box" vendor opacity or slow change-request cycles blocking core iteration or incident response.
   - Large consequence asymmetry: the dollar spread between options (e.g., `$1,775/yr` in Newark; `+$39,841` full-scope spread in Maine) is trivial relative to the cost of a missed deadline, restatement, or systemic outage.
   - Customer/citizen trust damage from prior vendor or automation incidents.
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C5-01` (VA) and `DMI-C5-02` (BBC) show the **mirror limit**: when internal teams repeatedly fail to deliver, accountability pressure pushes buyers *back out* to commercial software—even though statutory accountability stays with VA and the BBC.
   - `DMI-C7-02` (Duolingo) is an **adjacent partial instance**: kept human learning designers in QA and rolled back AI usage performance metrics after backlash, while keeping routine contractor substitution in place.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Where the buyer retains indivisible regulatory, statutory, or customer-trust liability regardless of contract terms, evaluate **total risk-adjusted control and deadline certainty** rather than headline fee minimization; fund either direct ownership (`C1-01`, `C1-02`), targeted higher-priced specialists (`C3-01`, `C3-02`), or explicit human-in-the-loop escalation (`C7-01`).
   - *Failure boundary:* Fails when (a) internal capability is too immature or underfunded to execute safely (risking `C5-01`/`C5-02`-style failure), (b) no real consequence variance exists across commodity vendors, or (c) "control/quality" rhetoric masks unbounded price premiums without a ceiling or explicit marginal-value check.
6. **Evidence confidence:** **`Moderate`** (`5 / 18` across 3 categories, mostly Tier 1 records; cannot claim universal prevalence across lower-stakes private purchasing).

---

### `PAT-02`: Natural Contract Expiries & Pricing/Upgrade Cliffs Time Major Exits

1. **Supporting public case IDs:** **`7 / 18` public cases** (`DMI-C1-01`, `DMI-C2-01`, `DMI-C2-02`, `DMI-C4-01`, `DMI-C4-02`, `DMI-C6-02`, `DMI-C8-01`) across 5 categories (Cats 1, 2, 4, 6, 8; 4 Tier 1 + 3 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C1-01` (DVLA): Executed exit at the natural expiry of the 12–13-year `PACT` contract (`Sep 2015`).
     - `DMI-C2-01` (CERN): Reacted to Microsoft's March 2019 academic-status revocation (`>10×` license increase, 10-year ramp) and Facebook's 2019 Workplace pricing/SSO downgrade.
     - `DMI-C2-02` (Gendarmerie): Pivoted to `GendBuntu` in Jan 2008 at the Windows Vista upgrade/hardware cliff following a French MoD Vista moratorium.
     - `DMI-C4-01` (37signals): Staged exits around 1-year AWS RI roll-off (end-2023) and 4-year S3 commitment expiry (`Jun 30, 2025`, carrying a `$5,000/day` overrun penalty), plus AWS's March 2024 free exit-egress window (`$0` egress fee).
     - `DMI-C4-02` (Schleswig-Holstein): Framed exit against avoiding a `>€15M` Microsoft Office/Outlook Software Assurance renewal (`~€18M` full-renewal counterfactual, period unstated; secondary-transcribed from `Umdruck 20/5672`).
     - `DMI-C6-02` (Southwest): Timed domestic PSS replacement around the Dec 31, 2016 expiration of Sabre's compensation term.
     - `DMI-C8-01` (USMX/ILA): Oct 1, 2024 Master Contract expiration opened the bargaining window that locked in the 2025–2030 automation ban.
   - **Analytical inference:** Large structural switches are **calendar-gated**. Buyers defer exits until contractual lock-in, termination fees, or egress penalties approach zero—unless an incumbent unilaterally breaks the pricing/tier equilibrium (shocking the buyer into launching alternatives early).
3. **Observable pre-decision indicators:**
   - Approaching contract renewal, RI/EA expiration, or collective-bargaining term end (`12–24 months` out).
   - Vendor-initiated license reclassification, per-seat tier shift, or end-of-life/forced major-version upgrade (e.g., Vista, academic-to-commercial).
   - External reduction in switching barriers (e.g., cloud free-egress policies).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - Mid-cycle crisis/failure exits do occur when operational pain or political timing dominates contract calendars: `DMI-C1-02` (Monzo built in-house before documented contract end), `DMI-C5-02` (BBC terminated Siemens mutually in 2009 and cancelled DMI mid-stream in May 2013), and `DMI-C8-02` (MTA paused launch 25 days before go-live).
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Initiate build/exit/re-bid benchmarking **12–24 months before** natural contract expiries, major-version upgrade cliffs, or renewal repricing events—and maintain credible portability options ahead of unilateral vendor tier changes.
   - *Failure boundary:* Fails when buyers delay evaluation until the final months before renewal (eliminating migration lead time and leaving no credible BATNA, or forcing overrun penalties such as `DMI-C4-01`'s `$5,000/day` cliff). Also fails mid-contract if early-termination penalties wipe out multi-year operating savings.
6. **Evidence confidence:** **`Moderate`** (`7 / 18` spanning 5 categories; note exact contract-duration terms are missing in `DMI-C4-02` and several private agreements).

---

### `PAT-03`: Hybrid Boundaries & Last-Mile Exceptions Persist (Healthy Perimeter vs. Dual-Stack Tax)

1. **Supporting public case IDs:** **`7 / 18` public cases** (`DMI-C1-03`, `DMI-C2-01`, `DMI-C2-02`, `DMI-C4-02`, `DMI-C6-03`, `DMI-C7-01`, `DMI-C7-02`) across 5 categories (Cats 1, 2, 4, 6, 7; 4 Tier 1 + 3 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - *Deliberate/healthy hybrid boundaries:*
       - `DMI-C1-03` (Dropbox): Migrated `>90%` to Magic Pocket, **kept `~10%` on AWS** for European data residency and US edge scale.
       - `DMI-C2-01` (CERN): Exited non-core Workplace completely (`150` weekly active users) while shifting high-switching-cost Exchange/Microsoft suite (`37` products, `40,000` mail accounts) toward hybrid rationalization and renegotiation.
       - `DMI-C2-02` (Gendarmerie): Reached `103,164` PCs (`97%` `GendBuntu` by Jun 2024), retaining **`~3%` non-Linux exception tail**.
       - `DMI-C7-01` (Klarna): `80%` AI chat share, retaining human representatives under explicit *"dual-track"* policy.
       - `DMI-C7-02` (Duolingo): Substituted routine A1–A2 content contractors with GenAI while retaining FTE learning experts for QA (`>900` FTEs in Dec 2025).
     - *Vulnerable / costly dual-stack coexistence:*
       - `DMI-C4-02` (Schleswig-Holstein): `~80%` non-tax admin migrated to LibreOffice, while **`~20%` retained MS Office** for specialist apps (*Fachverfahren*, e.g., `SIB-Bauwerke` requiring Excel hooks); tax admin excluded entirely.
       - `DMI-C6-03` (Munich): Never retired Windows-only mandatory apps (e.g., federal e-passport/encryption), leaving permanent Linux+Windows coexistence (`>14,800` `LiMux` desktops by 2013) that Mayor Reiter later labeled *"completely uneconomic"* when reversing to Windows 10 (`€49.3M` budget).
   - **Analytical inference:** Pure `100%` displacement is rare across the register. The *determinant of stability* is whether the retained perimeter is **isolated and cleanly bounded** (e.g., EU regions, routine Tier-1 vs. complex disputes, `3%` edge tail) versus **intertwined inside core desktop/app workflows** (macros, *Fachverfahren*, shared documents), which turns hybridity into a chronic *"dual-stack tax"* vulnerable to reversal.
3. **Observable pre-decision indicators:**
   - Geographic/residency pockets too small for owned infrastructure (`C1-03`).
   - Legacy specialist applications with hard OS/COM/Excel/Outlook hooks (`C4-02`, `C6-03`).
   - Sharp variance in task complexity/empathy/quality tolerance (`C7-01`, `C7-02`).
   - Heterogeneous user cohorts with varying switching costs (`C2-01`).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C4-01` (37signals) is a **partial/adjacent staging case** aiming for `100%` public-cloud exit (compute done 2023; S3 planned Jun 30, 2025 — *not verified complete post-June-2025 on the primary hub*, so whether residual cloud services remain is unknown).
   - `DMI-C6-02` (Southwest) shows **multi-layer decoupling**: fully consolidated PSS onto Amadeus Altéa yet later re-entered Sabre's separate corporate GDS channel in July 2021.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Design migrations explicitly around the **last `3%–20%` exception tail**. Accept a permanent hybrid boundary when the retained perimeter is cleanly modularized and economically positive (e.g., thin regional cloud, human escalation); otherwise inventory hidden application hooks *before* starting so a tangled dual-stack tail does not stall contract termination or provoke full reversal.
   - *Failure boundary:* Fails when the exception tail expands past `~20%–30%` of tightly coupled workflows, forcing dual licensing, dual support teams, and format friction that erode the business case (`C6-03`).
6. **Evidence confidence:** **`Moderate`** (`7 / 18` spanning 5 categories; strong longitudinal contrast between `C2-02`/`C1-03` durability and `C6-03` reversal).

---

### `PAT-04`: Staged / Perimeter-First Sequencing De-Risks Core Transitions

1. **Supporting public case IDs:** **`6 / 18` public cases** (`DMI-C1-02`, `DMI-C1-03`, `DMI-C2-02`, `DMI-C4-01`, `DMI-C4-02`, `DMI-C6-02`) across 4 categories (Cats 1, 2, 4, 6; 3 Tier 1 + 3 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C1-02` (Monzo): *Buy-then-build* — built FPS processor first while outsourcing gateway (2017), gained ~2–3 years operational learning, then built in-house gateway (2018–19).
     - `DMI-C1-03` (Dropbox): Ran a **6-month dark launch** (dual-writing/extra backups Aug 2014–Feb 2015) before migrating `>90%` by Oct 2015.
     - `DMI-C2-02` (Gendarmerie): Inverted the naive order—replaced **application layer first** (`2004–2007`: OpenOffice, Firefox, Thunderbird), *then* swapped OS (`2008+`) on natural hardware refresh cycles (`€0` dedicated migration budget).
     - `DMI-C4-01` (37signals): Exited compute/DB/cache/search first (`2023`) before tackling ~6 PB AWS S3 object storage (`2025` target).
     - `DMI-C4-02` (Schleswig-Holstein): Sequenced admin email (`Oct 2025`) → `~80%` LibreOffice (`Dec 2025`) → Access (`Jul 2026`) → teacher email (`Dec 2026`, `36,340` accounts in `<24 hrs`) → Linux OS ongoing.
     - `DMI-C6-02` (Southwest): Deployed **Amadeus Altéa on international routes first** (selling Jan 2014; flying Jul 2014) *before* selecting it to replace incumbent Sabre domestically (May 2014; cutover May 2017).
   - **Analytical inference:** Perimeter-first / layer-by-layer / dark-launch sequencing converts an existential "bet-the-company" switch into observable, reversible learning stages—validating vendor or internal capability on lower-blast-radius traffic *before* touching the core revenue or citizen-service engine.
3. **Observable pre-decision indicators:**
   - High cost of downtime on core transactions (`C1-02`, `C1-03`, `C6-02`).
   - Presence of an adjacent greenfield or new capability where the incumbent is weak (`C6-02` international routes; `C2-02` expanding `10K → 100K` PC fleet).
   - Separable architectural layers (apps vs. OS; compute vs. object storage; mail vs. specialist *Fachverfahren*).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - **Three explicit "big-bang" / un-sequenced counter-cases** experienced severe cost, defect, or safety shocks:
     - `DMI-C6-01` (UW System): Shifted from staggered UW–Madison-first rollout to **simultaneous 13-campus go-live**, coinciding with a `12-month` slip (`Jul 2024 → Jul 2025`), `+$8.77M` extra Huron hours, and `832` Critical/High pre-launch defects.
     - `DMI-C5-01` (VA): Bypassed competitive prototyping/vetting and deployed prematurely → paused April 2023 after 5 sites (`75%` user efficiency dissatisfaction in Sep 2024).
     - `DMI-C5-02` (BBC): Pursued monolithic *"all-works-or-nothing-works"* DMI build before failing (`£98.4M` write-off) and decomposing into modular `End-to-End Digital`.
   - `DMI-C1-01` (DVLA) is a **partial supporting nuance**: cutover itself occurred on a single expiry date (`Sep 11–12, 2015`), but only after `12–18` months of incremental internal capability building, closing `>180` sub-contracts early, and funding a standby emergency ops team.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Whenever switching costs or downtime penalties are high, **sequence migrations bottom-up or perimeter-in** (app layer before OS, adjacent/greenfield workload before core, shadow/dark launch before cutover) rather than running simultaneous multi-unit big-bang cutovers.
   - *Failure boundary:* Fails when (a) political/executive impatience forces simultaneous rollout (`C6-01`), (b) the perimeter pilot masks core-scale incompatibilities (low-volume success does not prove peak-load readiness), or (c) prolonged staging invites leadership turnover that cancels the transition mid-flight.
6. **Evidence confidence:** **`Moderate`** (`6 / 18` primary + `3` crisp negative-contrast counter-cases in Cats 5–6; causal attribution of UW's slip solely to simultaneous rollout vs. hiring bottlenecks cannot be isolated).

---

### `PAT-05`: Scale-Threshold Unit-Economics Reversal (Rent → Own / Automate)

1. **Supporting public case IDs:** **`7 / 18` public cases** (`DMI-C1-02`, `DMI-C1-03`, `DMI-C2-01`, `DMI-C2-02`, `DMI-C4-01`, `DMI-C7-01`, `DMI-C7-02`) across 4 categories (Cats 1, 2, 4, 7; 3 Tier 1 + 4 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C1-02` (Monzo): Outsourced FPS gateway in 2017 to launch quickly; internalized in 2018–19 as customer base scaled `1.6M → 3.9M` (FY19–FY20) (direct fee savings `Not publicly disclosed`, though FY17 report flagged unit-economics improvement from direct connections).
     - `DMI-C1-03` (Dropbox): At `500PB+ → >1EB` predictable block storage, AWS bill dropped `$92.5M` in 2016 (`$74.6M` combined 2016–17 net *"Infrastructure Optimization"* savings; derived GAAP gross margin `32.5% → 66.7%`).
     - `DMI-C2-01` (CERN): `~40,000` mail accounts with transient external physicists made **per-user commercial SaaS licensing** structurally punitive vs. flat academic site licenses.
     - `DMI-C2-02` (Gendarmerie): Scaling IT access from `~10K` Paris staff to `103,164` PCs amplified marginal per-seat OS/Office license avoidance on greenfield workstations.
     - `DMI-C4-01` (37signals): Steady, predictable workloads on `~$3.2M/yr` 2022 cloud spend dropped to `~$1.3M/yr` S3-only in 2024 after `~$700K` Dell capex inside *already-paid* Deft racks (`~$720K/yr` baseline).
     - `DMI-C7-01` (Klarna): High-volume routine Tier-1 inquiries (`31M` cumulative AI conversations) shifted `Customer service and operations` from `10.5%` of revenue (`$240M` / `$2,276M`, 2023) to `5.9%` (`$207M` / `$3,509M`, 2025).
     - `DMI-C7-02` (Duolingo): Refactored content + GenAI scaled course-unit output **`11.4×`** (`1,800/qtr` in 2024 → `20,500` in Q1 2026) and `148` A1–A2 courses in `<1 year` vs. historical `~100` courses over `~12 years`.
   - **Analytical inference:** Variable third-party pricing (cloud managed services, per-seat SaaS, per-transaction processors, linear contractor hours) is advantageous for *uncertain, small, or bursty* demand—but once demand crosses a predictable high-volume plateau, vendor gross margins and per-unit fee multipliers flip the optimum toward fixed owned capacity, OSS, or AI-assisted pipelines.
3. **Observable pre-decision indicators:**
   - Single, repetitive, predictable core workload dominating COGS/OpEx (block storage, Tier-1 chats, A1–A2 exercises, standardized workstations).
   - High growth in *seat count or volume* under linear/per-unit pricing (`>10×` hike, rapid headcount/customer expansion, or transient user base).
   - Existing foundational capability lowering fixed setup cost (e.g., `C4-01` pre-paid Deft racks, `C2-02` existing Debian server admins, `C7-02` reusable "shared content" architecture).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C8-01` (USMX/ILA): `GAO-24-106498` explicitly notes a **minimum scale threshold (`2.5–3M TEUs/year`)** below which heavy port automation may fail to deliver positive ROI—plus two operators reported automated gear remained *slower and less productive* after several years.
   - **Margin/overhead offsets inside primary cases:** `DMI-C7-02` (Duolingo) saw GAAP gross margin tick slightly *down* (`~72.8% → ~72.2%`, FY2024–FY2025) as AI/hosting costs scaled; `DMI-C1-03` carries ongoing Day-2 lifecycle engineering (`2025–2026` compaction rewrite); `DMI-C4-01` rack headroom works only once before new colocation/DC expansion.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Re-evaluate variable vendor/outsourced spend against owned, OSS, or AI-assisted alternatives once a **single predictable workload** creates material margin drag *and* existing ops/architecture talent can absorb fixed build/maintenance overhead without hiring an entire new department.
   - *Failure boundary:* Fails for (a) bursty, seasonal, or early-stage unpredictable workloads, (b) buyers below minimum efficient scale (e.g., hiring 2–4 SREs wipes out `<$1M/yr` cloud savings; small PC fleets cannot justify custom Linux packaging), or (c) high-inference/high-defect AI workloads where compute + QA eat the displaced variable labor cost.
6. **Evidence confidence:** **`Moderate`** (`7 / 18` across 4 categories; caveat that `4 / 7` primary cases lack audited dollar-for-dollar TCO breakdowns comparing against an optimized incumbent counterfactual).

---

### `PAT-06`: Scope Normalization & Blinded Technical-First Scoring Defeat Headline Low-Bid Anchoring

1. **Supporting public case IDs:** **`2 / 18` public cases** (`DMI-C3-01`, `DMI-C3-02`) — **Category 3 only** (2 Tier 1 official procurement records).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C3-01` (Maine DMR): Headline low bidder ACW (`$148,994`) omitted mandatory technical fishway design at Farwell Dam included by all 5 competitors; evaluators **normalized scope** by adding ACW's `$10,000` elective line item (`$158,994`), scored `75%` non-price / `25%` price, and used a **split award** so the `+25.06%` premium to Inter-Fluve (`$198,835`) applied only to the 2 critical-path dams.
     - `DMI-C3-02` (Newark, DE): Used **two-envelope blinded evaluation** (*"prior to the disclosure of the cost proposal to eliminate price bias"*). Unbundling fees revealed the lowest financial-audit bidder (SB & Company, `$51,000`) bid `$9,273` on the A-133 Single Audit—making it **`$2,623/yr` *more expensive* combined** (`$60,273`) than winning CLA (`$57,650`). Meanwhile, CLA's true combined premium over lowest combined bidder Zelenkofske Axelrod (`$55,875`) was only `+$1,775/yr` (`+3.18%`).
   - **Analytical inference:** Raw headline bids are systematically non-comparable when vendors omit mandatory scope or cross-subsidize low base bids with high add-on/secondary-line prices. Locking technical evaluation *before* revealing prices prevents low-bid anchoring while forcing evaluators to compare apples-to-apples combined scope.
3. **Observable pre-decision indicators:**
   - Multi-part deliverables or optional add-on pricing schedules (base vs. Single Audit; separable dams).
   - High-skill professional/engineering services where quality or schedule variance exceeds bid spread.
   - Public-procurement transparency mandates (FOAA, Council roll-call minutes, formal bid-appeal windows).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C5-01` (VA) is a sharp **negative contrast**: invoking FAR `6.302-7` to waive full and open competition skipped comparative technical/price scoring altogether, followed by lifecycle cost escalation from a `$10B` initial ceiling framing to `$56.5B` (Feb 2026).
   - `DMI-C4-02` (Schleswig-Holstein) and `DMI-C6-01` (UW System) show *partial* evaluation-transparency parallels (cooperative NASPO selection with undisclosed #2 finalist in UW; parliamentary budget normalization occurring *after* launch in Schleswig-Holstein).
5. **Transferable decision rule & failure boundary:**
   - *Rule:* For complex multi-part vendor selections, **normalize omitted mandatory scope items first, compare full combined total pricing, and score technical capability blinded before opening fee envelopes**—and consider split awards where only a subset of deliverables is time-critical.
   - *Failure boundary:* Fails when (a) technical-first evaluation lacks a pre-declared budget ceiling or marginal-value test (permitting arbitrary premiums), (b) evaluators lack domain competence or reward glossy proposals/incumbency, (c) deliverables are tightly coupled technically (splitting creates interface blame-shifting), or (d) statutes forbid partial awards.
6. **Evidence confidence:** **`Limited`** (**strictly `2 / 18`**, both U.S. public-sector RFPs in Category 3; sub-criterion internal point weights were undisclosed in both PDFs, and post-award execution outcomes are absent).

---

### `PAT-07`: Credible Hold-Up Leverage & Concentrated-Cost Asymmetry Block Positive-NPV Changes

1. **Supporting public case IDs:** **`3 / 18` public cases** (`DMI-C6-03`, `DMI-C8-01`, `DMI-C8-02`) across 2 categories (Cats 6, 8; 2 Tier 1 + 1 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C8-01` (USMX/ILA): Union held a credible coast-wide strike threat (`~$5B/day` estimated disruption across ~half of U.S. ocean container trade) reinforced by late-2024 bipartisan political backing; employers agreed to ban *fully* automated terminals through Sep 30, 2030, keep `1:1` operator-per-machine staffing, and raise wages **`62%`** (`$39 → $63/hr`).
     - `DMI-C8-02` (NY State / MTA): Gov. Kathy Hochul ordered an *"indefinite pause"* on June 5, 2024—**25 days** pre-launch, with **`$500M–$507M`** hardware sunk and no enacted `$1B/yr` substitute—citing immediate `$15` burdens on working/middle-class drivers; revived at `$9` nine days post-election (`Nov 14, 2024`). Year-1 launch (`Jan 2025–Jan 2026`) delivered **`>$550M` net revenue** (vs. `$500M` target), `-27M` vehicles (`-11%`), and `+23%` avg crossing speeds (Holland Tunnel `+51%`).
     - `DMI-C6-03` (Munich): Concentrated municipal staff friction + pre-election SPD–CSU political opposition reversed `LiMux` to Windows 10 (`€49.3M` budget), despite an unpublished 2016 Accenture study attributing IT issues primarily to `it@M` organization rather than Linux itself.
   - **Analytical inference:** Engineering or fiscal NPV does not execute itself. When **immediate, salient costs fall on a concentrated, organized, or electorally pivotal group** while **benefits are diffuse, long-dated, or shared by non-vocal beneficiaries**, stakeholders with veto/shutdown power can halt, dilute, or reverse a project even after massive sunk capital.
3. **Observable pre-decision indicators:**
   - Single-node choke points where a short disruption swamps multi-year project NPV (`C8-01`).
   - Imminent electoral cycles or union contract expiries aligned with go-live (`C8-01`, `C8-02`, `C6-03`).
   - High salience of out-of-pocket fees/job loss/workflow change vs. diffuse public/shareholder upside (`C8-02`, `C8-01`, `C6-03`).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C7-02` (Duolingo) is an **adjacent partial variant**: viral user backlash and employee friction forced dropping AI usage from *employee performance reviews* (`Apr 2026`), yet did *not* halt the underlying GenAI contractor substitution.
   - `DMI-C2-02` (Gendarmerie) demonstrates the **inverse governance condition**: a centralized, uniformed command hierarchy across 4,300 stations minimized internal political veto points, sustaining `GendBuntu` for 18+ years.
   - Note also `DMI-C8-01`'s empirical caveat: `GAO-24-106498` shows port-automation move productivity itself is *mixed*, so resistance did not block a guaranteed universal ROI windfall.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Factor **hold-up, strike, and electoral-reversal costs** explicitly into NPV before committing capital. Where concentrated losers hold credible veto power, design **phased pricing, visible targeted mitigations/rebates, gain-sharing/semi-automation compromises**, and launch windows insulated from electoral calendars.
   - *Failure boundary:* Fails to apply where decision-makers are structurally insulated from public/labor veto (e.g., greenfield non-union sites, centralized command hierarchies, or acute crises where status-quo failure is visibly worse than the fee).
6. **Evidence confidence:** **`Limited`** (**`3 / 18`**, concentrated in public-infrastructure, municipal, and unionized settings; private internal deliberation memos/polling are non-public in `C8-02` and `C6-03`).

---

### `PAT-08`: Switching Delivery Mode or Vendor Transfers Rather Than Eliminates Execution Risk

1. **Supporting public case IDs:** **`7 / 18` public cases** (`DMI-C1-02`, `DMI-C1-03`, `DMI-C4-02`, `DMI-C5-01`, `DMI-C5-02`, `DMI-C6-01`, `DMI-C6-03`) across 4 categories (Cats 1, 4, 5, 6; 5 Tier 1 + 2 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - *Build → Buy / Commercial Reset:*
       - `DMI-C5-01` (VA): Abandoned *VistA Evolution* (`$1.1B` FY11–16) for commercial Cerner/Oracle Health; hit `Apr 2023` pause, `1,500+` config changes implemented by Jun 2024, `~1,800` open requests (Feb 2025), `$56.5B` Feb 2026 lifecycle estimate, and `75%` (`1,247 / 1,670`) user efficiency dissatisfaction.
       - `DMI-C5-02` (BBC): Cancelled monolithic `DMI` (`£98.4M` write-off) for modular `End-to-End Digital`; NAO 2016 still flagged *"it was not clear from the documentation what the overall accountability for the project encompassed."*
     - *Legacy → Modern Commercial / Vendor Swap:*
       - `DMI-C6-01` (UW System): PeopleSoft → Workday + Huron; hit `12-month` slip, `+$8.77M` Huron change order (`50,349` hours), two `$5M` staff-augmentation ceilings, and `832` Critical/High defects pre-launch.
       - `DMI-C6-03` (Munich): `LiMux` → Windows 10 (`€49.3M`); `2020` target slipped to `2022–2023`, while core `it@M` organizational defects remained outside the OS layer.
       - `DMI-C4-02` (Schleswig-Holstein): MS → OSS incurred `~€20.00M` direct spend on just 2 projects through Sep 2026 (Landtag-transcribed), unrecorded ministry hours, and `~20%` residual MS Office friction.
     - *Buy → Build:*
       - `DMI-C1-02` (Monzo): Replaced vendor bug risk with owning 2 physical DCs, 4 HSMs, 6-disk DRBD replication, 24/7 on-call, and *"a bit cumbersome"* DC deployments.
       - `DMI-C1-03` (Dropbox): Replaced AWS S3 vendor margin with `10+ years` of custom hardware/storage engineering, including a `2025–2026` fragmentation incident forcing an emergency compaction rewrite.
   - **Analytical inference:** Delivery-mode or vendor switches rarely delete underlying complexity—they **re-denominate risk**: *internal failure risk* ↔ *single-vendor lock-in and SI customization risk*; *vendor outage opacity* ↔ *internal SRE/hardware/Day-2 lifecycle risk*.
3. **Observable pre-decision indicators:**
   - Executive framing of a switch as a "clean slate," "turnkey COTS," or "eliminate IT risk" reset.
   - Deep underlying workflow divergence, fragmented multi-unit governance, or decades of custom integrations/macros.
   - Unresolved internal hiring/capacity constraints (e.g., UW public-sector pay scales driving consulting backfill).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C6-02` (Southwest) is a **partial nuance**: the May 2017 Altéa PSS cutover across `101` airports avoided catastrophic launch failure (`1,500+` joint team, 3 years), yet the `$500M` EBIT target was confounded by COVID-19 and *adjacent* crew-scheduling tech debt persisted outside the PSS.
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Require every business case for switching build↔buy or incumbent→challenger to include an explicit **risk-transfer ledger** listing (a) which risks *genuinely disappear*, (b) which *new Day-2/lock-in/SI risks replace them*, and (c) which *organizational/governance defects* persist regardless of software vendor.
   - *Failure boundary:* Becomes overly conservative if used to justify retaining a failing status quo indefinitely—risk transfer is worthwhile when the *new* risk profile is bounded, observable, and cheaper to manage than the old one (`C1-02`, `C1-03`).
6. **Evidence confidence:** **`Moderate`** (`7 / 18` spanning 4 categories, heavily backed by Tier 1 GAO/NAO/Board/SEC records; post-2026 outcome data still unfolding for `C5-01`, `C6-01`, and `C4-02`).

---

### `PAT-09`: Bundled Savings, Unpriced Internal Labor & Counterfactual Gaps Distort Financial Narratives

1. **Supporting public case IDs:** **`10 / 18` public cases** (`DMI-C1-01`, `DMI-C1-03`, `DMI-C2-02`, `DMI-C4-01`, `DMI-C4-02`, `DMI-C5-01`, `DMI-C6-01`, `DMI-C6-03`, `DMI-C7-01`, `DMI-C7-02`) across **6 categories** (Cats 1, 2, 4, 5, 6, 7; 7 Tier 1 + 3 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - *Bundled unrelated reforms:* `DMI-C1-01` (DVLA FY15–16 `£78M` net operating expenditure drop bundles 5 initiatives including tax-disc abolition); `DMI-C1-03` (Dropbox `$74.6M` 2-yr *"Infrastructure Optimization"* mixes S3 migration with *inactive-user data deletion*); `DMI-C7-02` (Duolingo 148 courses mixes GenAI with *"shared content"* template refactoring).
     - *Period / scope conflation:* `DMI-C4-02` (Schleswig-Holstein `>€15M` avoided renewal omits contract duration—often misread as annual); `DMI-C5-01` (VA `$10B` 10-yr contract ceiling conflated in press with `$49.8B–$56.5B` 13–28 yr total lifecycle cost); `DMI-C1-01` (*Computer Weekly* `£300M` figure unreconciled to statutory `£34M` FY16–17 YoY drop).
     - *Unpriced internal labor / CapEx / R&D:* `DMI-C4-01` (37signals omits senior-engineering/Kamal opportunity cost); `DMI-C4-02` (`Drucksache 20/3678` notes ministry staff hours *not recorded*); `DMI-C6-01` (UW RPD 25-4 excludes reassigned GPR-funded internal staff); `DMI-C1-03` (standalone Magic Pocket R&D payroll undisclosed); `DMI-C2-02` (internal `GendBuntu` FTE/support-contract costs undisclosed).
     - *Counterfactual / baseline gaps:* `DMI-C2-02` (`€7M/yr` 2009 estimate is `3.5×` later-cited `€2M/yr` licensing savings; no *Cour des Comptes* audit); `DMI-C6-03` (Munich council `€11–11.7M` savings vs. HP/Microsoft `€60.6M` cost claim); `DMI-C6-01` (`$11.4M–$21.1M/yr` legacy spend labeled consultant-supplied without calculation docs); `DMI-C7-01` (`$39M`/`$59M` and `700→800→850` agents are counterfactual deflection estimates, not audited terminations; OpenAI fees bundled); `DMI-C7-02` (`$0` dollar contractor-spend reduction disclosed); `DMI-C4-01` (no optimized-in-cloud AWS counterfactual).
   - **Analytical inference:** This is the **single most widespread evidentiary pattern** in the public register (`10 / 18`). Both public-sector champions and corporate executives structurally report *gross, bundled, or counterfactual headline wins* while omitting internal labor, transition overlap, or incumbent-optimization baselines—meaning decision-makers trusting peer case studies at face value systematically overestimate net switching ROI.
3. **Observable pre-decision indicators:**
   - Savings figures lacking an explicit time horizon (`annual` vs. `multi-year` vs. `cumulative`), currency/accounting baseline, or independent audit sign-off.
   - Zero line item for internal staff hours, parallel-run overlap, or post-migration Day-2 maintenance.
   - Absence of an *"optimize status quo"* counterfactual (e.g., AWS Graviton/EDP, competitive tower re-bid, template refactoring without AI).
   - Single-metric output substitution claims (e.g., `% chats deflected`, `courses shipped`) without audited total-function cost or quality metrics.
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C3-01` (Maine) and `DMI-C3-02` (Newark) avoid savings-narrative distortion by reporting **contemporaneous competing bids** rather than retrospective ROI—though neither breaks out post-award outcomes.
   - `DMI-C8-02` (MTA) stands out on the *outcome* side: independent Comptroller reporting (`osc.ny.gov`) plus audited/official Year-1 net revenue (`>$550M` vs. `$500M` target) provide cleaner fiscal verification than self-reported IT TCO claims (even though office-leasing/sales-tax links remain correlational).
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Never approve a major purchase, exit, or substitution off peer headline savings or vendor ROI sheets. Require **five separated lines**: (1) avoided renewal with **exact contract term**, (2) optimized status-quo counterfactual, (3) one-time transition + parallel-run + **imputed internal labor**, (4) steady-state operating/inference/support cost, and (5) audited/reconciled baseline net of concurrent reforms.
   - *Failure boundary:* Over-precision paralysis—early-stage or small-ticket decisions (`<$50K`) should not incur forensic audit overhead exceeding the decision spread.
6. **Evidence confidence:** **`Moderate`** (`10 / 18` across **6 categories**; highest prevalence in cohort, though cannot assert exact error rates in non-public corporate investment memos).

---

### `PAT-10`: Leadership Turnover, "Clean-Slate" Mandates & Electoral Transitions Trigger Pivots

1. **Supporting public case IDs:** **`6 / 18` public cases** (`DMI-C1-01`, `DMI-C5-01`, `DMI-C5-02`, `DMI-C6-01`, `DMI-C6-03`, `DMI-C8-02`) across 4 categories (Cats 1, 5, 6, 8; 5 Tier 1 + 1 Tier 2).
2. **Mechanism:**
   - **Documented facts:**
     - `DMI-C1-01` (DVLA): Incoming CEO Oliver Morley decided to insource *"two days after my arrival at the DVLA, in November 2013"*, backed by Cabinet Office / GDS reform leadership.
     - `DMI-C5-01` (VA): Following 2017 U.S. administration transition, VA issued the June 2017 sole-source *Determination & Findings* (4 months after DoD Pacific NW Cerner go-live) to align with DoD's *MHS GENESIS*.
     - `DMI-C5-02` (BBC): Incoming Director-General Tony Hall took office April 2013 and cancelled `DMI` in May 2013 (former CTO John Linwood alleged incentive for *"one write-down only"*).
     - `DMI-C6-01` (UW System): System President Tommy Thompson expanded ATP to a simultaneous 13-campus rollout before retiring in 2022, amidst `10 / 13` campuses facing FY2024 structural deficits.
     - `DMI-C6-03` (Munich): 2014 electoral turnover brought SPD–CSU Mayor Reiter and Deputy Schmid (pre-election `LiMux` critics) → 2017 Windows 10 vote; May 2020 Green–SPD coalition pivoted *new* projects back toward OSS.
     - `DMI-C8-02` (NY/MTA): Gov. Hochul paused congestion pricing **5 months pre-election** (`Jun 5, 2024`) and revived it at `$9` **9 days post-election** (`Nov 14, 2024`); 2025 federal transition triggered `MTA v. Duffy` revocation attempt.
   - **Analytical inference:** Incoming executives and new political coalitions lack sunk-cost loyalty to predecessor commitments and carry strong incentives to take visible "clean-slate" write-offs, consolidations, or policy resets early in their tenure—turning leadership transitions into high-probability inflection points for both overdue rescues and disruptive reversals.
3. **Observable pre-decision indicators:**
   - Newly appointed CEO/DG/CIO/Minister/Mayor (first `1–12 months` in role) inheriting a troubled, delayed, or politically contested multi-year program.
   - Approaching high-stakes electoral calendars coinciding with unpopular rollouts or fee launches.
   - Strong parent-agency, statutory, or cross-agency alignment mandates (GDS/Cabinet Office, DoD parity, legislative fiscal deficits).
4. **Documented exceptions / counter-tensions within the `18` public cases:**
   - `DMI-C2-02` (Gendarmerie) spanned multiple ministers and Interior/Defence transfers yet **avoided reversal** over `18+` years thanks to deep technical continuity in its internal IT directorate.
   - `DMI-C4-01` (37signals) and `DMI-C7-01`/`C7-02` (Klarna, Duolingo) were executed by **long-tenured founders/owners**—showing founder-led firms pivot via conviction/market pressure rather than executive turnover.
   - `DMI-C8-01` (USMX/ILA) and `DMI-C4-02` (Schleswig-Holstein) show **external political / coalition sponsorship** shaping outcomes *without* internal executive turnover (counted as adjacent `◐`).
5. **Transferable decision rule & failure boundary:**
   - *Rule:* Treat executive transitions and electoral cycles as explicit **governance risk & opportunity windows**: incoming leaders should audit inherited sunk-cost builds objectively (avoiding escalation of commitment), while ongoing multi-year transformations should deliver early tangible milestones *before* the next leadership cycle to avoid premature flip-flops.
   - *Failure boundary:* Clean-slate urgency can overshoot into reckless haste—cancelling salvageable assets without feasibility studies (`C5-02`), waiving competition (`C5-01`), or rushing simultaneous rollouts for legacy timing (`C6-01`).
6. **Evidence confidence:** **`Moderate`** (`6 / 18` spanning 4 categories, 5 Tier 1; internal political/career motives remain partly inferential because private executive deliberations are rarely public).

---

## 4. Documented Decision Criteria vs. Post-Hoc Rationalizations

Because **10 / 18** cases show narrative/accounting framing tension (`PAT-09`), pattern analysis must strictly separate **contemporaneous / verifiable pre-decision criteria** from **retrospective framing, bundled claims, or disputed rationalizations**.

| Case ID | Verifiable / Pre-Decision Criteria & Facts | Post-Hoc Framing, Bundling, or Disputed Rationalization | Verification Gap / Risk |
|---|---|---|---|
| `DMI-C1-01` (DVLA) | Natural `PACT` expiry (`Sep 2015`); change-order friction; `£405M` FY13–14 baseline & Spending Review targets; statutory FY16–17 `£34M` YoY drop. | `£78M` FY15–16 drop bundles 5 reforms (incl. tax-disc abolition); press cited unreconciled **`£300M`** savings claim. | No NAO audit isolating pure insourcing delta vs. SIAM re-bid. |
| `DMI-C1-02` (Monzo) | Project started `~late 2018` (*pre-outage*); FY17 report flagged unit-economics gain; May 30, 2019 outage (`~25%` corrupted msgs). | June 2019 blog framed replacing the vendor as a post-outage customer-trust commitment—actually an **accelerator**, not originator. | Zero direct vendor fee or build TCO figures disclosed. |
| `DMI-C1-03` (Dropbox) | `500PB+` steady block workload; no proven OSS at scale (2013); 12-nines durability; EU residency (`~10%` kept on AWS). | 2018 S-1 *"Infrastructure Optimization"* (`$74.6M` 2-yr) bundles *inactive-user data deletion* into IPO margin-expansion story. | Standalone R&D payroll, CapEx & AWS EDP quote undisclosed. |
| `DMI-C2-01` (CERN) | MS revoked academic status (`>10×` hike, Mar 2019); Facebook removed free-tier SSO (2019); transient `~40K` user base. | 2019 *"Microsoft Alternatives"* replacement framing softened by Jan 2022 closeout to *"rationalise licenses... negotiate improved deals."* | Zero CHF/EUR figures; Exchange/Kopano final status undisclosed. |
| `DMI-C2-02` (Gendarmerie) | MoD Vista moratorium; `10K → 103K` PC expansion; Debian server skills; 4-yr app-first prep (`2004–2007`). | Early `€7M/yr` (2009) estimate vs. later `€2M/yr` licensing savings (`3.5×` gap); self-reported `40%` lower TCO. | No independent *Cour des Comptes* audit or FTE/support contract cost. |
| `DMI-C3-01` (Maine DMR) | **Strong contemporaneous record:** 100-pt rubric (`75%` non-price / `25%` price); `$10,000` scope normalization; Jan 2021 deadline vs. 5–6 mo slip. | Evaluators' note that ACW lead *"tends to dig in his heels"* introduces qualitative discretion alongside schedule data. | Section II sub-weights & final split dollar totals undisclosed. |
| `DMI-C3-02` (Newark, DE) | **Strong contemporaneous record:** Blinded two-envelope tech-first review; combined A-133 + fin. audit fee (`$57,650` vs. `$60,273` SB). | Absence of pre-declared price-ceiling formula leaves *"reasonable and not an outlier"* open to discretion. | Per-criterion scores & incumbent identity undisclosed. |
| `DMI-C4-01` (37signals) | `~$3.2M/yr` (2022) → `~$1.3M/yr` (2024, S3 only); pre-paid Deft racks (`~$720K/yr`); AWS `$0` egress; `$5,000/day` S3 cliff. | Founder/CTO publicly evangelizes **Kamal** & anti-cloud ethos; omits senior-eng labor & optimized-in-cloud AWS baseline. | **High bias risk**; unaudited private data; S3 post-Jun-2025 receipt absent. |
| `DMI-C4-02` (Schleswig-Holstein) | Digital sovereignty mandate; domestic Dataport hosting; completed `>40K–44K` + `36,340` mailbox exits & `~80%` LibreOffice. | Official release headlines `>€15M` avoided renewal **without term** (misread as annual!); `~€20M` 2-project actual spend surfaced via Landtag. | Direct Landtag PDFs HTTP 404 (relied on `l0g.fr`); staff hours unlogged. |
| `DMI-C5-01` (VA) | `4` mos post-DoD go-live; FAR `6.302-7` sole-source waiver (`Jun 2017`); `$1.1B` FY11–16 prior obligations. | `$10B` 10-yr contract ceiling conflated in commentary with `$49.8B–$56.5B` lifecycle costs; disputed *VistA* viability claims. | Internal D&F tradeoff memos & competitive Epic/COTS benchmark absent. |
| `DMI-C5-02` (BBC) | `506 / 590` SITs incomplete (`Oct 2012`); missed Salford move; mature COTS market; `£98.4M` net write-off. | Exec cited stop-loss; **NAO confirmed BBC skipped cost-to-complete study**; ex-CTO alleged DG wanted *"one write-down only."* | Successor *End-to-End Digital* total vendor spend undisclosed. |
| `DMI-C6-01` (UW System) | Res. 11507 (`$212M`); `10 / 13` campuses in FY24 deficit; NASPO review; simultaneous 13-campus pivot. | Pre-launch *"modern institution"* efficiency rationale; baseline `$11.4M–$21.1M/yr` legacy spend was unverified consultant figure. | #2 NASPO finalist undisclosed; reassigned internal FTEs excluded. |
| `DMI-C6-02` (Southwest) | Sabre term thru Dec 2016; intl. Altéa launch (`Jan/Jul 2014`) *before* May 2014 selection; Sabre earned `~3%` EBITDA on `~1%` rev. | Joint PR projected **`$500M` incremental annual EBIT by 2020** (forward-looking vendor-bias risk; COVID-19 hit target year). | Standalone Altéa capex/license price & RFP scores undisclosed. |
| `DMI-C6-03` (Munich) | Incomplete `LiMux` migration left mandatory Windows-only apps; `€49.3M` Win 10 budget; 2014 electoral turnover. | *"Two OSes uneconomic"* headline masks 2016 Accenture finding blaming `it@M` org issues; disputed `€11–11.7M` vs. `€60.6M` studies. | 2016 Accenture report unpublished; final Win 10 actuals undisclosed. |
| `DMI-C7-01` (Klarna) | Audited `CS & ops` `$240M → $203M → $207M` (`10.5% → 5.9%` rev); `80%` AI chats; FTEs `5,527 → 2,831`; zero F-1/20-F SaaS exit note. | `700 → 800 → 850` agents / `$39M–$59M` = **counterfactual estimates**; Sep 2024 SaaS remarks overstated pure-LLM replacement. | Unaudited CSAT; OpenAI inference & BPO split undisclosed. |
| `DMI-C7-02` (Duolingo) | `148` A1–A2 courses; `11.4×` output jump (`1,800 → 20,500/qtr`); FTEs grew `>900`; GM dipped `72.8% → 72.2%`. | Apr 2025 memo framed AI review metric as essential; Apr 2026 dropped it after backlash + `~20%` unusable-draft admission. | Contractor spend delta & unit cost per course undisclosed. |
| `DMI-C8-01` (USMX / ILA) | `62%` wage hike; `1:1` rule; `~$5B/day` strike risk; bipartisan political backing; `GAO-24-106498` (`4/10` US vs. `9/10` foreign). | Both union & employer overstated certainty of automation productivity; GAO documented *mixed* real-world terminal results. | Exact 2025–2030 Master Contract tech appendix non-public. |
| `DMI-C8-02` (NY / MTA) | `$500M+` sunk hardware; zero enacted replacement rev on Jun 5, 2024; Nov 14 revival (`$9`); Year 1 `>$550M` net rev, `-11%` vehicles. | Affordability/office-vacancy pause rhetoric preceded post-election revival (`9 days` after Nov 2024 vote); Year-1 econ gains correlational. | Internal May/Jun 2024 polling & delay-inflation costs undisclosed. |

**Synthesis takeaway:** Across this `18`-case register, **only `2` decisions (`DMI-C3-01`, `DMI-C3-02`)** publish locked, contemporaneous, multi-bid scoring matrices prior to award. In the remaining `16 / 18`, analysts must triangulate **stated reasons** against **auditable behavior, timeline sequence, statutory filings, and missing cost lines**—never taking press-release causality or headline savings at face value.

---

## 5. Key Cohort Blind Spots & Open Evidence Gaps

1. **Private mid-market / SMB under-representation:** Only `DMI-C4-01` (37signals) represents a private bootstrapped mid-market buyer, and it carries explicit tool-promotion bias. Transferring rules from state agencies, national police, airlines, or public companies (`17 / 18`) to resource-constrained SMBs requires caution.
2. **Missing counterfactuals:** Across almost all build/exit/substitution cases, the *optimized incumbent* counterfactual (e.g., AWS committed-use optimization, competitive tower RFP, Epic vs. Cerner, template refactoring without GenAI) is **not publicly disclosed**.
3. **In-progress longitudinal outcomes:** Post-decision 3–5 year audited performance is not yet finalized for `DMI-C4-01` (post-Jun-2025 S3 status), `DMI-C4-02` (projected `>€5M/yr` net savings by 2030), `DMI-C5-01` (`~170` VA sites thru 2031), `DMI-C6-01` (post-Jul-2025 UW Workday ROI), `DMI-C7-01`/`C7-02` (multi-year AI durability/unit economics), and `DMI-C8-02` (`MTA v. Duffy` litigation).
4. **Absence of "quiet non-switches":** Public records over-index on dramatic switches, write-offs, pauses, and contested RFPs. Cases where buyers quietly evaluated switching and *rationally stayed put* are systematically absent from this `18`-case public cohort.

---

*Authored strictly from the `18` verified public cases in `public-case-register.md` on `2026-12-30`. No repository scripts executed, no other files modified, and no external or private records referenced.*
