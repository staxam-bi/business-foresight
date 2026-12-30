# BF-DMI-01 — Proposed Methodology Improvements (Research-Only, Public Cohort)

- **Status:** Research-only proposals — **zero** edits applied to Business Foresight `1.2.0` runtime files.
- **Audit Date (UTC):** `2026-12-30`
- **Baseline Runtime Inspected (read-only):** Business Foresight `1.2.0` (`SKILL.md`, `references/buyer.md`, `references/economics.md`, `references/foresight.md`, `references/increments.md`, `references/models.md`, `references/validation.md`, `templates/assessment.md`, `templates/intake.md`).
- **Empirical Evidence Base:** Strictly the **18 verified public cases** (`DMI-C1-01` through `DMI-C8-02`) compiled in [`public-case-register.md`](public-case-register.md). Excluded candidates (`EXC-*`, `EX-*`) are never treated as verified case evidence; where relevant to source-hygiene checks, they are flagged strictly as screening observations. No private holdout records are referenced or used to derive rules.
- **Guiding Constraint:** Keep `SKILL.md` unchanged (`+0 words`). Prefer short operational checks inserted at exact existing lines inside `references/*.md` over new sections or prose.

---

## 1. Executive Summary Matrix (`9` Proposals, `+0` Words in `SKILL.md`)

| ID | Short Title | Target File & Line (`1.2.0`) | Est. Word Delta | Priority | Test on Holdout + Unseen Synthetics First? |
|---|---|---|---:|---|---|
| `P-01` | Three-line exit/replacement cost separation & avoided-renewal term | `references/economics.md` L17 | `+40` | **High** | **Yes** |
| `P-02` | Residual exception tail ("dual-stack tax") & exit-window / penalty cliff | `references/models.md` L10 | `+35` | **High** | **Yes** |
| `P-03` | Non-contractual hold-up, cost/benefit salience & residual accountability | `references/buyer.md` L3 | `+35` | **High** | **Yes** |
| `P-04` | Author-incentive, conflict-of-interest & counterfactual-baseline audit | `references/buyer.md` L7 | `+25` | **High** | **Yes** |
| `P-05` | Full-scope bid normalization, split awards & price-capped blinded scoring | `references/buyer.md` L22 | `+40` | **Medium** | **Yes** |
| `P-06` | Transition sequencing (layer-first / beachhead / buy-then-build) + single owner | `references/validation.md` L12 | `+35` | **High** | **Yes** |
| `P-07` | AI/automation total function cost, unusable-draft rate, metric gaming & human path | `references/economics.md` L20 | `+30` | **Medium** | **Yes** |
| `P-08` | Credible-alternative (BATNA) price-discovery check before exit or sole-source renewal | `references/economics.md` L21 | `+25` | **Medium** | **Yes** |
| `P-09` | Mid-transition leadership, coalition & policy-turnover risk | `references/foresight.md` L9 | `+20` | **Low** | **Yes** |

- **Total estimated runtime delta (all 9 proposals):** **`+285 words`** across 5 `references/*.md` files (**`+0 words`** in `SKILL.md`, `references/increments.md`, `templates/assessment.md`, `templates/intake.md`).
- **Wave 1 (`High` priority only: `P-01`, `P-02`, `P-03`, `P-04`, `P-06`):** **`+170 words`** across 4 reference files.

---

## 2. Detailed Proposals (`P-01`–`P-09`)

### `P-01` — Three-Line Exit/Replacement Cost Separation & Avoided-Renewal Term

