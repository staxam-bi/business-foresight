# BT02 Pilot Methodological Review

**Reference Snapshot:** Business Foresight `1.2.0` (`b75cf27cddef9c8c69cb367fced0b26df9364b4b`)  
**Scope:** Feasibility review of the six-case historical backtesting pilot protocol (`research/BT02.md`).  
**Privacy & Empirical Notice:** This document contains **no empirical case data**, no real product names, no source URLs, no real counts or scores, no identifying details, and no private paths. It modifies **no runtime skill files** and does **not** authorize expanding the sample beyond the pilot. A pilot tests evaluation feasibility, not predictive accuracy.

---

## 1. General Methodological Limitations & Endpoint Feasibility

Evaluating small product decisions retrospectively from public archives introduces six structural limitations that should be resolved before committing capacity to a larger cohort (`6 + 12 + 12`):

1. **Asymmetric public observability of payment outcomes (disclosure and censoring bias):**
   A binary endpoint asking whether at least one independent buyer paid within 180 days depends on private payment ledgers. In general public launch archives, voluntary disclosures are heavily asymmetric: revenue leaderboards surface positive outcomes (positive-disclosure bias), while voluntary failure essays surface failures (negative-disclosure bias), and both *quiet zero sales* and *quiet private sales* look identical (public silence). Scoring only resolved cases therefore risks severe bias in whichever direction disclosure leans, and treating silence, low downloads, site closure, or listing price alone as confirmed zero sales violates evidentiary standards.
2. **Pre-cutoff offer executability gap (announcement ≠ live checkout):**
   Public launch posts frequently state concrete prices and billing units before a matching checkout exists. Client-side single-page app shells archived as minimal HTML can conceal whether a site actually offered live recurring billing, only a waitlist form, or a refundable reservation deposit. Similarly, an offer may pivot away from its stated transaction structure days after launch, leaving insufficient live exposure to interpret non-purchase as demand failure.
3. **Multi-channel cutoff (`T0`) drift:**
   Using a single launch archive's post timestamp as `T0` can miss earlier public paid offers for the exact same SKU published on code repositories, secondary developer communities, or the product's own site days or weeks earlier. Even when pre-existing sales are excluded, an inaccurate `T0` shifts the 180-day window and blurs publication-lag controls.
4. **Convenience sampling and homogeneity of public launch forums:**
   Keyword-sliced queries against a developer-oriented launch archive systematically overrepresent English-language, solo-operated, developer-adjacent, and AI-exposed launches while underrepresenting offline small businesses, non-English markets, and quiet B2B launches. Archive query limits can also require deterministic chronological slicing, and filtering for explicit price + unit excludes a large share of free-tier, waitlist, and "contact sales" launches.
5. **Pre-cutoff social-proof ambiguity and minor recognition risk:**
   Launch-day landing pages occasionally pair customer-outcome slogans or short testimonial quotes with first-day launch language without clarifying whether quotes represent paying buyers, unpaid testers, or placeholders. Separately, clean-context evaluators using pretrained language models can recognize a familiar product archetype even after names, domains, URLs, handles, and exact dates are stripped. Recognition flags should always remain mandatory and reported separately from unflagged cases.
6. **Runtime evaluation versus predictive endpoint feasibility:**
   A decision verdict (such as `VALIDATE` or `REFRAME`) answers *"what commitment is warranted right now?"* — it is structurally distinct from a binary forecast of whether a single sale might occur within 180 days. Evaluating decision quality (such as identifying missing gates, billing-unit mismatches, or unverified assumptions) requires its own pre-registered rubric rather than being assumed superior from richer structured prose or inferred from raw binary hit rates on a sparsely observable endpoint.

### Distinguishing Observability, Reliability, Predictive Validity, and Causal Identification

Future backtest designs should keep four distinct methodological properties separate rather than conflating them:

