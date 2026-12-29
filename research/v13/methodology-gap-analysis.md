# Business Foresight v1.3 — Methodology Gap Analysis

**Role:** Methodology Gap Analyst  
**Base Commit (Branch HEAD):** `db9d1d7afb362882824a2e977648b5e9e19bae7c`  
**Evaluated Method Version:** `1.2.0` (`SKILL.md:6`)  
**Status:** Research-only audit. Modifies **no** runtime skill files, templates, tests, workflows, or existing research documents. Executes **no** repository scripts. Contains **no** real cases, private inputs, or fabricated evaluation scores.

---

## 1. Executive Summary & Scope

This audit evaluates the current Business Foresight `1.2.0` methodology against **35 target v1.3 mechanisms** across four research workstreams: Behavioral Economics (9), Organizational Buying (9), Willingness to Pay (9), and Decision Economics (8). It separates what is live in the **runtime skill** (the 9 files supplied to an evaluating agent per `research/R01.md:7`: `SKILL.md`, 6 `references/*.md`, and 2 `templates/*.md`) from what exists only in **non-runtime research notes** (`research/*.md`) and repository overview docs (`README.md`, `CHANGELOG.md`).

### Key Headline Metrics

| Metric | Count | Detail |
|---|---:|---|
| Files inspected (read-only) | **15** | 9 runtime files (4,251 words / 28,689 bytes) + 4 research notes (4,925 words / 34,250 bytes) + 2 overview docs (659 words / 5,038 bytes) |
| Target v1.3 mechanisms mapped | **35** | WS1: 9 · WS2: 9 · WS3: 9 · WS4: 8 |
| Runtime 1.2.0 **Covered** | **2** (5.7%) | `Revealed vs. stated preferences` (M19), `Marginal decision analysis` (M30) |
| Runtime 1.2.0 **Partially Covered** | **18** (51.4%) | WS1: 3 · WS2: 6 · WS3: 3 · WS4: 6 |
| Runtime 1.2.0 **Implicit** | **9** (25.7%) | WS1: 3 · WS2: 2 · WS3: 3 · WS4: 1 |
| Runtime 1.2.0 **Missing** | **6** (17.1%) | `IKEA effect` (M04), `Present bias` (M06), `Choice overload` (M07), `Internal political resistance` (M17), `Reference pricing` (M24), `Subscription fatigue` (M26) |
| Prioritized gaps cataloged | **31** | **5 Critical** · **7 High** · **9 Medium** · **10 Low** (30 mechanism gaps + 1 adjacent pre-existing `1.2.0` gap: *offer executability*) |
| Redundancies & overlaps | **8** + **12** | **8** textual duplication / terminology-drift groups + **12** cross-workstream double-counting risk clusters |
| Conflicts & ambiguities | **5** + **6** | **5** genuine inconsistencies / edge-case tensions + **6** undefined operational thresholds (**4** suspected tensions verified *consistent*) |

### Core Strategic Takeaway

Business Foresight `1.2.0` is deliberately lean (**4,251 runtime words**). Its verdict gates, offline/privacy defaults, evidence-stage ladder, and one-period marginal-economics kernel already handle the highest-severity evaluation errors well. The biggest risk for v1.3 is **not** that the skill lacks textbook terminology—it is **two opposing failure modes**:
1. **Under-specification** of high-risk operational distinctions (offer executability, price ceiling vs. net value vs. WTP, fragmented/idle vs. cash-converting time savings, principal-agent/incentive divergence, switching-cost taxonomy, AI commoditization).
2. **Runtime bloat & dual-use misuse** if 35 academic definitions, universal point estimates (e.g., loss-aversion λ or hypothetical-bias correction factors), or persuasion-adjacent behavioral concepts are dumped into `SKILL.md` without strict falsification and anti-dark-pattern guards.

Recommended posture for v1.3: **targeted surgical edits (~750–1,100 net new runtime words across `references/*.md`, keeping `SKILL.md` near its current 867 words)**, while keeping literature reviews, DOIs, effect-size tables, and long worked counterexamples outside the runtime skill.

### Exact Files Inspected (Base `db9d1d7afb362882824a2e977648b5e9e19bae7c`)

Line counts below reflect 1-indexed file lines as shown in read view (trailing empty line included where present); word and byte counts come from `wc -w -c`.

| File | Layer | Lines | Words | Bytes | Notes |
|---|---|---:|---:|---:|---|
| `SKILL.md` | Runtime entry point | 44 | 867 | 6,131 | Method version `1.2.0` |
| `references/buyer.md` | Runtime reference | 34 | 658 | 4,450 | Buyer roles, evidence ladder, pricing, behavior |
| `references/economics.md` | Runtime reference | 27 | 757 | 4,942 | One-period math, value unit, operator fit, reachability |
| `references/foresight.md` | Runtime reference | 20 | 519 | 3,495 | Uncertainty, shocks, minimax regret, reactions |
| `references/increments.md` | Runtime reference | 24 | 362 | 2,070 | Quick screen (standalone ref), option families, unfinished work |
| `references/models.md` | Runtime reference | 20 | 406 | 2,795 | Rights matrix, multi-period cash/support, platform risk |
| `references/validation.md` | Runtime reference | 14 | 401 | 2,766 | Pre-registration, precision math, VOI test ranking |
| `templates/intake.md` | Runtime template | 12 | 87 | 595 | Optional private intake worksheet |
| `templates/assessment.md` | Runtime template | 20 | 194 | 1,440 | Full-review report template |
| *Subtotal: Runtime skill (9 files)* | — | *215* | *4,251* | *28,689* | Context supplied per `R01.md:7` |
| `research/buyer-decisions.md` | Non-runtime research | 39 | 664 | 4,333 | Dated 29 Dec 2026; 3 refs + matched studio control |
| `research/pilot-review.md` | Non-runtime research | 126 | 2,367 | 17,717 | Ref snapshot `b75cf27...`; executability rule + 4-term WTP split |
| `research/BT02.md` | Non-runtime research | 28 | 674 | 4,691 | Historical backtesting pilot brief (ref `b75cf27...`) |
| `research/R01.md` | Non-runtime research | 41 | 1,220 | 7,509 | **Structure/protocol only** (ref `596f8a7...`); no scores fabricated |
| *Subtotal: Research notes (4 files)* | — | *234* | *4,925* | *34,250* | **Not** loaded at runtime |
| `README.md` | Repo overview | 51 | 519 | 4,023 | Install/trust boundary; pins `1cb3fa3...` for git-only copy |
| `CHANGELOG.md` | Repo history | 8 | 140 | 1,015 | Releases `1.0.0`–`1.2.0` (2026-12-28) |
| **Grand Total (15 files)** | — | **508** | **9,835** | **67,977** | `tests/check.py` **not** executed |

> **Scope note:** Files outside the requested list (`tests/scenarios.md`, `tests/backtesting.md`, `tests/check.py`, `CONTRIBUTING.md`, `PRIVACY.md`, `LICENSE`, workflows) were intentionally **not** read or executed.

---

## 2. Existing Coverage Matrix (All 35 Target v1.3 Mechanisms)

### Rating Rubric (Evaluated Strictly on the 9 Runtime Files)

- **Covered**: Runtime explicitly names or defines the mechanism **and** provides an actionable operational rule or diagnostic test (even if concise and lacking citations or empirical caveats).
- **Partially Covered**: Runtime names or operationalizes a core facet (e.g., partial rule, list item, or formula), but omits key conceptual distinctions, falsification tests, or operational mechanics.
- **Implicit**: Runtime gestures at a symptom, proxy, or adjacent concept without naming the mechanism or providing a mechanism-specific diagnostic test (or the mechanism appears only in non-runtime `research/*.md`).
- **Missing**: Absent from runtime files (no substantive operational hook; at most distant adjacency).

### Rollup by Workstream (Runtime `1.2.0`)

| Workstream | Target Count | Covered | Partially Covered | Implicit | Missing |
|---|---:|---:|---:|---:|---:|
| WS1: Behavioral Economics | 9 | 0 | 3 | 3 | 3 |
| WS2: Organizational Buying | 9 | 0 | 6 | 2 | 1 |
| WS3: Willingness to Pay | 9 | 1 | 3 | 3 | 2 |
| WS4: Decision Economics | 8 | 1 | 6 | 1 | 0 |
| **Total** | **35** | **2** | **18** | **9** | **6** |

### Full 35-Mechanism Matrix