- **Target runtime file & exact location (`1.2.0`):** `references/economics.md`, line 17 (`## Does the unit follow the value?`)
- **Current text (`1.2.0`, L17):**
  > `With recurring price q per unit over the horizon and a one-time alternative costing A with upkeep U over that horizon, costs are equal at (A+U)/q units, assuming equal outcomes.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `For any exit or replacement, separate (1) avoided renewal with its exact contract term and optimized-incumbent baseline, (2) parallel run, migration capex, data cleanup and unrecorded internal labor, and (3) steady-state upkeep. Do not mix contract ceilings with lifecycle cost.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C4-02` (Schleswig-Holstein): Official release cited `>€15M` avoided Microsoft renewal *without stating contract term* (secondary blogs misread it as annual), while `~€20.00M` (`€19.9993M`) actual 2024–Sep 2026 spend on just LibreOffice + Open-Xchange and *unrecorded* internal ministry hours preceded projected `>€5M/yr` net savings by 2030.
  - `DMI-C1-03` (Dropbox): `$74.6M` 2-year "Infrastructure Optimization" savings bundled **inactive-user data deletion** alongside Magic Pocket migration, omitted isolated R&D payroll, and still incurred 10+ years of custom engineering (2025–2026 fragmentation rewrite).
  - `DMI-C4-01` (37signals): `~$1.9M/yr` cloud delta vs. `$3.2M` baseline excluded unpriced CTO/engineering hours (building Kamal, 6 PB migration) and compared *managed AWS* rather than an optimized-in-cloud counterfactual.
  - `DMI-C1-01` (UK DVLA): Statutory FY 2015–16 `£78M` net operating expenditure drop bundled 5 initiatives (tax-disc abolition, channel shift, *and* PACT exit); press quoted an unverified `£300M` vs. statutory `£34M` FY 2016–17 YoY drop.
  - `DMI-C6-01` (UW System): RPD 25-4 project budgets excluded reassigned GPR-funded internal staff labor; baseline legacy IT spend (`$11.4M–$21.1M/yr`) lacked underlying calculation docs.
  - `DMI-C2-02` (French Gendarmerie): Unreconciled `€7M/yr` (2009 estimate) vs. `€2M/yr` (later licensing figure), with internal FTE and commercial support contract undisclosed.
  - `DMI-C5-01` (U.S. VA): News reporting conflated the May 2018 `$10B` 10-year *contract ceiling* with `$49.8B–$56.5B` *total lifecycle cost estimates*.
- **Counterexample / failure boundary:**
  - `DMI-C2-01` (CERN — Facebook Workplace → Mattermost): For a non-core trial (`~150` weekly active users) with negligible switching effort, full 3-line multi-year lifecycle decomposition adds unnecessary friction and delays an obvious governance exit.
  - `DMI-C1-03` (Dropbox) also shows bundling data cleanup with infrastructure migration can still coincide with real unit-margin gains (GAAP gross margin `32.5% → 53.8% → 66.7%`). The check corrects *attribution*, not necessarily the decision to exit.
- **Estimated runtime word-budget impact:** `+40 words`
- **Priority:** **High**
- **Holdout / synthetic testing required first:** **Yes** — verify that adding this line prevents conflating renewal terms/ceilings/cleanup on complex exits *without* inventing fake internal-labor figures or stalling reversible low-cost trials.

---

### `P-02` — Residual Exception Tail ("Dual-Stack Tax") & Exit-Window / Penalty Cliff

- **Target runtime file & exact location (`1.2.0`):** `references/models.md`, line 10 (`## Rights and unit matrix`)
- **Current text (`1.2.0`, L10):**
  > `Check trial, activation, assignment, reassignment, overage, sharing, expiry, downgrade, cancellation, refund, renewal, offline behavior and data exit as applicable.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `Record natural expiry, early-exit or overrun penalties, transfer-window staff uncertainty and any mandatory exception tail. Ask whether a small remaining tail forces duplicate licensing, hardware or support teams instead of permitting termination.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C6-03` (City of Munich): Mandatory Windows-only applications (e.g., federal e-passport/encryption procedures) prevented 100% `LiMux` completion, creating a permanent dual-OS burden cited (`"completely uneconomic"`) to justify the `€49.3M` Windows 10 reversal.
  - `DMI-C4-02` (Schleswig-Holstein): `~20%` of non-tax admin workstations still required Microsoft Office for specialist apps (*Fachverfahren*, e.g., Excel-invoking `SIB-Bauwerke`), delaying full contract exit and sustaining coexistence costs.
  - `DMI-C4-01` (37signals): 1-year reserved instances delayed full compute savings; a 4-year S3 commitment dictated the June 30, 2025 exit date with a **`$5,000/day`** overrun penalty if missed — offset by AWS's post-March-2024 `$0` 60-day exit egress window.
  - `DMI-C1-01` (UK DVLA): Waiting for natural expiry of the 12–13-year `PACT` contract avoided early-termination fees; legally uncertain TUPE staff opt-in required pre-funding an emergency operations team through cutover morning.
  - `DMI-C6-02` (Southwest Airlines): Sabre contract term (through Dec 31, 2016) bounded the competitive switch and parallel-run window.
- **Counterexample / failure boundary:**
  - `DMI-C1-03` (Dropbox) **deliberately** retained `~10%` on AWS (EU data residency / edge) as a profitable hybrid boundary.
  - `DMI-C2-02` (French Gendarmerie) operated a **`~3%`** non-Linux exception tail stably for 18+ years (`103,164` PCs = `97%`).
  - Therefore, a residual tail is a problem *only* when it blocks terminating duplicate base fees or splits tightly coupled teams — **not** when intentionally isolated at low marginal cost.
- **Estimated runtime word-budget impact:** `+35 words`
- **Priority:** **High**
- **Holdout / synthetic testing required first:** **Yes** — verify the prompt flags *penalty cliffs and coupled dual-stack tails* without falsely condemning healthy hybrid architectures.

---

### `P-03` — Non-Contractual Hold-Up, Cost/Benefit Salience & Residual Accountability

- **Target runtime file & exact location (`1.2.0`):** `references/buyer.md`, line 3 (`## Map the transaction before the spreadsheet`)
- **Current text (`1.2.0`, L3):**
  > `For each segment record the trigger, current workflow, user, beneficiary, champion, budget holder, decision maker, veto rights, procurement calendar and responsibility for failure.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `Also check non-contractual hold-up power (work stoppage, bargaining or electoral timing), whether immediate out-of-pocket costs hit a vocal group while benefits stay diffuse, and whether outsourcing leaves regulatory or public blame with the buyer.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C8-01` (USMX / ILA): Terminal operators agreed to bar fully automated terminals, mandate 1:1 operator-per-machine staffing, and raise top straight-time pay `+62%` (`$39/hr → $63/hr`, 2024–2030) to avoid a coast-wide strike (`~$5B/day` estimated impact) backed by bipartisan political support.
  - `DMI-C8-02` (NY State / MTA): Despite `2019` statutory enactment, federal FHWA approval, and `$500M–$507M` sunk hardware, Governor Hochul paused congestion pricing **25 days pre-launch** (June 5, 2024 — 5 months pre-election) citing salient household toll burden, then revived it **9 days post-election** (Nov 14, 2024) at a phased `$9` entry rate with low-income discounts — collecting `>$550M` net revenue in Year 1.
  - `DMI-C1-01` (UK DVLA): Primary GDS disclosure highlighted non-transferable blame (`"Government always carries the risk"` regardless of SLA penalties).
  - `DMI-C1-02` (Monzo): When the outsourced FPS gateway corrupted `~25%` of payment messages (May 30, 2019), Monzo — as the PRA/FCA-regulated bank — absorbed customer impact and regulatory accountability directly.
- **Counterexample / failure boundary:**
  - `DMI-C2-02` (French Gendarmerie): Centralized uniformed command across 4,300 stations eliminated most local veto/hold-up points.
  - `DMI-C4-01` (37signals): Privately held, founder-owned company without external shareholders or collective-bargaining veto.
  - `DMI-C8-01` nuance: `GAO-24-106498` also found *mixed* operational productivity (2 operators reported slower automated equipment) and a `<2.5M–3M TEU` scale threshold — showing apparent hold-up can coexist with genuine NPV uncertainty.
  - `DMI-C8-02` mitigation: Phasing prices upward (`$9 → $12 → $15`) plus targeted rebates neutralized salience enough to launch.
- **Estimated runtime word-budget impact:** `+35 words`
- **Priority:** **High**
- **Holdout / synthetic testing required first:** **Yes** — verify it catches real hold-up/salience blocks without turning every stakeholder objection into a `STOP` or encouraging political speculation when facts are absent.

---

### `P-04` — Author-Incentive, Conflict-of-Interest & Counterfactual-Baseline Audit

- **Target runtime file & exact location (`1.2.0`):** `references/buyer.md`, line 7 (`## Evidence ledger`)
- **Current text (`1.2.0`, L7):**
  > `Capture claim, source or observation, date, cohort, numerator, denominator, unit, period, selection bias, contrary evidence and confidence. Link primary evidence when public research is authorized. Repeated summaries of one source count once.`