- **Outcome observability:** Whether the chosen endpoint can actually be observed symmetrically for paid sales, zero sales, and abandonments instead of disappearing into silence.
- **Measurement reliability:** Whether recorded outcomes accurately represent the target construct without mislabeling (e.g., corroborated payment vs. self-report, refundable deposits, or usage proxies).
- **Predictive validity:** Whether pre-outcome forecasts or triage rules accurately anticipate unseen future outcomes, evaluated using frozen pre-cutoff forecasts, coverage, common calls, and error/delay cost sensitivity.
- **Causal identification:** Whether differences in outcomes can be attributed to a specific cause (or to following a method's advice versus a counterfactual action) rather than confounding, market drift, or operator self-selection. Establishing causal claims requires an explicit identification strategy and relevant controls (such as randomization, matched/quasi-experimental designs, or controlled interventions) — **prospective outcome recording alone does not establish causal identification**.

### Candidate Replacement Endpoint Designs for a *New* Cohort (No Relabeling)

Do **not** relabel the current pilot cohort's endpoint or unresolved cases. For a *new*, separately pre-registered cohort, consider one of three designs depending on maintainer priorities:

- **Option A — Systematically observable historical transaction venues:** Pre-register a sampling frame limited at `T0` (before checking outcomes) to venues where transaction counts or paid status are logged systematically by a third party (snapshotted both at `T0` and `T0 + 180d`). Preserve delisted or silent entries as censored rather than dropping them. This improves *outcome observability* and *measurement reliability* for transactions, while introducing venue-selection bias and never proving profit from gross revenue.
- **Option B — Two-part milestone with explicitly labeled proxy (for general launch archives):** Verify offer executability at `T0` first, then track (1) an *executable continuation proxy* (active checkout at stated terms plus dated maintenance/release beyond a pre-registered lag window — explicitly labeled **not** a payment or profit outcome) alongside (2) corroborated payment where publicly observable.
- **Option C — Prospective voluntary outcome recording:** Recruit consenting operators prospectively who agree *before* outcomes are known to maintain a private 90/180-day payment log regardless of success, failure, or abandonment (all case records kept outside this public repository). This improves *outcome observability* and *measurement reliability* and reduces *retrospective hindsight bias and model-memory leakage*, but remains subject to voluntary opt-in selection bias and attrition — and **does not by itself establish causal identification**.

---

## 2. Proposed Methodological Rule (Not Applied to Runtime Skill)

**Recommendation:** Propose **one narrow evaluation-protocol rule** (candidate for `tests/backtesting.md` — and optionally a single clarifying line in `references/buyer.md` if maintainers later accept it during a versioned release). **No runtime change is made in this PR**, and existing verdict semantics remain unchanged.

### Proposed Rule: Verify Offer Executability Before Treating Silence as Demand Evidence

- **Rule statement:** Before classifying non-purchase or silence as evidence against demand — either in a live review or a historical backtest — verify that the **stated paid offer was actually executable on the stated channel at the cutoff date**:
  1. The transaction path matches the quoted price, billing unit, and delivery terms (not merely an email waitlist, unlinked store placeholder, or refundable reservation deposit for a different unit).
  2. The offer remained live and executable long enough for qualified exposure (or record early withdrawal/pivot separately as *inadequate exposure*, not *zero demand*).
  3. For client-side web snapshots, note explicitly when only an unrendered shell was archived so evaluators treat checkout readiness as `Unknown` rather than `Verified`.
- **Decision error targeted:** Confounding a *non-executable offer* or *aborted exposure window* with *negative market demand*, which prematurely blames price, value, or audience fit when no buyer could complete the stated transaction.
- **Activation condition:** Any review or historical evaluation citing zero observed sales, non-conversion, or silence after a public launch announcement.
- **Fallback when inputs are missing:** If live checkout terms at `T0` cannot be verified (e.g., missing archive, client-side shell, or private link), mark `offer_executability = Unknown`, cap the evidence stage accordingly, and classify silence as `inconclusive` / `unresolved`.
- **Boundary condition:** Verified checkout executability plus zero purchases removes the *non-executable offer* explanation, moving the diagnosis to *unexplained non-conversion*. It does **not** by itself prove why buyers declined; existing `REFRAME` / `STOP` rules trigger only once mechanism evidence (e.g., buyer objections, alternative costs, or binding constraints) explains the refusal.
- **Why not a broader runtime change?** The current `1.2.0` runtime already separates `Silence is not permission`, `No response without exposure is inconclusive`, and the distinction between `VALIDATE` and `STOP`. Adding heavier scoring checklists or new verdict labels to `SKILL.md` would bloat the entry point without fixing the underlying measurement gap identified in feasibility testing.

---

## 3. Newly Invented Synthetic Examples

All three scenarios below are completely fictional, ordinary examples created solely to illustrate the proposed executability rule and downstream economic reasoning.

### Matched Pair — Checkout Executability Control (Examples 1A and 1B)

Examples 1A and 1B hold **all** of the following constant:
- **Business:** A fictional neighborhood courier cooperative.
- **Product:** Scheduled local parcel-pickup plan (unlimited local pickups within a same-day window).
- **Price:** `30/month` recurring plan.
- **Audience:** Independent local retail shops in the same district.
- **Qualified exposure:** `40` qualified local shops receive the same offer sheet and web link, producing `28` unique web-page visits.
- **Observation period:** `30` days.
- **Information presented:** Identical offer description, pickup terms, and stated `30/month` price.
- **Existing alternatives:** An on-demand local runner at `15` per pickup (individual shop shipment frequencies and buyer objections are not yet observed).

Only **checkout executability** changes between 1A and 1B:

#### Example 1A — Non-Executable Checkout

- **Changed variable:** The linked web page contains only a waitlist email form; no working `30/month` checkout exists. (`0` subscriptions collected.)
- **Expected Decision Verdict & Scope:** `VALIDATE` (scope: `30/month` scheduled-pickup plan).
- **Evidence Interpretation:** Inconclusive / non-executable offer. Zero subscriptions provide **no** evidence about buyer willingness to pay because no exposed shop could complete the `30/month` transaction.
- **Recommended Next Test:** Replace the waitlist-only form with a verified live `30/month` checkout (or direct prepaid invoice path) and re-run exposure with a pre-stated minimum before judging demand or altering price.

#### Example 1B — Executable Checkout, Unexplained Non-Conversion

- **Changed variable:** The linked web page presents a verified, working `30/month` online checkout. (`0` subscriptions collected; no buyer replies or shipment frequencies have been gathered yet.)
- **Expected Decision Verdict & Scope:** `VALIDATE` (scope: diagnose conversion failure on the executable `30/month` plan — do **not** force a verdict change merely because checkout works).
- **Evidence Interpretation:** Real non-conversion under live executable exposure. The *non-executable offer* explanation is ruled out, **but the failure mechanism remains unresolved** (e.g., billing-unit mismatch, low pickup frequency, trust friction, switching cost, or wrong buyer role).
- **Recommended Next Test:** Run brief switch/stay reconstruction interviews with `5–10` exposed shops (recording actual recent pickup counts, current courier spend, and specific objections) to distinguish price/unit mismatch from trust, timing, or authority barriers before reframing the offer.

### Separate Third Example — Explicit Buyer Objections & Economic Equivalence (`REFRAME`)

#### Example 2 — Verified Checkout With Observed Usage & Objection Evidence

- **Scenario:** Using the same cooperative, `30/month` scheduled-pickup plan, verified working checkout, `40` qualified local shops reached, `28` checkout visits, and `0` paid subscriptions over `30` days — **additional mechanism evidence is now observed:** `11` exposed shop owners explicitly reply that they ship only **`2` pickups per quarter** using the existing on-demand runner at **`15` per pickup**, and decline the `30/month` plan because they would pay for idle weeks with no added speed or reliability benefit.
- **Expected Decision Verdict & Scope:** `REFRAME` (scope: billing unit and pricing structure for low-frequency local shippers).
- **Verified Arithmetic (assuming equivalent outcomes and no additional switching costs or benefits):**
  - Existing alternative cost: `15/pickup × 2 pickups/quarter = 30/quarter` → **`10/month` equivalent** (`30 ÷ 3`).
  - Proposed plan cost: `30/month × 3 months/quarter = 90/quarter`.
  - Excess cost of proposed plan at `30/month`: `90 - 30 = 60/quarter` (`30 - 10 = 20/month`).
- **Economic Terms Kept Distinct:**
  - **Price ceiling (maximum economically equivalent monthly price):** **`+10/month`** (`+30/quarter`). This ceiling is **positive**, not negative. A price ceiling becomes negative only when even a `0` price leaves the buyer worse off than the alternative (e.g., due to switching friction, added risk, or inferior outcomes).
  - **Incremental net value (at the proposed `30/month` price):** **`10 - 30 = -20/month`** (`30 - 90 = -60/quarter`).
  - **Willingness to pay (WTP):** A buyer's subjective maximum acceptable price after accounting for perceived value, trust, budget constraints, and switching costs; WTP may fall below `+10/month` (if switching or trust friction applies) or rise above it only with demonstrated extra benefits.
  - **Actual purchase behavior:** Observed arm's-length payment under live executable terms (`0` purchases observed at `30/month` here), which reflects WTP *together with* exposure, timing, authority, and checkout friction.
- **Binding Constraint:** Billing-unit mismatch — a flat monthly subscription charges low-frequency shops for idle weeks while the existing substitute is billed per pickup.
- **Recommended Replacement Test:** Reframe to a per-pickup rate or prepaid multi-pickup bundle aligned with intermittent quarterly usage, and test live paid commitment against the `15`/pickup substitute.

---

## 4. Maintainer Reviewer Checklist

Use this checklist before approving any follow-up work or sample expansion:

- [ ] **Privacy & boundary check:** Confirm this PR touches **only** `research/pilot-review.md` (besides pre-existing `research/BT02.md`), adds no scripts, modifies no runtime files/workflows/licenses, and contains zero real cases, disguised real cases, source URLs, empirical counts/scores, identifying details, or local paths.
- [ ] **Economic & causal-reasoning check:** Confirm the four-concept economic distinction (price ceiling vs. incremental net value vs. WTP vs. actual purchase behavior) and four-property methodological distinction (observability vs. reliability vs. predictive validity vs. causal identification) are clear and accurate.
- [ ] **Protocol & blinding review:** Confirm whether the maintainer accepts the private process attestation (frozen protocol → frozen blinded packets → clean-context zero-tool evaluations → blind post-cutoff verification) or wants additional external audit checks for future cohorts.
- [ ] **Endpoint feasibility gate (required before expansion):** Decide which design option (Option A, Option B, Option C, or a combination) applies to any *new* cohort (`12 development + 12 untouched confirmation`). Do **not** expand the current public launch-archive design expecting high symmetric resolution on private payment ledgers.
- [ ] **Executability rule decision:** Decide whether to adopt the proposed *"verify offer executability before treating silence as demand evidence"* rule in `tests/backtesting.md` (and optionally `references/buyer.md`) in a separate future versioned PR with regression fixtures — or record a justified no-change decision.
- [ ] **Cross-channel `T0` & recognition standards:** Confirm whether future backtests must run a pre-cutoff multi-channel check before freezing `T0` and how cases with `suspected` evaluator recognition should be handled in sensitivity tables.
- [ ] **Explicit expansion authorization:** Note that merging this review PR reviews the public methodology artifact only — it does **not** authorize expanding beyond the six-case pilot.