| ID | WS | Mechanism | Runtime 1.2.0 Status | Exact Runtime Citations (`file:line`) | Non-Runtime `research/*.md` | Primary Missing Element |
|---|---|---|---|---|---|---|
| M01 | WS1 | Loss aversion | **Partially Covered** | `buyer.md:25` (`"loss exposure"`); `buyer.md:29` (`"Which loss did the old method cause, which gain did the new one promise"`) | None specific | Reference-point gain/loss asymmetry; falsifier separating psychological loss aversion from rational downside risk; no universal λ warning |
| M02 | WS1 | Status quo bias | **Partially Covered** | `buyer.md:25` (`"familiarity... Also test rational explanations including real migration work and idle capacity"`); `SKILL.md:25` (compare workaround/doing nothing) | `buyer-decisions.md:16,19,37` (`"incumbent is easier to keep"`, switching-inertia citation) | Not named; no clean-start vs. incumbent diagnostic contrast in runtime |
| M03 | WS1 | Endowment effect | **Implicit** | `buyer.md:25` (single word `"ownership"` in list) | None | WTA–WTP gap undefined; no distinction from market experience, asset specificity, or replacement cost |
| M04 | WS1 | IKEA effect | **Missing** | Adjacent only: `increments.md:23` (`"Ignore hours already spent"`), `SKILL.md:26` (`"Separate owner claims"`) | None | No concept of labor-induced valuation inflation (buyer DIY workaround or founder self-built product) |
| M05 | WS1 | Mental accounting | **Implicit** | `buyer.md:25` (`"separate budgets explain behavior"`) | `buyer-decisions.md:9` (`"Separate the economics of the whole organization from the constraints of its individual budgets"`) | Conflates behavioral mental accounting (fungible money labeled differently) with institutional budget silos (M11) |
| M06 | WS1 | Present bias | **Missing** | Adjacent only: `buyer.md:4` (`"what would happen if they postponed"`); `economics.md:1,10` & `models.md:14` (cash timing, not discounting bias) | None | No hyperbolic/immediate-cost vs. delayed-benefit framing; no separation from rational liquidity constraint or waiting |
| M07 | WS1 | Choice overload | **Missing** | Adjacent only: `increments.md:14-20` (seller-side cost/gate complexity of option families, not buyer paralysis) | None | No buyer-side assortment size / decision-deferral mechanism or diagnostic vs. rational search cost |
| M08 | WS1 | Sunk cost fallacy | **Partially Covered** | `economics.md:21` (`"Past spend is sunk. Preserve obligations and reusable assets."`); `increments.md:23` (`"Ignore hours already spent. Compare finishing, pausing... and retiring from today."`) | None | Operator-side only; misses buyer-side sunk-cost stickiness and falsifier separating escalation bias from rational exit cost / salvage |
| M09 | WS1 | Ambiguity aversion | **Implicit** | `buyer.md:22` (`"Budget and trust can lower willingness to pay"`); `buyer.md:29` (`"payer accepts the proof"`); `foresight.md:11` (analyst rule: ranges without probabilities) | None | No unknown-probability aversion vs. known-variance risk distinction; no proof/guarantee/pilot test rule |
| M10 | WS2 | Principal-agent problems | **Partially Covered** | `buyer.md:4` (role map: `user, beneficiary, champion, budget holder, decision maker, veto rights... responsibility for failure`); `buyer.md:29` (`"person who benefits and the person who carries the risk"`); `models.md:6` (matrix) | `buyer-decisions.md:15,36` (`"Benefits and effort fall on different teams"`, Atkin et al.) | Maps roles, not hidden information, monitoring cost, or frontline-vs-management incentive divergence |
| M11 | WS2 | Budget ownership | **Partially Covered** | `SKILL.md:25` (`"payer, budget window, approval path"`); `buyer.md:4` (`"budget holder... procurement calendar"`); `buyer.md:25` (`"separate budgets"`) | `buyer-decisions.md:9` (org vs. individual budget economics) | No operational check for cross-budget transferability, OpEx vs. CapEx, fiscal-year cutoffs, or card vs. PO thresholds |
| M12 | WS2 | Organizational incentives | **Implicit** | `buyer.md:29` (`"who benefits and... who carries the risk"`); `foresight.md:10,17` (mostly external rival/platform incentives) | `buyer-decisions.md:9,36` (`"what they personally gain"`, Atkin et al.) | No internal KPI, bonus, billable-hour, or cost-center chargeback conflict check |
| M13 | WS2 | Switching costs | **Partially Covered** | `buyer.md:22` (`"Account for... switching"`); `buyer.md:25` (`"real migration work"`); `buyer.md:29` (`"what effort or exposure did the switch create?"`) | `buyer-decisions.md:16,19,37` (lists migration, compatibility, downtime, retraining, exit costs) | No structured taxonomy, amortization over horizon, or clean-start vs. incumbent control in runtime |
| M14 | WS2 | Procurement friction | **Partially Covered** | `buyer.md:4` (`"veto rights, procurement calendar"`); `economics.md:10` (`"Count failed selling time, procurement, setup"`); `models.md:10` (separate regulatory/privacy/platform/technical/demand); `SKILL.md:25` (`"approval path"`) | None | No stage decomposition (security/privacy review, legal redlines, vendor onboarding, Net-30/60/90) or approval-threshold cliffs |
| M15 | WS2 | Career and reputational risk | **Implicit** | `buyer.md:4` (`"responsibility for failure"`); `buyer.md:25` (`"approval risk"`); `buyer.md:29` (`"person who carries the risk"`) | None | Personal blame/downside asymmetry unnamed and unseparated from org EV or psychological loss aversion (M01) |
| M16 | WS2 | Buying committees | **Partially Covered** | `buyer.md:4` (lists stakeholder roles + `"Roles can overlap"`); `SKILL.md:25` (`"anyone who can forbid"`); `buyer.md:26` (`"transfer evidence to the payer without a meeting"`) | None | Models individual veto/handoff, not multi-stakeholder consensus, conflicting seat criteria, sequential vs. parallel sign-off, or champion turnover |
| M17 | WS2 | Internal political resistance | **Missing** | Distant adjacency only: `SKILL.md:25` (formal veto authority), `buyer.md:29` (`"who benefits and... who carries the risk"`) | None | No turf protection, informal blocking, passive non-adoption, or "not invented here" resistance check |
| M18 | WS2 | Build versus buy decisions | **Partially Covered** | `SKILL.md:25` (`"building internally"`); `foresight.md:10` (`"internal production"`); `economics.md:17` (`"(A+U)/q"` recurring vs. one-time break-even) | None | Break-even formula omits internal build opportunity cost, schedule/failure risk, maintenance drift, compliance/SLA burden, and strategic core vs. non-core |
| M19 | WS3 | Revealed versus stated preferences | **Covered** | `buyer.md:9-18` (full 6-rung Evidence Ladder + `"nonbinding letter, refundable deposit, signed order and collected cash"`); `SKILL.md:26,38,40` (verdict gating) | `buyer-decisions.md:17,38`; `pilot-review.md:15-16,49-59` (executability caveat) | Strongest WS3 item; minor caveats missing: subsidized/bundled/mandated noise in *revealed* purchases and empirical heterogeneity warnings |
| M20 | WS3 | Hypothetical bias | **Implicit** | `buyer.md:12,18` (`"survey interest"`, `"nonbinding letter"`); `validation.md:13` (`"free preference poll"`); `foresight.md:19` (`"simulated people... zero observed buyers"`) | `buyer-decisions.md:17,19,38` (`"hypothetical answer"`, Schmidt & Bijmolt, no universal factor) | Unnamed in runtime; lacks elicitation-method warnings (open-ended WTP, cheap talk, budget salience, consequentiality) |
| M21 | WS3 | Reservation prices | **Partially Covered** | `buyer.md:22` (`"incremental price ceiling from realized value before price minus the best feasible alternative's net value... Budget and trust can lower willingness to pay"`) | `pilot-review.md:105-109` (clean 4-term split: price ceiling, incremental net value, WTP, actual purchase) | Compresses ceiling and WTP without separating incremental net value at proposed price; omits WTP distribution across buyers |
| M22 | WS3 | Price sensitivity | **Implicit** | `economics.md:9` (margin-volume trade-off); `economics.md:11` (low price raising workload); `buyer.md:22` (`"two defensible pricing hypotheses"`); `buyer.md:31` (don't blame price when exposure/timing/authority changed) | None | No elasticity/cross-price framing, threshold kink awareness, or controlled price-vs-non-price diagnosis rule |
| M23 | WS3 | Free alternatives | **Partially Covered** | `buyer.md:25` (`"free tools"`); `buyer.md:33` (`"free workaround is good enough"`); `foresight.md:19` (`"supplier adds the basic feature for free"`); `models.md:13,15` (own free tier cost) | `R01.md:23` (test item 09A: `0` extra bundled AI tool) | Does not distinguish zero-price (`p=0`) from zero total cost (labor, ads, privacy, compliance, reliability) or zero-price behavioral jump |
| M24 | WS3 | Reference pricing | **Missing** | Adjacent only: `buyer.md:11,22` (asking/public prices treated strictly as *supply* facts, not psychological anchors) | None | No internal/external reference price, anchoring, fairness perception, or price-history expectation check |
| M25 | WS3 | AI-driven commoditization | **Implicit** | `foresight.md:8` (`"Cheap automation with weak orders can collapse prices"`); `foresight.md:19` (bundled free feature); `economics.md:20` (operator AI-assisted delivery review cost only) | `R01.md:23` (test item 09: bundled AI tool) | No buyer-side WTP compression lens or distinction between commoditized capability and accountable/verified/integrated outcomes |
| M26 | WS3 | Subscription fatigue | **Missing** | Adjacent only: `economics.md:16-17` (`"Does the unit follow the value?"`, recurring vs. one-time math) | `pilot-review.md:97-111` (Ex. 2: low-frequency billing mismatch, not fatigue) | No recurring-commitment aversion, SaaS sprawl, renewal-audit fatigue, or distinction from low-frequency usage mismatch |
| M27 | WS3 | Economic value of time savings | **Partially Covered** | `economics.md:3` (`"Released salaried hours create cash only if converted into avoided spend or additional contribution. Do not count both"`); `economics.md:7` (separate from payroll); `buyer.md:25` (`"idle capacity"`) | `buyer-decisions.md:21-28` (matched A/B studio control: `-45` idle vs. `+35` backlog); `R01.md:18` (item 04) | Missing divisibility/fragmentation loss, non-cash/consumer time valuation limits, peak-vs-off-peak shadow price, and runtime worked example |
| M28 | WS4 | Opportunity cost | **Partially Covered** | `economics.md:6-7,9` (`w`, `C-w*L`); `economics.md:21` (compare to paid service, narrower offer, distribution, no investment); `SKILL.md:25`; `assessment.md:11` | None | Unnamed; `w` covers operator hours only—misses capital, attention, channel/trust slot, and non-payroll worked counterexample |
| M29 | WS4 | Sunk versus avoidable costs | **Partially Covered** | `economics.md:21` (`"Past spend is sunk. Preserve obligations and reusable assets."`); `increments.md:23` (compare finish/pause/retire from today) | None | Does not define avoidable vs. unavoidable *future* contractual commitments, salvage value recovery, or book vs. cash cost |
| M30 | WS4 | Marginal decision analysis | **Covered** | `economics.md:5-11` (`C=N*m-F`, `L=K+N*h`, `N*(m-w*h) >= F+w*K`, `ceil((F+T)/m)`, `floor((H-K)/h)`, nonpositive incremental check); `increments.md:14-20` (shared work once) | `R01.md:19-20,26` (items 05, 06, 12) | Strongest WS4 item; minor boundary missing: linear constant `m, h` model omits diminishing returns, rising CAC, and step-fixed costs |
| M31 | WS4 | Expected value of information | **Partially Covered** | `validation.md:10-12` (shortlist 3 claims, action-if-supported vs. contradicted, drop non-changing tests, veto/irreversible priority, cost/delay tiebreak); `foresight.md:11`; `SKILL.md:29` | None | Qualitative decision-table ranking only; omits EVPI/EVSI intuition (when calibrated bounds exist) and test diagnosticity (FP/FN noise flips) |
| M32 | WS4 | Real options | **Implicit** | `foresight.md:9` (`"Calculate the value of waiting when the commitment is hard to undo"`); `foresight.md:14` (`"cost of preserving the option"`); `increments.md:23` (`"pausing in a usable state"`) | None | No real-options taxonomy (defer, stage, expand, abandon, switch) and no explicit waiting-benefit vs. delay-cost / preemption trade-off |
| M33 | WS4 | Reversibility | **Partially Covered** | `SKILL.md:20` (depth from hard-to-undo); `increments.md:10` (withdraw without breaking promise); `economics.md:10`; `foresight.md:9`; `validation.md:11` | None | No irreversibility dimensions (financial, reputational, contractual, regulatory/data, platform) or unintended-irreversibility check |
| M34 | WS4 | Regret minimization | **Partially Covered** | `foresight.md:11` (explicit minimax regret: subtract each payoff from best feasible payoff per scenario; show max regret and driving assumption) | None | No worked matrix, irrelevant-alternatives caveat, omission-vs-commission link (`validation.md:6`), or separation from emotional regret (M01) |
| M35 | WS4 | Resource-constrained entrepreneurship | **Partially Covered** | `economics.md:19-21` (`H`, `K`, worst credible week, role bottlenecks, registration/hiring/employment); `models.md:14` (cash trough); `intake.md:10` (`"affordable loss"`); `SKILL.md:29`; `validation.md:1-2` | None | No explicit effectuation / affordable-loss-vs-EV framing, bricolage check, or ruin/survival-constraint rule invalidating EV maximization |

---

## 3. Actual Gaps (Ranked by Decision-Risk Severity)

Each gap is assigned **one primary type** (with secondary tags in parentheses where relevant) so type counts sum cleanly to **31**:
- **M** = Missing mechanism (concept absent from runtime) — **6**
- **O** = Missing operational rule (concept present, lacks formula, taxonomy, distinction, or executable step) — **18**
- **F** = Missing falsification test (lacks disconfirming contrast separating the mechanism from a rival explanation) — **3**
- **B** = Missing empirical boundary/caveat (lacks replication limits, magnitude cautions, or anti-misuse boundary) — **4**

### Critical Severity (5 gaps)

| ID | Gap & Mechanism(s) | Primary Type | Evidence Anchor & Why Decision Risk Is Critical |
|---|---|---|---|
| **G01** | **Offer executability before treating silence as demand evidence** *(adjacent pre-existing `1.2.0` gap; directly impacts M19, M22)* | **O** (+F) | `buyer.md:18,31` and `SKILL.md:38` say `"No response without exposure is inconclusive"`, but never require verifying that live checkout matched the quoted price, unit, and terms. `research/pilot-review.md:49-59` already flagged this as the top feasibility gap (waitlist/placeholder/broken checkout masquerading as zero demand). |
| **G02** | **Four-way pricing distinction: price ceiling vs. incremental net value vs. WTP vs. actual purchase** *(M21)* | **O** | `buyer.md:22` jumps from `"incremental price ceiling"` to `"willingness to pay"` without defining *incremental net value at proposed price*. A positive ceiling (`+10/month`) paired with a higher price (`30/month`) produces `-20/month` net value—not a negative ceiling (see `research/pilot-review.md:105-109`). Confusing them mislabels unit-mismatch `REFRAME` cases as dead-market `STOP` cases. |
| **G03** | **Time-savings conversion: divisibility, fragmentation, non-cash value, and runtime worked control** *(M27)* | **O** (+F, B) | `economics.md:3,7` rightly bars double-counting payroll and cash conversion, yet omits *lumpiness/fragmentation* (e.g., 10 min/day saved ≠ billable hour), *peak vs. off-peak shadow price*, and *consumer/non-cash value* (divergence from wage rates). The clean matched A/B control sits only in non-runtime `buyer-decisions.md:21-28`. |
| **G04** | **Principal-agent, internal incentives & blame asymmetry beyond role labels** *(M10, M12, M15)* | **F** (+O) | `buyer.md:4,29` names roles (`user`, `champion`, `budget holder`, `responsibility for failure`), but provides no test distinguishing *missing handoff* from *active incentive divergence* (frontline staff losing overtime/control, KPI/bonus conflict, manager facing severe career downside for failure and minimal upside for savings). Causes false price cuts when incentives block adoption. |
| **G05** | **Switching-cost taxonomy, horizon amortization & clean-start falsifier** *(M13, M02)* | **O** (+F) | `buyer.md:22,25,29` mentions `"switching"` and `"real migration work"` three times without structuring migration, compatibility, downtime, retraining, contractual exit, and data-exit costs—or importing the clean-start vs. incumbent cohort contrast (`buyer-decisions.md:16`). Causes teams to misdiagnose rational inertia as irrational status quo bias. |

### High Severity (7 gaps)

| ID | Gap & Mechanism(s) | Primary Type | Evidence Anchor & Why Decision Risk Is High |
|---|---|---|---|
| **G06** | **AI-driven commoditization & buyer-side WTP erosion** *(M25)* | **B** (+M, O) | `foresight.md:8` notes `"Cheap automation with weak orders can collapse prices"` and `economics.md:20` covers *operator* AI review costs, but runtime lacks a buyer-side check for "good-enough bundled/free AI" eroding WTP—and what still commands payment (accountability, verification, liability, proprietary data, integration, distribution). |
| **G07** | **Cross-budget transferability vs. behavioral mental accounting** *(M11, M05)* | **O** (+F) | `buyer.md:25` compresses both into `"separate budgets"`. Institutional silos (OpEx vs. CapEx, IT vs. Ops cost center, fiscal cutoff, PO limits) are *hard structural constraints*; mental accounting is a *fungible-money framing bias*. Confusing them picks the wrong intervention (re-framing vs. routing to the right budget owner). |
| **G08** | **Hypothetical bias & elicitation-method caveats** *(M20)* | **B** (+O) | Runtime (`buyer.md:12,18`, `validation.md:13`) blocks survey interest from acting as payment evidence, but never names hypothetical bias or flags non-incentive-compatible methods (open-ended "what would you pay?", cheap talk, missing budget salience)—nor warns against universal correction multipliers (`buyer-decisions.md:38`). |
| **G09** | **Real options trade-off: value of waiting vs. cost of delaying** *(M32)* | **O** (+F) | `foresight.md:9` instructs `"Calculate the value of waiting"` with no taxonomy (defer/stage/expand/abandon/switch) and no balancing rule for *cost of delay* (expiring window, carrying cost, lost revenue, rival preemption). Invites either chronic deferral or premature irreversible commitment. |
| **G10** | **Avoidable vs. unavoidable future contractual commitments & salvage value** *(M29)* | **O** | `economics.md:21` states `"Past spend is sunk. Preserve obligations and reusable assets."` It does not explicitly distinguish *non-cancellable future payments* (unavoidable) from *cancellable recurring spend* (avoidable), nor account-book depreciation vs. cash flow, or salvage/resale offsets when comparing retire vs. finish. |
| **G11** | **Buyer-side sunk cost fallacy & rational-commitment falsifier** *(M08)* | **F** (+O) | `economics.md:21` and `increments.md:23` address *operator* past spend only. They omit *buyer-side* escalation of commitment (refusing to leave an underperforming incumbent after heavy setup) and how to separate sunk-cost fallacy from genuine exit penalties, retraining costs, or contractual lock-in. |
| **G12** | **Free alternatives: zero-price (`p=0`) vs. zero total cost & freemium effects** *(M23)* | **O** (+F) | `buyer.md:25,33` cites `"free tools"` / `"free workaround"`, but omits hidden total costs (manual labor, maintenance, privacy/data sharing, ads, outage/compliance risk), discontinuous zero-price preference shifts, and cannibalization of paid tiers by seller-provided free tiers. |

### Medium Severity (9 gaps)

| ID | Gap & Mechanism(s) | Primary Type | Evidence Anchor |
|---|---|---|---|
| **G13** | **Reference pricing & external/internal anchors** *(M24)* | **M** (+B) | `buyer.md:11,22` treats listed prices only as supply facts, ignoring how prior prices, free incumbents, or competitor anchors shape perceived fairness and buyer WTP—plus dark-pattern guard against fake anchors. |
| **G14** | **Subscription fatigue vs. low-frequency billing-unit mismatch** *(M26)* | **M** (+F) | `economics.md:16-17` tests usage-scaling mismatch only; runtime cannot separate *economically irrational idle subscription* (e.g., `pilot-review.md:97-111`) from *recurring-commitment / SaaS-sprawl / renewal-audit fatigue*. |
| **G15** | **Buying committee dynamics (multi-criteria, coalition, turnover)** *(M16)* | **O** | `buyer.md:4,26` lists roles and user-to-payer handoff, but misses conflicting evaluation criteria across seats (IT/Security/Legal/Finance/Ops), sequential vs. parallel sign-offs, and champion-departure risk. |
| **G16** | **Procurement friction stage decomposition & approval cliffs** *(M14)* | **O** | `buyer.md:4`, `economics.md:10`, `models.md:10` lack stage breakdown (vendor onboarding, SOC2/security review, legal redlines, insurance, PO, Net-30/60/90) and credit-card-vs-RFP threshold cliffs that distort sales cycle time vs. true demand rejection. |
| **G17** | **Build-vs-buy full TCO, delay risk & strategic core check** *(M18)* | **O** | `economics.md:17` formula `(A+U)/q` captures static break-even only; omits internal engineering opportunity cost, schedule/delivery failure risk, maintenance drift, bus factor, security/compliance burden, and core-vs-non-core control motives. |
| **G18** | **Internal political resistance & informal blocking** *(M17)* | **M** (+F) | Only formal veto authority (`SKILL.md:25`) exists. Turf protection, "not invented here", union/staff pushback, and passive non-adoption after approval go undiagnosed. |
| **G19** | **Price sensitivity / elasticity & controlled price-vs-non-price isolation** *(M22)* | **O** | `economics.md:9` gives contribution-preservation volume math, and `buyer.md:31` warns against confounding—but no cross-price elasticity, price-cliff awareness, or explicit guidance for distinguishing *too expensive* from *wrong unit / missing proof / wrong buyer*. |
| **G20** | **Loss aversion falsification & no-universal-λ caveat** *(M01)* | **B** (+F) | `buyer.md:25,29` names `"loss exposure"` and loss/gain framing without reference-point asymmetry, falsifier vs. rational downside risk, or caveat that empirical loss-aversion estimates vary widely by context/stakes. |
| **G21** | **Opportunity cost beyond operator hours** *(M28)* | **O** | `economics.md:6-7` defines `w` solely for hours. Capital tie-up (working capital), management attention, channel/audience goodwill slot, and non-hour scarce assets lack explicit accounting checks. |

### Low / Lower-Urgency Severity (10 gaps)

| ID | Gap & Mechanism(s) | Primary Type | Evidence Anchor |
|---|---|---|---|
| **G22** | **Ambiguity aversion vs. rational variance aversion & proof/guarantee test** *(M09)* | **F** (+O) | `buyer.md:22,29` mentions trust/proof without distinguishing unknown-probability aversion (reducible via transparent evidence, bounded pilot, clear SLA) from known-variance risk aversion. |
| **G23** | **Present bias vs. rational liquidity/cash timing & waiting** *(M06)* | **M** (+F) | Runtime handles cash timing (`economics.md:10`, `models.md:14`), not immediate-friction/delayed-benefit self-control failure or procrastination. |
| **G24** | **Choice overload vs. seller-side option-family cost** *(M07)* | **M** (+B) | `increments.md:14-20` covers seller overhead only, not buyer deferral from large/complex assortments (note empirical heterogeneity—choice overload is conditional, not universal). |
| **G25** | **Endowment effect vs. asset specificity & replacement value** *(M03)* | **O** (+B) | Only single word `"ownership"` at `buyer.md:25`; lacks WTA–WTP definition and caveat that ownership premiums shrink with market experience and real replacement-cost differences. |
| **G26** | **IKEA effect vs. founder/DIY optimism & sunk cost** *(M04)* | **M** | Completely absent; distinct from sunk cost (`increments.md:23`) because it inflates *perceived current quality/value* of self-built solutions (buyer workaround or founder product). |
| **G27** | **EVOI test diagnosticity (FP/FN rates) & noise-driven flipping** *(M31)* | **B** | `validation.md:10-12` ranks tests qualitatively well, but omits the risk that a low-diagnosticity / noisy test can flip a decision in the *wrong* direction—so EVSI < EVPI. |
| **G28** | **Reversibility dimensions & unintended irreversibility** *(M33)* | **O** | Runtime uses `"hard to undo"` (`SKILL.md:20`, `foresight.md:9`) without enumerating financial, reputational, contractual, regulatory/data-retention, and platform-lock-in dimensions (e.g., "temporary" beta touching live customer data). |
| **G29** | **Non-linear marginal returns, step-fixed costs & rising CAC** *(M30)* | **O** | `economics.md:6-9` uses linear constant `m, h`, missing hiring/tier step-fixed jumps, channel saturation (rising CAC per marginal cohort), and learning curves. |
| **G30** | **Regret minimization caveats (worked matrix, irrelevant alternatives, emotional regret)** *(M34)* | **O** | `foresight.md:11` defines minimax regret concisely without a worked example, irrelevant-alternatives sensitivity caveat, link to commission vs. omission errors (`validation.md:6`), or separation from emotional regret. |
| **G31** | **Resource-constrained entrepreneurship (affordable loss vs. ruin risk, bricolage)** *(M35)* | **O** | `intake.md:10` says `"affordable loss"`, `economics.md:21` separates employment, and `models.md:14` tracks cash trough—but runtime lacks an explicit ruin/survival-constraint rule explaining when affordable loss overrides expected value, plus bricolage/recombination of existing assets. |

**Primary Gap Type Reconciliation (`N = 31`):** **O = 18** (`G01, G02, G03, G05, G07, G09, G10, G12, G15, G16, G17, G19, G21, G25, G28, G29, G30, G31`) · **M = 6** (`G13, G14, G18, G23, G24, G26`) · **B = 4** (`G06, G08, G20, G27`) · **F = 3** (`G04, G11, G22`).

---

## 4. Redundancies & Overlaps

### A. Textual Duplications & Terminology Drift Across Runtime Files (8 Groups)

| # | Theme | Exact Locations & Key Quotes | Assessment |
|---|---|---|---|
| **R1** | **Buyer authority, veto rights & "silence is not permission"** | `SKILL.md:25` (`"name anyone who can forbid the offer and the written evidence of their position. Silence is not permission."`); `SKILL.md:38` (`"Unknown authority, permission... blocks a stronger verdict."`); `buyer.md:4` (`"veto rights"`); `increments.md:8` (`"Who could forbid it"`); `models.md:10` (`"Keep regulatory, privacy, platform approval, technical acceptance and commercial demand separate."`); `intake.md:7` (`"approval"`); `assessment.md:8` (`"buyer path, rights... critical gate status"`). | **Intentional reinforcement**, slight drift: `buyer.md:4` omits `"written evidence"` and `"silence is not permission"`. Minor bloat across 7 occurrences. |
| **R2** | **Alternatives & "no action" baseline** | `SKILL.md:25` (`"workaround, doing nothing, building internally, outsourcing and the strongest acceptable alternative"`); `SKILL.md:43` (`"include no action"`); `economics.md:3` (`"best feasible alternative"`); `economics.md:21` (`"paid service, a narrower offer, better distribution and no investment"`); `increments.md:18` (`"separate offers, one combined offer, fewer offers and none"`); `foresight.md:11` (`"including no action"`); `intake.md:4` (`"including no action"`); `assessment.md:11` (`"smaller alternative and no action"`). | **8 occurrences across 6 runtime files.** Canonical list belongs in `SKILL.md:25`; downstream files can cross-link concisely. |
| **R3** | **Evidence stage & separating observations from claims** | `SKILL.md:26` (`"owner claims, observations, assumptions, deductions and unresolved questions"`); `buyer.md:7` (`"claim, source or observation... contrary evidence"`); `intake.md:8` (`"Observations with scope, date and denominators"`); `assessment.md:8` (`"observations, owner statements, assumptions, deductions and unknowns... counterevidence"`). | **Terminology drift**: `owner claims` vs. `owner statements`; `unresolved questions` vs. `unknowns`; `contrary evidence` vs. `counterevidence`. Easy cleanup. |
| **R4** | **Switching friction (within a single file!)** | `buyer.md:22` (`"Account for... switching."`); `buyer.md:25` (`"real migration work"`); `buyer.md:29` (`"what effort or exposure did the switch create?"`). | **Unlinked 3x overlap in `buyer.md`.** High risk that an analyst counts switching friction once in the price ceiling, again as a behavioral barrier, and a third time in conversion diagnosis. |
| **R5** | **Sunk cost / past spend** | `economics.md:21` (`"Past spend is sunk. Preserve obligations and reusable assets."`); `increments.md:23` (`"Ignore hours already spent. Compare finishing, pausing... and retiring from today."`). | **Intentional standalone duplication** because quick screens read only `increments.md` (`SKILL.md:20`). Keep both, align wording. |
| **R6** | **Quick-screen escalation conditions** | `SKILL.md:20` (`"a new offer, segment or price, or an addition that needs a new permission, material spend or a commitment outside normal support"`); `increments.md:12` (`"A new permission, material spend or a commitment outside normal support moves the decision to a full review."`). | **Duplicated with omission** (also logged as Conflict **C1** below): `increments.md:12` drops *"new offer, segment or price"*. |
| **R7** | **Value-of-time & double-counting guard** | `economics.md:3` (`"Released salaried hours create cash only if converted into avoided spend or additional contribution. Do not count both for the same hours."`); `economics.md:7` (`"Value time separately from payroll already included."`); `buyer.md:25` (`"idle capacity"` with no cross-link). (Also `buyer-decisions.md:28` non-runtime.) | **Partial overlap with weak cross-linking.** `buyer.md:25` should point explicitly to `economics.md` so buyer-side idle hours aren't counted differently from operator-side hours. |
| **R8** | **Privacy, no-action-from-review & no-silent-revision guardrails** | `SKILL.md:14` (`"Never place a case inside this repository... No outreach, spending, tracking..."`); `SKILL.md:43` (`"Never silently revise prior assessments."`); `validation.md:2` (`"Do not collect payments or contact people"`); `validation.md:6` (`"Never publish a case in a contribution."`); `models.md:19` (`"Never require hidden tracking."`); `intake.md:2` (`"Keep this outside the repository."`); `assessment.md:1,17` (`"private"`, `"without overwriting"`). | **Intentional defense-in-depth** for safety/privacy. Low conflict risk; modest token cost. Retain. |

### B. Cross-Workstream Double-Counting Risk Clusters (12 Clusters)

Introducing 35 mechanisms in v1.3 without mutual-exclusion rules creates high risk of **explaining the same dollar, hour, or refusal twice**:

| # | Overlapping Mechanisms | How Double-Counting Occurs | Recommended Guard Rule |
|---|---|---|---|
| **DC1** | `Status quo bias` (M02) ↔ `Switching costs` (M13) ↔ `Endowment effect` (M03) ↔ `Sunk cost fallacy` (M08) | Attributing a single incumbent renewal to *both* quantified migration cost *and* "bias/inertia" | Deduct measurable migration/exit/retraining costs **first**; invoke behavioral bias only for residual refusal unexplained by cost/risk. |
| **DC2** | `Loss aversion` (M01) ↔ `Career/reputational risk` (M15) ↔ `Ambiguity aversion` (M09) ↔ `Regret minimization` (M34) | Counting one risk-averse refusal 2–4× across psychological, career, uncertainty, and regret labels | Separate **expected payoff asymmetry** (career/contractual downside) from **unquantified uncertainty** (ambiguity) and **preference curvature** (loss aversion). |
| **DC3** | `Mental accounting` (M05) ↔ `Budget ownership` (M11) | Labeling a rigid corporate cost-center rule as irrational "mental accounting" | Ask: *Can the same decision maker legally reallocate the funds today?* If no → M11 (structural); if yes → M05 (behavioral). |
| **DC4** | `Present bias` (M06) ↔ `Real options / waiting` (M32) ↔ `Cash timing / liquidity` (M35, `models.md:14`) | Calling delayed purchase "procrastination" when cash flow or high uncertainty makes waiting optimal | Check cash trough and option value of waiting **first**; invoke M06 only for time-inconsistent delay despite positive immediate liquidity and stable information. |
| **DC5** | `Choice overload` (M07) ↔ `Procurement friction` (M14) / `Buying committees` (M16) | Blaming "too many options" when multi-stakeholder review cycles cause delay | Distinguish *evaluation paralysis from similar choices* (M07) from *sequential sign-off / RFP workload* (M14/M16). |
| **DC6** | `IKEA effect` (M04) ↔ `Sunk cost fallacy` (M08) ↔ `Build vs. buy` (M18) | Explaining internal build loyalty simultaneously as past hours, pride, and build-vs-buy TCO | Sunk cost = refusing to abandon *past outlay*; IKEA = overvaluing *current output quality* due to effort; Build-vs-buy = comparing *forward TCO + control*. |
| **DC7** | `Economic value of time savings` (M27) ↔ `Opportunity cost` (M28) ↔ `Payroll` (`economics.md:3,7`) | Adding avoided salary **plus** billable revenue from the same saved hour, or charging `w` on top of payroll already in `v`/`F` | Every saved or spent hour gets **one** economic allocation per period—never both wage savings and contribution gain. |
| **DC8** | `Free alternatives` (M23) ↔ `AI-driven commoditization` (M25) ↔ `Reference pricing` (M24) | Treating one `$0` AI tool as a separate supply substitute, a commoditization trend, *and* a zero price anchor simultaneously | Measure the substitute's **total delivered net value** once in the price ceiling; keep reference pricing strictly for *perception gaps* above/below that net value. |
| **DC9** | `Subscription fatigue` (M26) ↔ `Billing-unit mismatch` (`economics.md:17`) ↔ `Procurement friction` (M14) | Explaining low-frequency monthly plan refusal as "fatigue" rather than negative arithmetic (`pilot-review.md:102-107`) | Compute annualized equivalent cost vs. pay-per-use **first**; invoke M26 only when recurring commitment is refused even at equivalent/lower total cost. |
| **DC10** | `Revealed vs. stated preferences` (M19) ↔ `Hypothetical bias` (M20) | Treating both as separate evidence defects and penalizing a survey twice | M19 is the **measurement stage taxonomy**; M20 is the **mechanism explaining why stated > revealed**. |
| **DC11** | `Principal-agent` (M10) ↔ `Organizational incentives` (M12) ↔ `Internal political resistance` (M17) ↔ `Buying committees` (M16) | Double-counting one stalled enterprise deal across four overlapping org-buying headings | Map once in a single stakeholder row: **formal authority** (M16), **measurable KPI/payoff conflict** (M10/M12), **informal blocking** (M17). |
| **DC12** | `Reversibility` (M33) ↔ `Real options` (M32) ↔ `Sunk vs. avoidable costs` (M29) ↔ `EVOI` (M31) | Double-counting "wait and test" benefit as both option value and information value | EVOI = value of **reducing uncertainty via an active test**; Real option = value of **retaining flexibility / deferring an irreversible commitment** (including exogenous learning). Both require reversibility/avoidability checks first. |

---

## 5. Conflicting or Ambiguous Rules

No conflicts were invented. Below are **5 genuine inconsistencies / edge-case tensions**, **6 undefined operational thresholds**, and **4 suspected tensions that turned out to be consistent** upon full inspection.

### A. Genuine Inconsistencies & Edge-Case Tensions (5)

| ID | Files & Exact Quotes | Nature of Conflict / Tension | Practical Failure Mode |
|---|---|---|---|
| **C1** | `SKILL.md:20`: *"Use the full review for a new offer, segment or price, or an addition that needs a new permission, material spend or a commitment outside normal support. A quick screen reads [increments](references/increments.md) only and escalates when it exposes one of those conditions."*<br>`references/increments.md:12`: *"A new permission, material spend or a commitment outside normal support moves the decision to a full review. Ordinary support counted in 5 does not by itself."* | **Escalation-list asymmetry.** `increments.md:12` omits *"new offer, segment or price"* even though `SKILL.md:20` requires a quick screen to read `increments.md` *only* and escalate on any of those conditions. | An agent running a quick screen that discovers the "small addition" actually targets a **new segment or price** may fail to escalate to full review. |
| **C2** | `references/buyer.md:22`: *"Calculate an incremental price ceiling from realized value before price minus the best feasible alternative's net value. A negative ceiling means even a zero price fails that comparison. Budget and trust can lower willingness to pay."*<br>`research/pilot-review.md:106-109` *(non-runtime)*: explicitly separates `price ceiling` (`+10/month`), `incremental net value` (`-20/month` at `30/month`), `WTP`, and `actual purchase behavior`. | **Concept compression / sign-trap ambiguity.** Runtime `buyer.md:22` omits *incremental net value at proposed price* and transitions directly from price ceiling to WTP. | An analyst seeing a `30/month` offer lose by `-20/month` to a `10/month` substitute may wrongly state the price ceiling is negative (`-20`) rather than `+10/month` (`REFRAME` vs. `STOP`). |
| **C3** | `SKILL.md:10`: *"No numerical probability without calibrated data."*<br>`references/validation.md:11`: *"Avoid multiplying invented scores."*<br>`references/foresight.md:9`: *"Calculate the value of waiting when the commitment is hard to undo."* | **Methodological tension.** Calculating *"the value of waiting"* formally requires state probabilities/weights, yet runtime bans uncalibrated probabilities and supplies no non-probabilistic fallback rule (unlike minimax regret in `foresight.md:11`). | Agents either **violate `SKILL.md:10`** by inventing probabilities (e.g., "40% chance regulation changes") or skip the waiting-value check entirely. |
| **C4** | `SKILL.md:39`: *"BUILD CANDIDATE when independent, repeatable paid behavior supports the proposed scale, economics survive a credible downside and all critical gates for that scope are supported."*<br>`SKILL.md:40`: *"PILOT CANDIDATE when credible paid commitment, feasible terms and bounded delivery support a limited trial but repeatability is unresolved."*<br>`references/economics.md:20`: *"Assess response deadlines and the worst credible week separately from average hours."* | **Boundary ambiguity on zero-slack scale & repeatability.** Neither line specifies whether 100% capacity utilization with **0 slack** (cf. `R01.md:26`, item 12A: 12 orgs × 2h = 24h vs. 24h capacity) disqualifies `BUILD CANDIDATE` as failing *"credible downside"* (no buffer for unexpected illness/rework), or how many renewals/cohorts satisfy `"repeatable"`. | Inconsistent `BUILD CANDIDATE` vs. `PILOT CANDIDATE` calls on capacity-saturated offers (e.g., exact boundary cases like `R01` item 12A). |
| **C5** | `SKILL.md:37`: *"A pending permission is WATCH only when nothing useful can be tested before the answer. Otherwise VALIDATE."*<br>`references/increments.md:20`: *"A permission that blocks one member blocks only the scope it covers. Check whether a combined offer would spread that block to the rest."* | **Scope-splitting ambiguity.** Unclear whether a single offer blocked by pending permission on Segment A (while non-blocked cost/fulfillment or Segment B tests remain viable) returns one global `VALIDATE` (`SKILL.md:37`) or **two scoped verdicts** (`WATCH` for A + `VALIDATE` for B, per `SKILL.md:33` + `increments.md:20`). | Evaluators either collapse a partially blocked portfolio to `WATCH` (stalling useful work) or return `VALIDATE` without flagging the blocked scope. |

### B. Undefined Thresholds & Operational Ambiguities (6)

| ID | Term & Location | What Is Undefined |
|---|---|---|
| **A1** | `"material spend"` (`SKILL.md:20`, `increments.md:12`) | No threshold relative to cash balance, affordable loss, or reversibility. |
| **A2** | `"affordable loss"` (`intake.md:10`) vs. `"loss limit"` (`SKILL.md:29`) vs. `"time and cash caps"` (`assessment.md:17`) | Three distinct labels for cap/loss bounding with no rule defining how to set an affordable loss (liquid runway, monthly disposable cash, worst credible downside). |
| **A3** | `"credible downside"` (`SKILL.md:39`, `economics.md:10`) | Mentions `"lower volume, higher support or delayed cash"`, but gives no non-arbitrary heuristic (e.g., historical worst analog, one-billing-cycle delay, documented variance range). |
| **A4** | `"small reversible addition"` / `"normal support"` (`SKILL.md:20`, `increments.md:12`) | Undefined boundary relative to `H` (sustainable hours) or current support SLA/promises. |
| **A5** | `"minimum viable reachable segment"` / `"meaningful"` denominator (`economics.md:11`) | No rule stating what makes an observational conversion denominator meaningful when small qualitative counts exist. |
| **A6** | `"written evidence of their position"` (`SKILL.md:25`) | Unclear which artifacts suffice (email vs. signed addendum vs. published policy/ToS) and how stale dates apply outside platform rules (`models.md:19` requires `"verification date"` only for platform risk, not general veto evidence). |

### C. Suspected Tensions Verified as **Consistent** (4 — *Not* Conflicts)

| # | Apparent Tension | Why It Is Actually Consistent |
|---|---|---|
| **NC1** | `BUILD CANDIDATE` listed *above* `PILOT CANDIDATE` in `SKILL.md:39-40` despite `"Apply the first relevant rule"` (`SKILL.md:33`). | **Consistent (stricter-first ordering).** `BUILD` requires resolved repeatability + surviving downside + supported scale. Placing `PILOT` first would accidentally capture `BUILD`-ready cases that also satisfy `"credible paid commitment"`. (One clarifying clause noting stricter-first order would still aid readability.) |
| **NC2** | Offline default (`SKILL.md:16`) vs. `"look for published results of a comparable offer"` (`SKILL.md:28`, `economics.md:14`). | **Consistent.** `SKILL.md:16` governs authorization (`"If the user requests or authorizes current research..."`), `buyer.md:7` repeats `"when public research is authorized"`, and `economics.md:14` states `"If none is found, say so and keep volume conditional."` (Adding `"when supplied or authorized"` to `SKILL.md:28` removes any skim-reading confusion.) |
| **NC3** | `"A quick screen reads increments.md only"` (`SKILL.md:20`) vs. `increments.md:12` emitting `VALIDATE`. | **Consistent.** `SKILL.md` is already loaded as the entry point (supplying the verdict definitions at lines 31–41); `increments.md` is simply the sole *reference* file required. |
| **NC4** | Statistical sample formula `n = 97` at `e = 0.10` (`validation.md:4`) vs. `"proportionate test"` / `"cheapest test"` (`validation.md:1-2`). | **Consistent.** `validation.md:4` explicitly scopes `n = 97` to `"If estimating a rate with independent representative units..."`, immediately adds `"For small qualitative pilots report counts and limits"`, and `validation.md:3` separates sample size from the commercial hurdle. |

---

## 6. Boundary & Generalization Risks

1. **Overclaiming & Universal Point-Estimate Risk (Calibration Guard)**  
   `README.md:43` and `SKILL.md:10` correctly state there is no calibrated success probability. Adding academic behavioral/WTP literature in v1.3 risks smuggling in **universal point estimates** (e.g., loss-aversion `λ ≈ 2`, generic hypothetical-bias scaling factors, or fixed elasticity benchmarks). As `research/buyer-decisions.md:38` explicitly warns: *"Do not use a universal correction factor for enterprise pricing."* Any v1.3 empirical parameter cited in research docs must carry heterogeneity ranges, study context, and verification tags—and stay **out** of runtime defaults.

2. **Dual-Use Dark-Pattern & Manipulative Pricing Risk**  
   `1.2.0` explicitly forbids `"manufactured scarcity"` (`buyer.md:25`), `"hidden tracking"` (`models.md:19`), `"psychological diagnosis"` (`buyer.md:25`), and review-triggered outreach/spending (`SKILL.md:14`). Expanding into WS1 (loss aversion, present bias, choice overload, endowment effect, IKEA effect, ambiguity aversion) and WS3 (reference pricing, subscription fatigue) introduces **dual-use risk**: agents could convert diagnostic concepts into manipulative sales tactics (fake countdown timers, decoy tiers, misleading anchors, obstructive cancellation flows, drip pricing). Every v1.3 behavioral/WTP addition must carry an explicit **diagnostic-only, non-manipulative** constraint.

3. **WEIRD, Western, Formal-Contract & English-Only Bias**  
   Much foundational behavioral-economics and B2B-procurement literature relies on WEIRD lab cohorts or Western enterprise SaaS norms (SOC2, Net-30, formal RFP, credit-card SaaS). While `SKILL.md:10,14` mandates working in the user's language and never assuming region/industry (and `R01.md:17` tests Arabic item `03B`), `1.2.0` leans subtly toward formal written artifacts (`"signed order"`, `"written evidence"`, `"procurement calendar"`). In emerging markets, informal economies, and cash-on-delivery / WhatsApp-mediated commerce:
   - Verbal/reputational commitments, mobile money, and cash-on-delivery replace SaaS checkouts.
   - High inflation / FX volatility (`models.md:14` mentions FX briefly) destabilizes nominal reference prices and multi-period cash worksheets.
   - Family-business / unpaid labor blurs payroll vs. opportunity-cost boundaries.  
   Note also `research/pilot-review.md:20` explicitly documents English/developer/AI launch-archive homogeneity bias.

4. **Sector & Buyer-Size Heterogeneity**  
   `economics.md:6` assumes a compact operator-hours model (`H, K, h, w`), while `buyer.md:4` introduces multi-role procurement structures. v1.3 should flag **context activation** rather than forcing every mechanism on every case:
   - *Consumer / prosumer*: mental accounting, present bias, choice overload, free alternatives, reference pricing, subscription fatigue matter most.
   - *SMB / solo services*: time-savings divisibility, cash trough, switching effort, owner IKEA/sunk-cost bias, opportunity cost dominate.
   - *Enterprise / public sector / regulated (healthcare, fintech, hardware)*: principal-agent splits, budget silos, procurement cliffs, buying committees, career/blame asymmetry, internal politics, regulatory liability dominate.

5. **AI Commoditization Evidence Immaturity**  
   Peer-reviewed causal field evidence on AI-driven WTP compression across SaaS and knowledge services is rapidly evolving and **far thinner** than classic behavioral/WTP meta-analyses. Treating industry anecdotes or LLM benchmarks as settled laws risks over-predicting price collapse (ignoring liability, verification, integration, compliance, and trust moats) *or* under-predicting it (ignoring rapid substitution by bundled AI tools).

6. **Time-Value Linearity, Fragmentation & Peak-Load Assumptions**  
   `economics.md:3,6-7` models hours as homogeneous, continuous, and linearly convertible into cash (`L = K + N*h`, `C - w*L`; cf. `R01.md:18` specifying `"divisible work"`). In practice:
   - Micro-savings (5–15 min scattered across a day) suffer high fragmentation loss and rarely turn into avoided payroll or extra billable slots.
   - Peak-deadline hours carry far higher shadow value than slack hours (`economics.md:20` notes `"worst credible week"`, which is not yet tied to `w`).
   - Unpaid founder/family labor in bootstrapped firms carries burnout/health/attrition risk even when cash outflow is zero.

7. **Observability, Recognition & Non-Causal Evaluation Limits**  
   Per `research/pilot-review.md:13-33` and `research/BT02.md:19,23`, public silence is ambiguous (quiet zero vs. quiet private sales), LLM evaluators can exhibit archetype recognition even on blinded cases, and **prospective outcome recording alone does not establish causal identification**. v1.3 recommendations must not claim "validated accuracy" until tested on unseen paired scenarios with a matched no-method baseline (`research/R01.md:38`).

---

## 7. Actionable v1.3 Change Proposal Map *(Research-Only — No Files Edited)*

**Token-Budget Principle:** Keep `SKILL.md` around **≤ 950 words** (currently 867 words). Target **+750 to +1,100 net new words total** across the 9 runtime files (~18–25% growth from 4,251 words → ~5,000–5,350 words), preserving rapid loading and crisp verdict reliability.

### Bucket 1 — Add (Minimal, High-Leverage Runtime Additions)

| Target File | Proposed Addition (Concise Rule) | Gaps Addressed | Est. Net Words |
|---|---|---|---:|
| `references/buyer.md` | **Offer executability check** before interpreting silence/zero sales (checkout matches quoted price, unit, terms; live exposure duration; unrendered shell = `Unknown`). | G01 | +70 |
| `references/buyer.md` | **Four-term pricing split**: `price ceiling`, `incremental net value at proposed price`, `WTP`, `actual purchase` (plus sign-trap note from `pilot-review.md:106-109`). | G02 | +75 |
| `references/buyer.md` | **Behavioral vs. rational rivalry table (compact)**: separate *structural switching costs* (migration, compatibility, downtime, retraining, exit, clean-start contrast), *budget silos vs. mental accounting*, *incentive/blame asymmetry & informal blockers*, *free total cost vs. zero price*, *hypothetical bias*, *reference anchors*, *subscription fatigue vs. unit mismatch*, and *non-manipulative guard*. | G04, G05, G07, G08, G11, G12, G13, G14, G18, G20, G22, G23, G24, G25, G26 | +280 |
| `references/buyer.md` | **Buying committee & procurement stage note**: criteria divergence across seats, champion turnover, stage list (security/legal/onboarding/Net-terms), approval-threshold cliffs. | G15, G16 | +85 |
| `references/economics.md` | **Time-savings divisibility & non-cash caveat** + 3-line **idle vs. backlog matched example** (adapted from `buyer-decisions.md:21-28`, non-double-counting guard). | G03 | +110 |
| `references/economics.md` | **Avoidable vs. unavoidable future commitments & salvage** + **build-vs-buy TCO extensions** (opportunity cost of capital/attention, build delay/drift, core vs. non-core) + **non-linear step-fixed / rising-CAC caveat** + **ruin/affordable-loss constraint**. | G10, G17, G21, G29, G31 | +150 |
| `references/foresight.md` | **AI-driven commoditization lens** (buyer-side WTP compression vs. accountability/verification/integration/liability wedges; emerging-evidence caveat) + **Real-options waiting-vs-delay rule** (non-probabilistic dominance/range check!). | G06, G09 | +130 |
| `references/validation.md` | **Test diagnosticity (FP/FN noise-flipping) warning** + **one-line elicitation warning** (hypothetical surveys cannot calibrate price; no universal multipliers). | G08, G27 | +60 |
| `references/models.md` | **Informal/emerging-market & reversibility dimensions** (data, trust, contract, regulatory, platform; unintended irreversibility; non-written/FX/CoD adaptation). | G28 + §6.3 | +65 |
| **Gross additions (before consolidation)** | — | — | **~+1,025** |

### Bucket 2 — Consolidate (Eliminate Duplication & Terminology Drift)

| Action | Files | Est. Saved Words |
|---|---|---:|
| Unify switching friction inside `references/buyer.md` (R4) into one taxonomy + short cross-links. | `buyer.md:22,25,29` | −45 |
| Replace repeated full alternative lists (R2) with canonical list in `SKILL.md:25` and short pointer (`"same alternatives and horizon"`) elsewhere. | `economics.md`, `increments.md`, `foresight.md`, `assessment.md` | −50 |
| Standardize drifted terms (R3, A2): `owner claims` (not `owner statements`), `unknowns` (not `unresolved questions`), `counterevidence` (not `contrary evidence`), and define `affordable loss` once as the cap/loss-limit term. | `SKILL.md`, `buyer.md`, `intake.md`, `assessment.md` | −25 |
| Add a 1-line cross-link from `buyer.md:25` (`idle capacity`) to `economics.md` time-value rule (R7), and keep `DC1–DC12` anti-double-counting rule as one tight sentence in `buyer.md` / `foresight.md`. | `buyer.md`, `foresight.md` | +25 (net) |
| **Net consolidation savings** | — | **~−95** |

*Estimated net runtime growth: ~+930 words (`4,251` → `~5,180` words, ~22% increase).*

### Bucket 3 — Clarify (Fix All 5 Genuine Tensions & Key Undefined Thresholds)

1. **C1 (`increments.md:12`)**: Add `"new offer, segment, or price"` so standalone quick-screen escalation matches `SKILL.md:20` word-for-word.
2. **C2 (`buyer.md:22`)**: Insert explicit formula distinguishing `price ceiling` vs. `incremental net value at proposed price` vs. `WTP` vs. `actual purchase`.
3. **C3 (`foresight.md:9`)**: Replace `"Calculate the value of waiting"` with `"Compare the benefit of waiting against the cost of delay (expiring window, carrying cost, preemption) using scenario ranges—never invented probabilities."`
4. **C4 (`SKILL.md:39-40`)**: Clarify **stricter-first ordering** (`NC1`), note that **zero-slack capacity** triggers fragility review under *"credible downside"*, and state that `"repeatable"` requires *independent* cohorts/renewals beyond a one-time exception.
5. **C5 (`SKILL.md:37` + `increments.md:20`)**: Allow **scoped split verdicts** when a pending permission blocks one segment/option while another test or segment remains legally testable (`WATCH` for blocked scope; `VALIDATE` for testable scope).
6. **A1–A6**: Provide non-arbitrary *qualitative* anchors (e.g., tie `"material spend"` to the operator's stated affordable loss; tie `"credible downside"` to historical variance, one-cycle payment delay, or documented stress scenario; specify that stale/undated written policies count as unverified until dated; keep `"when supplied or authorized"` in `SKILL.md:28`).

### Bucket 4 — Leave Unchanged (Proven `1.2.0` Strengths)

- **Six verdict labels and exact names** (`STOP`, `REFRAME`, `WATCH`, `VALIDATE`, `BUILD CANDIDATE`, `PILOT CANDIDATE`) and their stricter-first sequence (`SKILL.md:35-41`).
- **Offline-first, privacy, zero-telemetry, and no-action-from-review boundaries** (`SKILL.md:14-16`, `models.md:19`, `validation.md:2,6`).
- **No numerical probability without calibrated data** (`SKILL.md:10`, `README.md:43`).
- **Core one-period marginal-economics equations** (`economics.md:5-11`) and **6-rung Evidence Ladder** (`buyer.md:9-18`).
- **Quick Screen 6-question workflow & standalone-file design** (`increments.md:3-12`, apart from fixing C1).
- **Precision formula caveat (`n = 97` at `e = 0.10`)** vs. qualitative pilot reporting (`validation.md:4`).
- **Non-runtime research isolation** (`R01.md:7`, `BT02.md:7`).

### Bucket 5 — Explicitly Keep OUT of the Runtime Skill

To preserve token budget, avoid overfitting, and prevent instruction dilution, keep the following strictly in `research/v13/` (or optional lazy-loaded background reading—**not** in `SKILL.md` / default references):
- All 35 full academic literature reviews, DOIs, effect-size tables, sample-size debates, and replication histories.
- Universal behavioral multipliers or calibration constants (`λ`, hypothetical-bias divisors, elasticity averages).
- Long formal derivations (EVPI/EVSI integrals, Black-Scholes / PDE real-options math, multi-agent game theory).
- Extensive worked scenario banks and fictional counterexamples (keep **at most 1** ultra-short 3-line worked control per tricky arithmetic concept, e.g., time savings and price-ceiling sign trap).
- Historical backtesting protocols (`BT02.md`, `pilot-review.md` cohort designs A/B/C).
- Any persuasion playbook, pricing psychology "tricks", or dark-pattern recipes.

### Recommended Gate Before Any Runtime `1.3.0` Merge

Follow the repository's own verification discipline (`research/R01.md:38-40`):
1. Resolve open questions from Workstreams 1–4 and merge verified research into `research/v13/`.
2. Draft minimal runtime edits on a separate candidate branch, verifying total runtime stays within budget (~5,350 words max).
3. Run paired unseen evaluation scenarios (including **`REFRAME` cases**, which `R01.md:40` notes `R01` omitted, plus non-English/emerging-market cases and anti-double-counting minimal-contrast pairs) against both `1.2.0` and `1.3.0` candidate plus a matched no-method arm before claiming improvement.
4. Confirm zero regression on hard-constraint gates (`STOP` / `WATCH` / `VALIDATE` safety).

---

## 8. Verification Checklist

- [x] **Owned file only:** Created `research/v13/methodology-gap-analysis.md`.
- [x] **Zero runtime or existing-file edits:** Did **not** modify `SKILL.md`, `references/*`, `templates/*`, `tests/*`, `workflows/*`, `LICENSE`, `README.md`, `CHANGELOG.md`, or existing `research/*.md`.
- [x] **Zero repo scripts executed:** Did **not** run `tests/check.py` or any repository script (read-only `git rev-parse`/`git status` and `wc` used only to verify commit SHA and file sizes).
- [x] **Exact commit verified:** `db9d1d7afb362882824a2e977648b5e9e19bae7c` (method version `1.2.0`).
- [x] **All 35 mechanisms mapped:** WS1 (9) + WS2 (9) + WS3 (9) + WS4 (8) = 35, with exact file + line citations and runtime vs. non-runtime separation.
- [x] **Exact counts reconciled:** Coverage `2 + 18 + 9 + 6 = 35`; Gaps `5 Critical + 7 High + 9 Medium + 10 Low = 31` (`O: 18, M: 6, B: 4, F: 3`); Redundancies `8 textual + 12 double-counting clusters`; Conflicts `5 genuine + 6 undefined thresholds + 4 verified consistent`.
- [x] **No fabricated evidence or scores:** `research/R01.md` inspected for protocol/structure only; zero R01/R02/BT02 scores, private data, or unverified academic numbers invented.