- **Proposed change (operational check):**
  Replace `selection bias,` with `author incentive, counterfactual baseline, selection bias,` and append one sentence:
  > `Flag self-reported savings against an unverified proposed hike, unpublished consultant audits or joint promotional press releases.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C4-01` (37signals): Unaudited private savings self-reported by a founder actively promoting open-source tooling (`Kamal`) built during the exit, with no published optimized-cloud counterfactual or audited invoices.
  - `DMI-C6-03` (City of Munich): Competing 2013 HP/Microsoft-commissioned study (`€60.6M` `LiMux` cost) vs. council figure (`€11M–€11.7M` saved), plus an **unpublished** 2016 Accenture report (major Microsoft partner) whose primary text could not be independently audited.
  - `DMI-C7-01` (Klarna): Launch PR (`"700 agents / $40M"`) shifted across SEC F-1 (`">800 / ~$39M"`) and FY2025 20-F (`">850 / ~$59M"`, retaining `">700 / $39M"` rebased) — all based on undisclosed internal counterfactuals — while viral `Salesforce/Workday` exit claims had **zero** mentions in F-1 or 20-F.
  - `DMI-C6-02` (Southwest Airlines): Forward-looking `$500M` annual EBIT target originated in a joint Southwest/Amadeus press release (not an audited standalone figure).
  - `DMI-C6-01` (UW System): Legacy IT baseline (`$11.4M–$21.1M/yr`) was consultant-supplied without underlying calculation documentation (per LAB summary).
  - `DMI-C1-02` (Monzo): June 2019 postmortem framed replacing the FPS gateway as triggered by the May 30 outage, whereas the Dec 2019 post revealed the project started *"over a year ago"* (late 2018, *before* the outage), alongside 2017 annual-report unit-economics motives.
  - `DMI-C1-01` (UK DVLA): Trade-press `"about £300m"` savings headline lacked period/baseline reconciliation against statutory accounts (`£34M` YoY drop).
  - *(Corroborating screening observation — NOT part of the 18 verified cases: 6 of 14 excluded candidates failed specifically due to vendor/founder self-dealing or unverified baselines, including `EXC-01` reseller claiming "84% savings" vs. a proposed 5× hike rather than historical `£35K → £28K`, `EX-D-01` vendor "Client Zero", `EX-D-02` founder social-media thread, `EX-B-01` competitor blog, `EX-B-02` 38-staff pilot misreported as national OS exit, and `EXC-04` AI-assembled Q&A with conflicted equity vendor.)*
