# BT02 Pilot Methodological Review

**Reference Snapshot:** Business Foresight `1.2.0` (`b75cf27cddef9c8c69cb367fced0b26df9364b4b`)  
**Scope:** Feasibility review of the six-case historical backtesting pilot protocol (`research/BT02.md`).  
**Privacy & Empirical Notice:** This document contains **no empirical case data**, no real product names, no source URLs, no real counts or scores, no identifying details, and no private paths. It modifies **no runtime skill files** and does **not** authorize expanding the sample beyond the pilot. A pilot tests evaluation feasibility, not predictive accuracy.

---

## 1. General Methodological Limitations & Endpoint Feasibility

Evaluating small product decisions retrospectively from public archives introduces six structural limitations that should be resolved before committing capacity to a larger cohort (`6 + 12 + 12`):

1. **Asymmetric public observability of payment outcomes (censoring bias):**
   A binary endpoint asking whether at least one independent buyer paid within 180 days depends on private payment ledgers. In general public launch archives, positive outcomes occasionally surface through voluntary revenue disclosures or verified third-party billing widgets, while both *quiet zero sales* and *quiet private sales* look identical (public silence). Scoring only resolved cases therefore risks severe positive-disclosure bias, and treating silence, low downloads, site closure, or listing price alone as confirmed zero sales violates evidentiary standards.
2. **Pre-cutoff offer executability gap (announcement ≠ live checkout):**
   Public launch posts frequently state concrete prices and billing units before a matching checkout exists. Client-side single-page app shells archived as minimal HTML can conceal whether a site actually offered live recurring billing, only a waitlist form, or a refundable reservation deposit. Similarly, an offer may pivot away from its stated transaction structure days after launch, leaving insufficient live exposure to interpret non-purchase as demand failure.
3. **Multi-channel cutoff (`T0`) drift:**
   Using a single launch archive's post timestamp as `T0` can miss earlier public paid offers for the exact same SKU published on code repositories, secondary developer communities, or the product's own site days or weeks earlier. Even when pre-existing sales are excluded, an inaccurate `T0` shifts the 180-day window and blurs publication-lag controls.
4. **Convenience sampling and homogeneity of public launch forums:**
   Keyword-sliced queries against a developer-oriented launch archive systematically overrepresent English-language, solo-operated, developer-adjacent, and AI-exposed launches while underrepresenting offline small businesses, non-English markets, and quiet B2B launches. Furthermore, API hit caps require deterministic date-slicing, and filtering for explicit price + unit excludes a large share of free-tier, waitlist, and "contact sales" launches.
5. **Pre-cutoff social-proof ambiguity and minor recognition risk:**
   Launch-day landing pages occasionally pair customer-outcome slogans or short testimonial quotes with first-day launch language without clarifying whether quotes represent paying buyers, unpaid testers, or placeholders. Separately, clean-context evaluators using pretrained language models can recognize a familiar product archetype even after names, domains, URLs, handles, and exact dates are stripped. Recognition flags should always remain mandatory and reported separately from unflagged cases.
6. **Runtime evaluation versus predictive endpoint feasibility:**
   A decision verdict (such as `VALIDATE` or `REFRAME`) answers *"what commitment is warranted right now?"* — it is structurally distinct from a binary forecast of whether a single sale might occur within 180 days. Comparing baseline and method forecasts requires separating decision quality (catching unbounded support obligations, permission gates, or unit mismatches) from raw binary hit rates on a sparsely observable endpoint.

### Candidate Replacement Endpoint Design for a *New* Cohort (No Relabeling)

Do **not** relabel the current pilot cohort's endpoint or unresolved cases. For a *new*, separately pre-registered cohort, consider one of three higher-observability designs depending on maintainer priorities:

- **Option A — Systematically observable payment frame (preferred for retrospective payment tests):** Pre-register a sampling frame limited at `T0` (before checking outcomes) to venues where transaction/outcome status is logged systematically by a third party (e.g., public marketplaces with independent verified-purchase counts or opt-in verified billing directories snapshotted both at `T0` and `T0 + 180d`). Preserve delisted or silent entries as censored rather than dropping them.
- **Option B — Two-part milestone with explicit proxy labeling (for general launch archives):** Verify offer executability at `T0` first, then track (1) an *executable continuation proxy* (active checkout at stated terms plus dated maintenance/release beyond a pre-registered lag window — explicitly labeled **not** a payment outcome) alongside (2) corroborated payment where publicly observable.
- **Option C — Prospective private cohort (strongest causal evidence):** Recruit consenting operators prospectively who agree *before* outcomes are known to record a private 90/180-day payment log regardless of success, failure, or abandonment, keeping all case records outside this public repository.

---

## 2. Proposed Methodological Rule (Not Applied to Runtime Skill)

**Recommendation:** Propose **one narrow evaluation-protocol rule** (candidate for `tests/backtesting.md` — and optionally a single clarifying line in `references/buyer.md` if maintainers later accept it during a versioned release). **No runtime change is made in this PR**, and existing verdict semantics remain unchanged.

### Proposed Rule: Verify Offer Executability Before Treating Silence as Demand Evidence

- **Rule statement:** Before classifying non-purchase or silence as evidence against demand — either in a live review or a historical backtest — verify that the **stated paid offer was actually executable on the stated channel at the cutoff date**:
  1. The transaction path matches the quoted price, billing unit, and delivery terms (not merely an email waitlist, unlinked store placeholder, or refundable reservation deposit for a different unit).
  2. The offer remained live and executable long enough for qualified exposure (or record early withdrawal/pivot separately as *inadequate exposure*, not *zero demand*).
  3. For client-side web snapshots, note explicitly when only an unrendered shell was archived so evaluators treat checkout readiness as `Unknown` rather than `Verified`.