- **Counterexample / failure boundary:**
  - Do **not** discard self-authored primary disclosures categorically. Statutory filings (`DMI-C1-03` Dropbox S-1, `DMI-C7-01` Klarna F-1/20-F, `DMI-C7-02` Duolingo 10-K/Q1 letter) carry legal liability and surfaced *unfavorable* facts (e.g., Duolingo gross margin `72.8% → 72.2%`, Klarna `+$4M` FY25 support expense). The check adjusts *weight and baseline scrutiny*, not automatic rejection.
- **Estimated runtime word-budget impact:** `+25 words`
- **Priority:** **High**
- **Holdout / synthetic testing required first:** **Yes** — verify it lowers confidence on conflicted/promotional claims without reflexively dismissing legitimate audited filings or primary engineering postmortems.

---

### `P-05` — Full-Scope Bid Normalization, Split Awards & Price-Capped Blinded Scoring

- **Target runtime file & exact location (`1.2.0`):** `references/buyer.md`, line 22 (`## Matched outcomes and pricing`)
- **Current text (`1.2.0`, L22):**
  > `Normalize alternatives to one buyer and period. Account for minimum order, annual commitments, seat rules, bundles, delivery, onboarding, tax basis, support, renewals, discounts and switching.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `Add omitted mandatory items and price secondary line items across full scope; a low headline bid can cost more combined. If items are separable with uneven risk, test split awards. If scoring quality before price, enforce a budget cap or marginal-value test.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C3-01` (State of Maine DMR): Low bidder ACW omitted mandatory Farwell technical fishway design (`$148,994` base → `$158,994` normalized after adding `$10,000` item `1.4.1B`). Because schedule risk concentrated on 2 critical-path dams (ACW projected a 5–6 month slip), DMR **split the award** — paying 2nd-lowest bidder Inter-Fluve's **`+25.06%`** rate (`$198,835` full-scope basis) *only* on those 2 dams while awarding 3 dams to ACW.
  - `DMI-C3-02` (City of Newark, DE): Evaluating **combined** full scope revealed lowest financial-audit bidder SB & Company (`$51,000`) was actually **more expensive combined** (`$60,273/yr` with `$9,273` Single Audit) than winner CLA (`$57,650/yr`). Two-envelope blinded technical-first scoring prevented price anchoring and stayed under the `$60,000` budget line, paying `+$1,775/yr` (`+3.18%`) over lowest combined bid (`$55,875/yr`) for a `70`-point technical lead.
- **Counterexample / failure boundary:**
  - **Split awards fail** when deliverables are tightly coupled (interface blame-shifting), when dual-vendor oversight exceeds saved premiums (unquantified in `DMI-C3-01`), when terms forbid partial awards, or when unit prices depend on bundle discounts.
  - **Blinded technical-first scoring fails** for commodity purchases or without a hard price ceiling/marginal-value rule (noting excluded negative control `EX-B-03`, where an agency refused a `$12M` premium for a higher-rated bid).
  - *Scope guard:* Do not force formal multi-envelope procurement rituals onto small or sole-source SMB offers.
- **Estimated runtime word-budget impact:** `+40 words`
- **Priority:** **Medium**
- **Holdout / synthetic testing required first:** **Yes** — verify it applies cleanly to *both* buyer-side selection and seller-side pricing objections without imposing government RFP overhead on small deals.

---

### `P-06` — Transition Sequencing (Layer-First / Beachhead / Buy-Then-Build) + Single Owner

- **Target runtime file & exact location (`1.2.0`):** `references/validation.md`, line 12 (`## Which uncertainty deserves the next hour?`)
- **Current text (`1.2.0`, L11–12):**
  > `If one test depends on another, explain the order. Avoid multiplying invented scores.`
- **Proposed change (operational check):**
  Insert immediately after `explain the order.`:
  > `For multi-unit or platform replacements, compare staged entry (adjacent perimeter, layer-first, or buy-then-build) against simultaneous cutover, and name one accountable owner if decomposed. Only stage when interim learning lowers a larger irreversible risk.`
- **Supporting public cases (`DMI-C*`):**
  - *Staged / sequenced wins:*
    - `DMI-C6-02` (Southwest Airlines): Deployed Amadeus Altéa on the **new international perimeter first** (Jan/Jul 2014) before selecting it to replace domestic Sabre (May 2014 → May 2017 cutover).
    - `DMI-C1-02` (Monzo): **Buy-then-build** — outsourced the accredited FPS gateway in 2017 to launch and build domain expertise, built the processor in-house, then internalized the gateway (2018–2019) once hitting vendor limits.
    - `DMI-C2-02` (French Gendarmerie): **Application-layer first** (2004–2007: web/browser/office/mail) before swapping desktop OS on hardware refresh cycles (`2008+`, `€0` extra CapEx budget).
    - `DMI-C5-02` (BBC post-DMI): Replaced monolithic `"all-works-or-nothing-works"` DMI (`£98.4M` net write-off) with modular `End-to-End Digital` sub-projects.
    - `DMI-C2-01` (CERN): Exited low-switching-cost non-core Workplace immediately while running a parallel pilot and eligibility rationalization on high-switching-cost core mail (`40,000` accounts).
  - *Big-bang / skipped-staging failures:*
    - `DMI-C6-01` (UW System): Shifted from staggered rollout (UW–Madison first) to **simultaneous 13-campus go-live**, coinciding with a 12-month slip (July 2024 → July 2025), `+$8.77M` Huron billable hours, and `832` Critical/High defects logged pre-launch.
    - `DMI-C5-01` (U.S. VA): Sole-source Cerner award skipped competitive clinical-fit benchmarking → April 2023 pause after 5 sites (`75%` user efficiency dissatisfaction as of Sep 2024), lifecycle estimate climbing `$49.8B → $56.5B`.
- **Counterexample / failure boundary:**
  - `DMI-C5-02` (BBC): **NAO May 2016** explicitly warned that modular decomposition without a *single accountable portfolio owner* leaves integration accountability unclear.
  - `DMI-C6-02` (Southwest): Perimeter beachheads fail if perimeter requirements hide incompatible core-scale bottlenecks.
  - Binary, all-or-nothing terms or single regulatory deadlines prevent staging; overly slow pilots risk political/leadership reversal before evaluation (`DMI-C6-03`; also screening observation `EX-B-02`).
- **Estimated runtime word-budget impact:** `+35 words`
- **Priority:** **High**
- **Holdout / synthetic testing required first:** **Yes** — verify it does *not* tell operators to stage binary all-or-nothing commitments where partial delivery is contractually forbidden.

---

### `P-07` — AI / Automation Substitution: Total Function Cost, Unusable-Draft Rate, Metric Gaming & Human Path