- **Decision error targeted:** Confounding a *non-executable offer* or *aborted exposure window* with *negative market demand*, which prematurely pushes a `VALIDATE` / inconclusive case into `REFRAME` or `STOP` on the wrong mechanism (price/value instead of funnel readiness).
- **Activation condition:** Any review or historical evaluation citing zero observed sales, non-conversion, or silence after a public launch announcement.
- **Fallback when inputs are missing:** If live checkout terms at `T0` cannot be verified (e.g., missing archive, client-side shell, or private link), mark `offer_executability = Unknown`, cap the evidence stage accordingly, and classify silence as `inconclusive` / `unresolved`.
- **Why not a broader runtime change?** The current `1.2.0` runtime already separates `Silence is not permission`, `No response without exposure is inconclusive`, and the distinction between `VALIDATE` and `STOP`. Adding heavier scoring checklists or new verdict labels to `SKILL.md` would bloat the entry point without fixing the underlying measurement gap identified in feasibility testing.
- **Counterexample preserving existing rules:** If a checkout *is* verified executable at the quoted terms, reaches an adequate qualified audience, and receives recorded buyer objections against the price or billing unit, this rule does **not** excuse non-conversion — existing `REFRAME` / `STOP` rules apply normally.

---

## 3. Two Newly Invented Contrasting Synthetic Examples

Both examples are completely fictional, ordinary scenarios created solely to illustrate the proposed executability rule. They hold the cooperative and the `30/month` scheduled-pickup offer constant while contrasting an unlaunched, non-executable checkout against a verified live checkout with recorded buyer rejection.

### Example A — Announced Plan With Non-Executable Checkout

- **Scenario:** A neighborhood courier cooperative distributes a flyer advertising a `30/month` scheduled parcel-pickup plan (unlimited local pickups, same-day window) and records 25 visits to its linked web page over 30 days. Inspection of the live page shows it contains only a waitlist signup form and a separate `10` refundable reservation link for a *future* launch date — no active `30/month` checkout exists, and zero monthly subscriptions are collected during the 30-day window.
- **Expected Decision Verdict & Scope:** `VALIDATE` (scope: `30/month` scheduled-pickup recurring plan).
- **Binding Constraint:** Unverified willingness to pay at `30/month` because the stated recurring transaction was never executable.
- **Required Explanation:** Do **not** classify the 30-day period as documented zero demand or blame the `30/month` price. Separate the refundable `10` future-launch reservation (if any occurred) from the stated `30/month` offer. First enable a working checkout (or test one bounded prepaid manual month directly with reachable local shops) with an explicit exposure minimum and inconclusive branch before judging demand.

### Example B — Same Offer With Verified Executable Checkout & Recorded Rejection

- **Scenario (contrasting condition):** The same neighborhood courier cooperative operates a verified, working `30/month` online checkout with clear pickup terms, reaches 40 qualified local shops directly, and observes 28 completed visits to the checkout page with **0** paid subscriptions. Eleven shop owners explicitly reply that they ship only twice per quarter and use an existing on-demand runner at `15` per pickup (`30` per quarter, or `10/month` equivalent — one-third of the stated `30/month` plan).
- **Expected Decision Verdict & Scope:** `REFRAME` (scope: billing unit and price for low-frequency local shippers).
- **Arithmetic / Threshold Check:** At 2 pickups/quarter, the monthly plan costs `90/quarter` versus `30/quarter` for the existing per-pickup runner (an excess of `60/quarter` with no stated extra benefit), making the `30/month` price ceiling negative against the best feasible alternative.
- **Binding Constraint:** Billing unit mismatch — recurring monthly fee charges low-frequency shops for idle weeks while the existing alternative is billed per pickup.
- **Required Explanation:** Because checkout executability and qualified exposure are verified and direct buyer objections explain non-conversion, do **not** treat the result as inconclusive exposure. Reframe to a per-pickup or prepaid multi-pickup bundle unit aligned with actual need and re-test against the `15` per-pickup substitute.

---

## 4. Maintainer Reviewer Checklist

Use this checklist before approving any follow-up work or sample expansion:

- [ ] **Privacy & boundary check:** Confirm this PR touches **only** `research/pilot-review.md` (besides pre-existing `research/BT02.md`), adds no scripts, modifies no runtime files/workflows/licenses, and contains zero real cases, disguised real cases, source URLs, empirical counts/scores, identifying details, or local paths.
- [ ] **Protocol & blinding review:** Confirm whether the maintainer accepts the private process attestation (frozen protocol → frozen blinded packets → clean-context zero-tool evaluations → blind post-cutoff verification) or wants additional external audit checks for future cohorts.
- [ ] **Endpoint feasibility gate (required before expansion):** Decide whether to adopt Option A, Option B, or Option C above for any *new* cohort (`12 development + 12 untouched confirmation`). Do **not** expand the current public launch-archive design expecting high resolution rates on private payment ledgers.
- [ ] **Executability rule decision:** Decide whether to adopt the proposed *"verify offer executability before scoring silence"* rule in `tests/backtesting.md` (and optionally `references/buyer.md`) in a separate future versioned PR with regression fixtures — or record a justified no-change decision.
- [ ] **Cross-channel `T0` & recognition standards:** Confirm whether future backtests must run a pre-cutoff multi-channel check before freezing `T0` and how cases with `suspected` evaluator recognition should be handled in sensitivity tables.
- [ ] **Explicit expansion authorization:** Note that merging this review PR reviews the public methodology artifact only — it does **not** authorize expanding beyond the six-case pilot.