- **Target runtime file & exact location (`1.2.0`):** `references/economics.md`, line 20 (`## Operator fit`)
- **Current text (`1.2.0`, L20):**
  > `For AI-assisted delivery compare accepted outcomes per active hour including specification, verification, retries and recovery. If output outruns review, bound simultaneous work.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `Track audited total function cost (inference, rework, exceptions and retained human tier), not deflection share or usage quotas. Check unusable-draft rates and whether removing the human option threatens brand trust, quality or legal liability.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C7-01` (Klarna): AI handled **80%** of customer-service chats (FY2025) and drove operating leverage (`Customer service and operations` fell from `10.5%` → `7.2%` → `5.9%` of revenue), **yet audited function spend rose `+$4M` (`$203M → $207M`, +2% YoY)** in FY2025 as revenue grew `+25%` — and Klarna added a `"dual-track"` human agent pilot in May 2025 to protect quality/empathy on complex disputes.
  - `DMI-C7-02` (Duolingo): Course-unit output jumped **11.4×** (`1,800/qtr → 20,500` in Q1 2026) substituting external variable contractors (not FTEs), yet CEO disclosed roughly **`20%`** of ~1,000 AI-generated short stories were unusable (`"pure slop"`), gross margin dipped slightly (`72.8% → 72.2%`) alongside AI/hosting costs, consumer backlash erupted, and Duolingo **dropped AI usage from employee performance reviews in April 2026** (avoiding Goodhart's Law / `"AI for AI's sake"`).
  - `DMI-C8-01` (`GAO-24-106498`, Port Automation): Remote/automated cranes stopped on rain/fog/exceptions, and **2 interviewed terminal operators** reported automated equipment remained slower and less productive than conventional equipment several years post-deployment.
- **Counterexample / failure boundary:**
  - **Do NOT turn this into an anti-AI rule:** both `DMI-C7-01` (cost-to-revenue `10.5% → 5.9%`) and `DMI-C7-02` (`148` A1–A2 courses shipped in `<1 year` vs. `~100` in `~12 years`) produced verified gains on structured, high-volume, reviewable tasks with human quality gates.
  - Low-stakes, high-tolerance tasks where drafts are easily discarded carry minimal brand/liability loss compared to regulated finance (`DMI-C7-01`) or identity-sensitive education (`DMI-C7-02`).
- **Estimated runtime word-budget impact:** `+30 words`
- **Priority:** **Medium** *(existing `economics.md` L20 already captures active-hour verification/retries; this extends it cleanly to function-level economics, quotas and human-path risk).*
- **Holdout / synthetic testing required first:** **Yes** — verify it stays neutral on AI substitution, flagging metric gaming/deflection errors without suppressing valid productivity gains.

---

### `P-08` — Credible-Alternative (BATNA) Price-Discovery Check Before Exit or Sole-Source Renewal

- **Target runtime file & exact location (`1.2.0`):** `references/economics.md`, line 21 (`## Operator fit`)
- **Current text (`1.2.0`, L21):**
  > `Compare the next increment to a paid service, a narrower offer, better distribution and no investment.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `Before funding an exit or sole-source renewal, test whether a credible rival bid, license-eligibility audit or pilot resets incumbent pricing enough to change the comparison.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C2-01` (CERN): Publicly launching `MAlt` and running credible OSS pilots (e.g., Kopano, Mattermost) shifted a `>10×` Microsoft per-seat price shock into **license-eligibility rationalization + renegotiated vendor deals** (Jan 2022 closeout).
  - `DMI-C6-02` (Southwest Airlines): Incumbent Sabre earned **`~3%` of Adjusted EBITDA from just `~1%` of revenue** on Southwest in 2013 — illustrating incumbent margin extraction prior to running a competitive RFP won by Amadeus.
  - *Repeated missing counterfactual across build/exit/sole-source cases:* `DMI-C1-01` (no disclosed counterfactual SIAM/tower RFP), `DMI-C1-03` (no disclosed AWS EDP quote), `DMI-C4-01` (no optimized-in-cloud AWS baseline), `DMI-C1-02` (no documented RFP to rival active-active gateway vendors), `DMI-C5-01` (sole-source exception `48 C.F.R. § 6.302-7` waived open competition).
- **Counterexample / failure boundary:**
  - Price discovery does **not** resolve non-price blockers such as black-box incident debugging/control (`DMI-C1-02`), statutory digital-sovereignty mandates (`DMI-C2-02`, `DMI-C4-02`), or change-request governance friction (`DMI-C1-01`).
  - Competitive re-bidding itself carries transaction time and should not be used insincerely or against procurement rules.
- **Estimated runtime word-budget impact:** `+25 words`
- **Priority:** **Medium**
- **Holdout / synthetic testing required first:** **Yes** — verify it surfaces missing counterfactual quotes without forcing unnecessary RFP cycles when non-price control is the binding gate.

---

### `P-09` — Mid-Transition Leadership, Coalition & Policy-Turnover Risk

- **Target runtime file & exact location (`1.2.0`):** `references/foresight.md`, line 9 (`## Reasoning under uncertainty`)
- **Current text (`1.2.0`, L9):**
  > `Calculate the value of waiting when the commitment is hard to undo.`
- **Proposed change (operational check):**
  Insert immediately after that sentence:
  > `If payback spans past an executive, coalition, contract or election term, test whether a successor can cancel or invert the program mid-transition before benefits arrive.`
- **Supporting public cases (`DMI-C*`):**
  - `DMI-C6-03` (City of Munich): 2014 municipal turnover enabled the 2017 `€49.3M` `LiMux → Windows 10` reversal; a second 2020 coalition flipped the *future* default back toward open-source/web apps without re-migrating the OS.
  - `DMI-C8-02` (NY State / MTA): Indefinite pause hit 5 months pre-election (June 2024), revival 9 days post-election (Nov 2024), and federal approval faced a `2025` revocation attempt (`MTA v. Duffy`).
  - `DMI-C5-02` (BBC): Incoming Director-General Tony Hall cancelled `DMI` (`£98.4M` write-off) ~1 month after taking office (April → May 2013), without a formal cost-to-complete study.
  - `DMI-C5-01` (U.S. VA): 2017 administration transition coincided with terminating `VistA Evolution` and signing the sole-source Cerner D&F.
  - *(Related confound: `DMI-C6-02` Southwest pegged its `$500M` EBIT target to 2020, colliding with COVID-19 and blocking clean post-hoc auditability — already partially covered by `foresight.md` L8 shock guidance.)*
- **Counterexample / failure boundary:**
  - Insulated governance neutralizes turnover risk: `DMI-C2-02` (French Gendarmerie sustained `GendBuntu` for 18+ years across multiple ministers) and `DMI-C4-01` (founder-controlled private SaaS with zero external board veto).
  - Do not reject every multi-year investment merely because leadership changes; size the *sunk pre-payback exposure* and milestone reversibility instead.
- **Estimated runtime word-budget impact:** `+20 words`
- **Priority:** **Low** *(refines existing shock/waiting guidance in `foresight.md`; highest value mainly for multi-year public/enterprise programs).*
- **Holdout / synthetic testing required first:** **Yes** — verify it stays silent on short-horizon decisions (`<1` year) and avoids cynical political commentary.

---

## 3. Existing `1.2.0` Checks Validated by the Public Cohort (No Change Proposed)

To prevent redundancy, the following `1.2.0` provisions were empirically confirmed by the 18 public cases and **should remain untouched**:

| Existing `1.2.0` Provision | Empirical Confirmation (`DMI-C*`) | Decision |
|---|---|---|
| `SKILL.md` (full file) — verdict-first, isolated cases, silence ≠ permission, competing explanations, quick-screen routing | All 18 cases show strong narrative bias/alternative explanations (`C1-01`, `C1-02`, `C1-03`, `C6-03`, `C7-01`) | **Keep untouched (`+0 words`)** |
| `references/economics.md` L3 — released salaried hours create cash only if converted | `DMI-C4-02`, `DMI-C6-01`, `DMI-C2-02` (headcount/time claims ≠ cash savings) | **Keep untouched** |
| `references/economics.md` L17 — per-seat pricing vs. fixed benefit drives largest buyers to exit | `DMI-C2-01` (CERN transient unpaid university accounts → `>10×` hike) | **Keep untouched** (`P-01` appends beside it) |
| `references/economics.md` L24 — remove exclusive access, installed base, subsidy, timing advantage before transferring a benchmark | `DMI-C2-02` (greenfield `10K → 100K` seats + free early Canonical advice), `DMI-C4-01` (pre-paid Deft racks + `$0` exit egress) | **Keep untouched** |
| `references/buyer.md` L18 — repeated summaries of one source count once; ladder of claims | `DMI-C1-01` (`£300M` echo), `DMI-C4-02` (`€15M/yr` blog misreading), `DMI-C7-01` (`Salesforce/Workday` echo) | **Keep untouched** |
| `references/buyer.md` L25 — test rational explanations (real migration work, idle capacity) without psychological diagnosis | `DMI-C8-01` (mixed port productivity), `DMI-C4-01` (idle rack capacity), `DMI-C6-03` (dual-OS burden) | **Keep untouched** |
| `references/increments.md` L23 — ignore sunk hours; evaluate finishing vs. pausing vs. retiring from today | `DMI-C5-02` (BBC cancelled DMI without cost-to-complete check), `DMI-C6-01` (UW cancelled separate Unified Identity project in 2022) | **Keep untouched** |
| `templates/assessment.md` & `templates/intake.md` | Already contain *"Label omitted costs"*, *"key dependencies"*, *"reversal trigger"*, and *"strongest competing explanation"* | **Keep untouched (`+0 words`)** |

---

## 4. What NOT to Change / Keep Out of Runtime

1. **No vendor-, product-, or platform-specific advice.** Never cite specific vendors, clouds, ERPs, OSS suites, or AI providers in runtime files.
2. **No universal OSS, cloud-exit, insourcing, or AI-replacement rules.** The 18 public cases contain *direct counter-movements* in every single category:
   - *Insource/build* (`C1-01`, `C1-03`) vs. *buy-first* (`C1-02`) vs. *failed internal → buy* (`C5-01`, `C5-02`).
   - *Paid → OSS* (`C2-01` partial, `C2-02` 97%, `C4-02` ~80% Office) vs. *OSS → proprietary consolidation* (`C6-03` Munich, `C6-01` Workday, `C6-02` Amadeus).
   - *Cloud exit* (`C4-01`) vs. *permanent hybrid retention* (`C1-03` ~10% AWS).
   - *AI substitution gains* (`C7-01` operating leverage, `C7-02` 11.4× throughput) vs. *human dual-track / metric walk-back / mixed automation* (`C7-01`, `C7-02`, `C8-01`).
3. **No bloating `SKILL.md`.** Every proposal lives in `references/*.md` (loaded on demand) so quick screens and always-loaded context pay zero extra word cost.
4. **No hardcoded case thresholds.** Do **not** codify `>$1M/yr` cloud spend, `3%–5%` higher-bid premiums, `2.5–3M TEU`, `20%` exception tails, or `2-year` lead times as universal rules.
5. **No government-procurement jargon or bureaucracy in runtime.** Keep FOAA, TUPE, NASPO, FAR, *Cour des Comptes*, and *Fachverfahren* out of runtime prompts so small teams, founders, and SMBs are never pushed into public-tender rituals.
6. **No psychological labels or motive mind-reading.** Preserve `references/buyer.md` L25 (*"No psychological diagnosis"*); `P-03` and `P-09` examine *structural incentives and timing*, never motives or personality.
7. **No new verdict labels.** The 6 existing verdicts (`STOP`, `REFRAME`, `WATCH`, `VALIDATE`, `BUILD CANDIDATE`, `PILOT CANDIDATE`) suffice for every pattern observed (`DMI-C8-02` maps naturally to `REFRAME` via phased pricing/rebates; `DMI-C5-01`/`C6-01` to staged `VALIDATE`/`PILOT CANDIDATE` before scaling).
8. **No treating excluded candidates or retrospective public cases as calibrated accuracy.** Public cases suffer survivorship bias, missing financial disclosures (`C1-02`, `C2-01`, `C2-02`, `C6-02`, `C7-02`), and public-sector skew (only `2/18` software/cloud companies; zero micro-business / solo-founder decisions).

---

## 5. Recommended Validation Protocol Before Any Future `1.3.0` Adoption

1. **Freeze baseline `1.2.0`** and test proposals **one group at a time** (Wave 1: `P-01`, `P-02`, `P-03`, `P-04`, `P-06`; Wave 2: `P-05`, `P-07`, `P-08`; Wave 3: `P-09`) rather than bundling all 9 edits at once.
2. **Test on two unseen sets** (outside this public document):
   - The isolated **private holdout cohort** (checking whether each rule catches documented errors/omissions without overfitting to public-sector cases).
   - **Unseen synthetic SMB, solo-founder, consumer, and services scenarios** (including benign/reversible controls where the check must **not** trigger false caution, unnecessary RFPs, or verbose output).
3. **Acceptance criteria per proposal:**
   - Measurable reduction in missed binding facts (e.g., omitted term/counterfactual/hold-up/tail/sequencing error) on at least one unseen target scenario;
   - **Zero** false-positive downgrades on matched reversible/low-stakes control cases;
   - Net output stays within concise review word budgets without turning quick screens into full reviews.
4. **Discard or tighten** any proposal that fails ablation or adds boilerplate without changing verdicts, binding facts, or next-step tests.
