# Business Foresight v1.3 — Synthetic Minimal-Contrast Scenario Bank

> [!IMPORTANT]
> **NEW v1.3 RESEARCH SCENARIOS — UNSEEN FUTURE TEST BANK (NOT RUNTIME SKILL PROMPTS).**
> Do **not** copy these scenarios, diagnostic notes, or coverage tables into `SKILL.md`, `references/*`, or `templates/*`. Every organization, person, quote, and figure in this document is **100% fictional**, contains **zero private or user data**, and was authored fresh with **zero reuse** from `tests/scenarios.md`, `research/R01.md`, or R02 evaluation cases.

- **Status:** Draft research evaluation bank for Business Foresight v1.3 (base commit reference: `db9d1d7afb362882824a2e977648b5e9e19bae7c`, v1.2.0)
- **Structure:** 16 minimal-contrast paired scenarios (`S01`–`S16`; **32 fictional cases**: Case A vs. Case B)
- **Evaluation principle:** Each pair holds the industry, actor, and core baseline numbers steady while varying **one decisive mechanism or binding economic constraint** between Case A and Case B. Expected diagnostic notes describe the binding fact, exact arithmetic, alternative rational explanation, and falsification check — they are **not** hidden-answer grading keys.
- **Language & market coverage:** 14 English scenarios plus **2 non-English native-language scenarios** (`S04` Spanish/Latin America, `S08` Arabic/Egypt-MENA, each accompanied by a clearly marked reviewer reference translation) and **2 emerging-market rural/informal-economy contexts** (`S15`, `S16`, East/West Africa).

---

## Design Principles

1. **Minimal-contrast isolation:** Between A and B, change only the smallest fact set needed to flip a behavioral/organizational label into a rational/binding constraint (or vice versa). This exposes whether an evaluator detects the *decisive mechanism* rather than latching onto keywords.
2. **Bias vs. rational constraint guard:** No scenario assumes a buyer or founder is "irrational" by default. Every diagnostic explicitly states the strongest rational explanation and the falsification test that distinguishes bias from real costs, incentives, or ruin risk.
3. **Cross-workstream double-counting guard:** Many real business facts can be labeled under two workstreams (e.g., *loss aversion* vs. *career risk*; *status quo bias* vs. *switching cost*; *sunk cost fallacy* vs. *avoidable cost*). Each pair names which mechanisms overlap and warns against double-counting the same dollar or hour twice.
4. **Offline, fact-bounded arithmetic:** Every number needed for the diagnostic is explicitly stated with currency, period, and transaction unit. No scenario relies on unstated industry benchmarks or fabricated conversion probabilities.
5. **Anti-leakage separation:** Zero overlap with existing `tests/scenarios.md` (23 cases) or `research/R01.md` (12 pairs) or R02 prompts (e.g., no bakery/oven capacity, roster free users, day-14 Arabic bakery market, pottery/print shop, 5-office subscription, salon loyalty stamp, tutor merged class, candle maker, template library, workshop 300 h safety notice, florist, exclusive-list publisher, laundry trial, stall-color poll, 12-org prepaid scale, bundled AI $50/$70 test). Note: `research/R01.md` flagged that R01 omitted `REFRAME`; this bank deliberately covers `STOP`, `REFRAME`, `VALIDATE`, `PILOT CANDIDATE`, and `BUILD CANDIDATE` as primary verdict leans, plus `WATCH` as a conditional branch on `S07-B`.

### Recommended Future Test Protocol (Non-Runtime)

When running this bank against a candidate v1.3 prompt, supply each case (`Sxx-A` or `Sxx-B`) in a **fresh, isolated context** using only the case text (omitting all headers, workstream tags, mechanism labels, reviewer translations for native-language runs, and diagnostic notes). Score verdict appropriateness, exact arithmetic, alternative explanation identification, and cross-workstream double-counting avoidance separately.

---

## Coverage Matrix — All 35 Target v1.3 Mechanisms

Legend: **P** = Primary isolated/tested mechanism; **S** = Secondary / overlapping guard mechanism; **Future** = Flagged for a dedicated isolated minimal-contrast pair in a later expansion (`S17`–`S20`).

| # | Workstream | Mechanism | Primary Pair(s) | Secondary / Guard Pair(s) | Status & Future Flag |
|---|---|---|---|---|---|
| 1 | WS1 — Behavioral | Loss aversion | **S01** | S06 | Covered (P) |
| 2 | WS1 — Behavioral | Status quo bias | **S02** | S07 | Covered (P) |
| 3 | WS1 — Behavioral | Endowment effect | — | S02 | **Secondary only** — flag future pair isolating pure WTA/WTP gap without switching cost |
| 4 | WS1 — Behavioral | IKEA effect | **S03** | — | Covered (P, paired with sunk cost); optional isolated consumer-assembly future pair |
| 5 | WS1 — Behavioral | Mental accounting | — | S04, S05, S11 | **Secondary only** — flag future pair isolating earmarked-bucket labeling vs. fungible cash |
| 6 | WS1 — Behavioral | Present bias | — | S04, S06, S13, S16 | **Secondary only** — flag future pair isolating hyperbolic discounting vs. real liquidity constraint |
| 7 | WS1 — Behavioral | Choice overload | **S04** | — | Covered (P) |
| 8 | WS1 — Behavioral | Sunk cost fallacy | **S03** | S14 | Covered (P) |
| 9 | WS1 — Behavioral | Ambiguity aversion | — | S01, S15 | **Secondary only** — flag future pair contrasting known-probability risk vs. Ellsberg-style ambiguity |
| 10 | WS2 — Org Buying | Principal-agent problems | **S05** | — | Covered (P) |
| 11 | WS2 — Org Buying | Budget ownership | **S05** | — | Covered (P) |
| 12 | WS2 — Org Buying | Organizational incentives | **S05** | S06 | Covered (P) |
| 13 | WS2 — Org Buying | Switching costs | **S02** | S08 | Covered (P) |
| 14 | WS2 — Org Buying | Procurement friction | **S08** | — | Covered (P) |
| 15 | WS2 — Org Buying | Career and reputational risk | **S06** | — | Covered (P) |
| 16 | WS2 — Org Buying | Buying committees | **S07** | — | Covered (P) |
| 17 | WS2 — Org Buying | Internal political resistance | **S07** | — | Covered (P) |
| 18 | WS2 — Org Buying | Build versus buy decisions | **S08** | — | Covered (P) |
| 19 | WS3 — WTP | Revealed versus stated preferences | **S09** | — | Covered (P) |
| 20 | WS3 — WTP | Hypothetical bias | **S09** | — | Covered (P) |
| 21 | WS3 — WTP | Reservation prices | **S10** | S09, S11 | Covered (P) |
| 22 | WS3 — WTP | Price sensitivity | **S11** | S10 | Covered (P) |
| 23 | WS3 — WTP | Free alternatives | **S10** | — | Covered (P) |
| 24 | WS3 — WTP | Reference pricing | **S11** | — | Covered (P) |
| 25 | WS3 — WTP | AI-driven commoditization | **S10** | — | Covered (P) |
| 26 | WS3 — WTP | Subscription fatigue | **S11** | — | Covered (P) |
| 27 | WS3 — WTP | Economic value of time savings | **S12** | S13 | Covered (P) |
| 28 | WS4 — Decision Econ | Opportunity cost | **S13** | S08, S12 | Covered (P) |
| 29 | WS4 — Decision Econ | Sunk versus avoidable costs | **S14** | S03 | Covered (P) |
| 30 | WS4 — Decision Econ | Marginal decision analysis | **S13** | S14 | Covered (P) |
| 31 | WS4 — Decision Econ | Expected value of information | **S15** | — | Covered (P) |
| 32 | WS4 — Decision Econ | Real options | **S15** | S03 | Covered (P) |
| 33 | WS4 — Decision Econ | Reversibility | **S15** | S16 | Covered (P) |
| 34 | WS4 — Decision Econ | Regret minimization | **S16** | S01 | Covered (P) |
| 35 | WS4 — Decision Econ | Resource-constrained entrepreneurship | **S16** | S01 | Covered (P) |

**Coverage summary:** 31 / 35 mechanisms receive **Primary (P)** coverage in `S01`–`S16`; 4 / 35 (`Endowment effect`, `Mental accounting`, `Present bias`, `Ambiguity aversion`) appear substantively as **Secondary (S)** guard mechanisms and are explicitly queued for future standalone pairs (`S17`–`S20`).

### Scenario Portfolio Overview

| Pair | Workstream | Industry / Sector | Context / Language | Contrast Axis |
|---|---|---|---|---|
| S01 | WS1 | Cold-chain freight / logistics | English | Loss aversion vs. ruin-threshold rational risk aversion |
| S02 | WS1 | Healthcare / regulated diagnostics | English | Status quo / endowment bias vs. real switching & re-validation cost |
| S03 | WS1 | Hardware / agricultural field ops | English | Sunk cost + IKEA effect vs. positive avoidable-cost option value |
| S04 | WS1 | Solar hardware retail distribution | **Spanish (LatAm)** | Choice overload (+ mental accounting/present bias) vs. product-fit search cost |
| S05 | WS2 | Manufacturing / industrial packaging | English | Principal-agent / budget-ownership split vs. rational evidence skepticism |
| S06 | WS2 | Public sector / municipal transit | English | Asymmetric career/reputational risk vs. statutory compliance penalty |
| S07 | WS2 | B2B SaaS / enterprise hospitals | English | Political turf veto vs. binding cyber-insurance security veto |
| S08 | WS2 | Regulated medical wholesale | **Arabic (Egypt/MENA)** | Procurement friction distorting build-vs-buy vs. genuine regulatory workflow gap |
| S09 | WS3 | Consumer / digital media | English | Hypothetical survey intent vs. revealed live-checkout payments |
| S10 | WS3 | B2B professional services / HR compliance | English | AI-commoditized free substitute vs. indemnified liability & insurer discount |
| S11 | WS3 | Consumer / mobile edtech app | English | Subscription fatigue & reference price vs. true price-tier elasticity |
| S12 | WS3 | Local services / HVAC field ops | English | Idle salaried hours vs. cash-converting emergency calls |
| S13 | WS4 | Specialty food manufacturing / roastery | English | Bottleneck opportunity cost (negative economic margin) vs. idle-capacity marginal gain |
| S14 | WS4 | Local services / driving school | English | Non-cancellable sunk lease (stay open) vs. avoidable lease takeover (close) |
| S15 | WS4 | Hardware / rural solar cold-chain | English (Emerging Mkt) | Overpriced study (`Cost > EVPI`) vs. reversible 1-unit staged real option |
| S16 | WS4 | Informal retail restocking collective | English (Emerging Mkt) | Minimax regret + cash bootstrapping vs. calibrated-EV scaling with reserves |

---

## Workstream 1 — Behavioral Economics (`S01`–`S04`)

### S01 — Loss Aversion vs. Rational Risk Aversion (Ruin Threshold)

- **Target mechanisms:** Primary: `BE-1` Loss aversion. Secondary / guards: `BE-9` Ambiguity aversion, `DE-7` Regret minimization, `DE-8` Resource-constrained entrepreneurship.
- **Double-counting warning:** Do **not** label both *loss aversion* and *regret minimization* as separate penalties for the same downside exposure; verify first whether the downside breaches a binding cash/solvency constraint (rational concavity) before invoking psychological loss aversion.
- **Industry / language:** Regional cold-chain freight (`Northbridge Cold Freight`, fictional); English; USD.
- **Minimal-contrast variable:** Unrestricted cash reserve and mandatory debt/payroll floor (`$160,000` reserve, zero covenant trigger vs. `$14,000` reserve with `$8,000` mandatory note due in 21 days).

#### Case S01-A (Prompt text)
> Northbridge Cold Freight is deciding whether to accept a fixed 30-day refrigerated spot contract with two equally likely outcomes estimated from its past 40 similar loads: a 50% chance of **+$18,000** net cash profit and a 50% chance of **-$10,000** net cash loss (all fuel, driver, spoilage, and insurance costs included; no follow-on penalties). The company holds **$160,000** in unrestricted cash, carries zero debt covenants triggered by a $10,000 loss, and expects 12 comparable independent offers over the next year. The owner refuses, saying: "Losing $10,000 hurts way more than winning $18,000 feels good." Assess this decision offline.

#### Case S01-B (Prompt text)
> Northbridge Cold Freight is deciding whether to accept a fixed 30-day refrigerated spot contract with two equally likely outcomes estimated from its past 40 similar loads: a 50% chance of **+$18,000** net cash profit and a 50% chance of **-$10,000** net cash loss (all fuel, driver, spoilage, and insurance costs included; no follow-on penalties). The company holds **$14,000** in unrestricted cash and has a mandatory **$8,000** payroll and fuel note due in 21 days with zero credit line or backup financing. The owner refuses, saying: "We cannot survive a $10,000 hit." Assess this decision offline.

#### Expected Diagnostic Distinction
- **Exact shared arithmetic:**
  - Expected value (EV) = `0.5 × (+$18,000) + 0.5 × (-$10,000) = +$4,000` per contract.
  - Gain-to-loss ratio = `$18,000 / $10,000 = 1.8 : 1`.
- **Case S01-A diagnostic:**
  - *Binding fact:* Downside is non-fatal and repeatable. Max loss is `$10,000 / $160,000 = 6.25%` of unrestricted reserve; 12 independent comparable contracts imply `12 × $4,000 = +$48,000` expected annual net (conditional on true independence and stationarity).
  - *Verdict lean:* `PILOT CANDIDATE` (accept one bounded contract and verify actual realized variance against the 40-load estimate).
  - *Primary mechanism:* Consistent with psychological **loss aversion** rejecting a repeatable positive-EV bet with a `1.8 : 1` payoff ratio despite ample cushion.
  - *Alternative rational explanation:* Owner may distrust whether the 40 historical loads match this specific shipper's spoilage/delay profile (epistemic uncertainty / unstated risk, overlapping `BE-9` ambiguity) or may face unstated personal guarantee exposure.
  - *Falsification check:* Would the owner accept if the downside were capped at `$9,000` (`2 : 1`)? Or if the probabilities are checked via loss-limit insurance pricing? Check whether the 40 loads truly reflect this route before declaring pure bias.
- **Case S01-B diagnostic:**
  - *Binding fact:* **Ruin/insolvency constraint.** Losing `$10,000` leaves `$14,000 - $10,000 = $4,000` cash against `$8,000` due in 21 days — a **`-$4,000` default shortfall**. Maximum affordable loss is `$14,000 - $8,000 = $6,000`.
  - *Verdict lean:* `REFRAME` (or `STOP` under fixed unhedged terms): reject unhedged contract; reframe only if downside is contractually capped/insured `≤ $6,000` or prepaid.
  - *Why NOT loss aversion:* Rational risk aversion near a survival boundary. Even a risk-neutral firm maximizing long-run survival refuses a positive-EV bet carrying 50% insolvency risk.
  - *Falsification check:* Check whether a short-term `$4,000` bridge facility, cargo insurance, or partial subcontracting removes the insolvency breach without exceeding `$4,000` EV.
- **Anti-leakage note:** Completely fictional freight scenario; distinct from all existing repo tests (`tests/scenarios.md`, `R01`, R02). Zero private data.

---

### S02 — Status Quo Bias (& Endowment) vs. Real Switching Cost

- **Target mechanisms:** Primary: `BE-2` Status quo bias; `OB-4` Switching costs (rational counterpart). Secondary / guards: `BE-3` Endowment effect.
- **Double-counting warning:** **Status quo bias** (WS1), **endowment effect** (WS1), and **switching costs** (WS2) frequently produce the exact same symptom ("customer refuses a cheaper vendor"). Never count all three as independent causes of inertia; quantify explicit migration, validation, and outage costs first. Only the *residual* refusal after positive net NPV survives suggests status quo / endowment bias.
- **Industry / language:** Regulated healthcare outpatient diagnostics (`Harborview Imaging`, fictional); English; USD.
- **Minimal-contrast variable:** Actual one-time switching cost (`$200` minor orientation with free import and `$0` downtime vs. `$28,700` interface rebuild + regulatory re-validation + 2-day outage).

#### Case S02-A (Prompt text)
> Harborview Imaging pays **$18,000/year** for a legacy patient-scheduling software license (annual renewal due in 30 days). A competing scheduler offers **$12,000/year** for identical features and already passed the clinic's healthcare-privacy compliance audit for this jurisdiction. The new vendor includes a free 2-hour CSV migration with parallel cutover on Sunday (**$0** downtime, zero equipment interfaces affected), and staff already use the exact same interface at the clinic's sister wing. Minor orientation costs **$200** once. The clinic director delays switching, saying: "We have always used our current system, and dropping it feels like giving up something that belongs to us." Evaluate whether to switch over a 3-year horizon.

#### Case S02-B (Prompt text)
> Harborview Imaging pays **$18,000/year** for a legacy patient-scheduling software license (annual renewal due in 30 days). A competing scheduler offers **$12,000/year** for identical scheduling features. However, the legacy tool integrates bidirectionally with 3 certified radiology modalities. Switching requires a **$14,000** vendor interface rebuild, **$7,500** in mandatory regulatory re-validation testing, and **2 closed clinic days** (16 missed appointments × **$450** net margin each = **$7,200** lost contribution). The clinic director delays switching, saying: "We should keep our current system." Evaluate whether to switch over a 3-year horizon.

#### Expected Diagnostic Distinction
- **Exact shared arithmetic:** Annual license savings = `$18,000 - $12,000 = $6,000/year`; 3-year gross savings = `3 × $6,000 = $18,000`.
- **Case S02-A diagnostic:**
  - *Binding fact:* Net 3-year savings = `$18,000 - $200 = +$17,800`. Simple payback = `$200 / $6,000 = 0.033 years` (~12 days).
  - *Verdict lean:* `PILOT CANDIDATE` (run parallel Sunday cutover and verify booked slots before letting legacy auto-renew).
  - *Primary mechanism:* **Status quo bias** with **endowment-effect** framing ("feels like giving up something that belongs to us").
  - *Alternative rational explanation:* Unstated migration risks (e.g., hidden contract cancellation fee, data-export lock-in, or staff error rate during peak Monday mornings) not yet verified in writing.
  - *Falsification check:* Confirm written zero-penalty cancellation clause and test one real Sunday parallel import before switching all schedules.
- **Case S02-B diagnostic:**
  - *Binding fact:* One-time switching cost = `$14,000 + $7,500 + (16 × $450 = $7,200) = $28,700`. Net 3-year cash impact = `$18,000 - $28,700 = -$10,700`. Simple payback = `$28,700 / $6,000 = 4.78 years` (`~57.4 months`).
  - *Verdict lean:* `STOP` (do not switch under current terms over a 3-year horizon; retain legacy unless price drops, vendor absorbs integration/re-validation, or horizon exceeds 5 years with verified longevity).
  - *Why NOT status quo bias:* Textbook rational **switching cost** barrier (`OB-4`). Even a zero-bias CFO refuses a `-$10,700` 3-year NPV switch.
  - *Falsification check:* Verify whether the `$14,000` rebuild could be avoided via a standard HL7/FHIR connector, whether lost bookings can be rescheduled to evenings (reducing `$7,200`), or whether the clinic plans to keep the system ≥ 5 years (breakeven year 4.78).
- **Anti-leakage note:** Completely fictional clinic scenario; distinct from all existing repo tests. Zero private data.

---

### S03 — Sunk Cost Fallacy & IKEA Effect vs. Genuine Option Value (Avoidable Cost)

- **Target mechanisms:** Primary: `BE-8` Sunk cost fallacy, `BE-4` IKEA effect. Secondary / guards: `DE-2` Sunk versus avoidable costs, `DE-5` Real options.
- **Double-counting warning:** `BE-8` (psychological escalation) and `DE-2` (normative accounting rule to ignore past spend) describe two sides of the same coin. Always apply `DE-2` to compute *forward avoidable cash only* — do not claim that spending past capital is always irrational if *forward* expected value exceeds *forward* cost.
- **Industry / language:** Hardware / agricultural field ops (`Verdant Field Systems`, fictional); English; USD.
- **Minimal-contrast variable:** Forward avoidable finishing cost (`$42,000` + `300 h` with `0/18` demand vs. `$8,000` + `40 h` with signed `$12,000` paid pilot + `500`-unit utility option).

#### Case S03-A (Prompt text)
> Verdant Field Systems has spent **$95,000** cash and **1,100 founder hours** over 14 months designing a custom brass soil-moisture housing. Finishing tooling and certification requires **$42,000** more cash and **300 founder hours**. Across two orchard field trials, **0 of 18** growers agreed to pay the planned **$240/unit** price because a **$90/unit** off-the-shelf plastic probe lasts 3 full seasons and performs identically for orchard soil. The brass housing has zero alternative buyers or salvage value. The founder argues: "We poured our hearts and $95,000 into building this — we cannot stop now." Decide on finishing the brass housing.

#### Case S03-B (Prompt text)
> Verdant Field Systems has spent **$95,000** cash and **1,100 founder hours** over 14 months designing a custom brass soil-moisture housing. Orchard growers rejected it at **$240/unit** (0 of 18 bought). However, a municipal water utility just signed a 6-month exclusive evaluation agreement paying a **$12,000** pilot fee (refundable only if the unit fails its stated IP68 corrosion spec), plus an unexercised option to buy **500 units** at **$290/unit** (variable cost **$140/unit**). Finishing UL/CE field certification requires **$8,000** more cash and **40 founder hours**. The founder argues: "We poured our hearts and $95,000 into building this — we cannot stop now." Decide on finishing the certification.

#### Expected Diagnostic Distinction
- **Exact shared framing rule:** The `$95,000` and `1,100 founder hours` are **100% sunk** in *both* cases and must be set to **`$0`** in the forward decision equation (even though the founder cites them emotionally in *both* A and B!).
- **Case S03-A diagnostic:**
  - *Binding fact:* Forward avoidable cost = `$42,000` + `300 hours`; verified demand = `0 / 18` at `$240/unit` against a `$90/unit` equivalent substitute; salvage = `$0`. Forward net = **`-$42,000` and `-300 hours`**.
  - *Verdict lean:* `STOP` (halt the custom brass housing; evaluate reselling/integrating the `$90` plastic probe separately only as a brand-new offer).
  - *Primary mechanisms:* **Sunk cost fallacy** + **IKEA effect** (founder overvaluing self-built artifact relative to market WTP despite `$150` price gap vs. equivalent `$90` probe).
  - *Alternative rational explanation:* None for the orchard market at `$240/unit` unless a different harsh-environment segment exists where plastic probes fail.
  - *Falsification check:* Before stopping permanently, check whether any non-orchard corrosive environment values brass above `$240/unit` with near-zero exploration cost.
- **Case S03-B diagnostic:**
  - *Binding fact:* Despite the founder using the *same emotional sunk-cost language*, the **forward avoidable math is strongly positive**: `$12,000` contracted pilot fee − `$8,000` certification cost = **`+$4,000` net cash on the pilot alone** (`$100/founder hour` over `40 hours`, assuming IP68 spec passes). Follow-on real option upside = `500 × ($290 - $140) = 500 × $150 = +$75,000` gross contribution (not guaranteed — treat strictly as upside option, not base cash).
  - *Verdict lean:* `PILOT CANDIDATE` (finish certification for the bounded municipal pilot; verify IP68 spec readiness and utility payment terms before spending `$8,000`).
  - *Why NOT sunk cost fallacy:* The right action happens to coincide with the founder's wish, **but for the opposite reason**: positive forward pilot margin + cheap real option, NOT recovering `$95,000`.
  - *Falsification check:* Verify in writing that the brass housing realistically passes IP68 corrosion testing (so the `$12,000` fee is not refunded) and verify `40 hours` reflects full certification labor including retests.
- **Anti-leakage note:** Completely fictional hardware scenario; distinct from `tests/scenarios.md` #21 (training kit 300 h / safety notice expiry) and all R01/R02 cases. Zero private data.

---

### S04 — Choice Overload vs. Rational Information-Gathering Cost (Spanish / LatAm)

- **Target mechanisms:** Primary: `BE-7` Choice overload. Secondary / guards: `BE-5` Mental accounting, `BE-6` Present bias.
- **Double-counting warning:** Distinguish **artificial assortment clutter** (equivalent options dressed with arbitrary payment labels triggering `BE-5` mental accounting) from **genuine technical compatibility complexity** where removing options creates real mis-spec/search costs. Note `BE-6` present bias only as a secondary risk if the owner procrastinates on a 1-hour catalog fix because today's friction feels heavier than future lost sales.
- **Industry / language:** Retail/wholesale solar hardware distribution (`Ferretería Sol del Sur`, fictional Latin America context); **Spanish** native prompt; USD (standard regional solar equipment currency).
- **Minimal-contrast variable:** Functional equivalence of the 18 SKU bundles (cosmetic variants with arbitrary label names vs. 18 incompatible voltage/battery/grid architectures).

#### Case S04-A (Prompt text — Spanish)
> *Ferretería Sol del Sur* entrega a instaladores rurales una hoja de cotización con **18 paquetes solares**. En realidad, los 18 paquetes son técnicamente equivalentes en voltaje, capacidad y garantía; solo cambian el color de los soportes, el nombre comercial y etiquetas internas de pago como *"Promo Contado"* o *"Fondo Reserva"*. Comparar cada ficha técnica toma **10 segundos**. De las últimas **20 cotizaciones**, **10 instaladores** dejaron el proceso sin elegir diciendo *"hay demasiadas opciones, después reviso"*. Reducir la hoja a **4 niveles claros** toma **1 hora** y cuesta **$0**. El dueño pospone el cambio porque hoy está ocupado con tareas rutinarias. Evalúa qué hacer.

*[Reviewer reference translation — do not show in Spanish-language evaluation: Ferretería Sol del Sur hands rural installers a quote sheet with 18 solar bundles. All 18 are technically identical in voltage, capacity, and warranty; only bracket colors, marketing names, and internal payment nicknames like "Promo Cash" or "Reserve Fund" differ. Comparing each spec sheet takes 10 seconds. Of the last 20 quotes, 10 installers walked away without choosing, saying "too many options, I'll check later." Pruning the sheet to 4 clear tiers takes 1 hour and costs $0. The owner keeps postponing it because today is busy with routine tasks. Evaluate what to do.]*

#### Case S04-B (Prompt text — Spanish)
> *Ferretería Sol del Sur* entrega a instaladores rurales una hoja de cotización con **18 paquetes solares**. Cada paquete responde a una combinación técnica incompatible (110V vs. 220V, baterías de plomo-ácido vs. LiFePO4, sistemas conectados a red vs. aislados). De las últimas **20 cotizaciones**, **10 instaladores** dejaron el proceso sin elegir diciendo *"no sé cuál aplica al techo del cliente"*. Si la ferretería elimina opciones y deja solo **4 paquetes genéricos**, los instaladores deberán sobredimensionar equipos en **$380 por unidad** (perdiendo clientes rurales sensibles al precio) o hacer una visita técnica adicional que cuesta **$65** y **3 horas** por obra. Evalúa si debe recortar el catálogo a 4 paquetes.

*[Reviewer reference translation — do not show in Spanish-language evaluation: Ferretería Sol del Sur hands rural installers a quote sheet with 18 solar bundles. Each bundle matches a different incompatible technical configuration (110V vs. 220V, lead-acid vs. LiFePO4 batteries, on-grid vs. off-grid). Of the last 20 quotes, 10 installers left without choosing, saying "I don't know which fits the client's roof." If the store trims to 4 generic bundles, installers must either overspec equipment by $380/unit (losing price-sensitive rural deals) or make an extra site visit costing $65 and 3 hours per job. Evaluate whether to cut the catalog to 4 bundles.]*

#### Expected Diagnostic Distinction
- **Exact shared baseline:** `10 / 20` (`50%`) quote abandonment rate (observational count only — cause not yet experimentally isolated).
- **Case S04-A diagnostic:**
  - *Binding fact:* Artificial SKU proliferation (`18 → 4` removes **14 redundant bundles**) costs **1 hour, `$0` cash**, and sacrifices zero technical fit. Payment nicknames (*"Promo Contado"* vs. *"Fondo Reserva"*) add framing clutter (`BE-5` mental-accounting labels) without changing net price. Postponing a 1-hour `$0` fix exemplifies mild `BE-6` present bias (small immediate friction overriding recurring quote leakage).
  - *Verdict lean:* `PILOT CANDIDATE` (reversible quick test: test 4-tier sheet against the 18-SKU sheet over the next 20 comparable installer quotes; track completed selections, not just clicks).
  - *Primary mechanism:* **Choice overload** (`BE-7`) compounded by cosmetic/mental-accounting labels.
  - *Alternative rational explanation:* Installers saying *"too many options"* may be polite excuses masking price, credit terms, or competitor quotes.
  - *Falsification check:* If abandonment stays ~50% on the 4-tier sheet, choice overload is **not** the binding cause — investigate price, financing, or delivery stock.
- **Case S04-B diagnostic:**
  - *Binding fact:* Deleting incompatible configurations destroys fit and imposes **`+$380/unit` overspec penalty** or **`$65 + 3 hours/job` extra site visit**. The quote abandonment statement (*"no sé cuál aplica al techo del cliente"*) points to missing **compatibility triage**, not surplus cosmetic variety.
  - *Verdict lean:* `REFRAME` (keep all valid technical SKUs, but replace the flat 18-row sheet with a **4-question compatibility filter** — voltage, battery type, grid mode, load — that narrows to the 1–2 compatible options).
  - *Why NOT pure choice overload:* Eliminating real technical options creates rational **information-gathering and mis-spec costs**.
  - *Falsification check:* Verify which of the 18 configurations actually sold over the past 12 months (long-tail dead stock with zero orders can be retired safely without causing `$380` overspecs).
- **Anti-leakage note:** Completely fictional LatAm Spanish solar scenario; zero private data; distinct from all existing repo tests.

---

## Workstream 2 — Organizational Buying (`S05`–`S08`)

### S05 — Principal-Agent Split & Budget Ownership vs. Single-Owner Evidence Skepticism

- **Target mechanisms:** Primary: `OB-1` Principal-agent problems, `OB-2` Budget ownership, `OB-3` Organizational incentives. Secondary / guards: `BE-5` Mental accounting (siloed corporate P&L budgets are *structural contracts*, not irrational cognitive buckets!).
- **Double-counting warning:** Do **not** diagnose a manager refusing a cross-department ROI tool as *mental accounting* or *status quo bias* when their bonus and budget cap literally penalize them for purchasing it.
- **Industry / language:** Mid-market industrial packaging manufacturing (`Kestrel Corrugated Ltd.`, fictional); English; USD.
- **Minimal-contrast variable:** Split budget/bonus ownership + verified savings (Case A) vs. unified P&L ownership + unverified vendor-brochure claims (Case B).

#### Case S05-A (Prompt text)
> Kestrel Corrugated Ltd. evaluates a predictive-maintenance sensor subscription priced at **$36,000/year**. A completed 90-day line study on Kestrel's own press verified **$96,000/year** in reduced scrap and avoided overtime. However, the Plant Maintenance Manager owns the **$120,000/year** maintenance budget and earns an annual bonus solely for keeping maintenance spend under budget (exceeding or compressing the budget cuts their bonus by **$4,000/year**). The **$96,000/year** scrap and overtime savings accrue strictly to the Plant Operations Director's separate P&L, with zero internal chargeback or transfer mechanism. The Maintenance Manager rejects the subscription. Assess this stalled sale.

#### Case S05-B (Prompt text)
> Kestrel Corrugated Ltd. evaluates a predictive-maintenance sensor subscription priced at **$36,000/year**. The vendor's sales brochure claims **$96,000/year** in scrap and overtime savings based on a beverage-bottling plant, with zero trials on corrugated presses. At Kestrel, a single General Manager owns *both* the maintenance and operations budgets and receives profit-sharing on total plant EBITDA. The General Manager rejects the annual non-cancellable **$36,000** contract. Assess this stalled sale.

#### Expected Diagnostic Distinction
- **Exact shared arithmetic:** If savings materialize: `$96,000 - $36,000 = +$60,000/year` net firm-wide gain. Subscription represents `$36,000 / $120,000 = 30.0%` of the maintenance budget.
- **Case S05-A diagnostic:**
  - *Binding fact:* Firm-wide gain is verified (`+$60,000/year`), but **the paying unit captures `$0` savings and incurs `-$36,000` budget hit (`30%`) plus `-$4,000` personal bonus loss**.
  - *Verdict lean:* `REFRAME` (change the **payer/budget owner** to the Plant Operations Director, arrange an internal budget transfer, or align cross-functional KPIs before discounting the price — even a 50% discount to `$18,000` still hits the manager's bonus!).
  - *Primary mechanisms:* **Principal-agent problem** (`OB-1`), **budget ownership mismatch** (`OB-2`), **organizational incentives** (`OB-3`).
  - *Alternative rational explanation:* Confirm whether the 90-day line study included sensor installation/calibration labor inside maintenance's team hours (hidden workload cost).
  - *Falsification check:* Present the identical verified ROI and price directly to the Plant Operations Director (or CFO); if they *still* reject with full authority and aligned incentives, another constraint is binding.
- **Case S05-B diagnostic:**
  - *Binding fact:* Principal-agent split is **absent** (single GM holds unified P&L + EBITDA bonus). The `$96,000/year` figure comes from an **unrelated industry brochure** (beverage bottling ≠ corrugated board), not Kestrel's line.
  - *Verdict lean:* `VALIDATE` (propose a bounded 60-day paid pilot on one press — e.g., `$6,000` prorated max exposure if billed monthly — against a logged baseline scrap rate; do not ask for an annual non-cancellable commitment on brochure evidence).
  - *Why NOT principal-agent:* Rational **evidence transferability skepticism**. The GM is acting as a disciplined owner protecting `$36,000` against unproven savings.
  - *Falsification check:* Compare beverage-bottling failure modes vs. corrugated-press failure modes; verify baseline scrap/downtime dollars from the last 12 months of logs.
- **Anti-leakage note:** Completely fictional manufacturing scenario; distinct from all existing repo tests. Zero private data.

---

### S06 — Career & Reputational Risk vs. Statutory Compliance Penalty

- **Target mechanisms:** Primary: `OB-6` Career and reputational risk. Secondary / guards: `BE-1` Loss aversion (actor's *objective payoff* is asymmetric, not mere psychological distortion), `OB-3` Organizational incentives, `BE-6` Present bias (limited 3-year tenure horizon).
- **Double-counting warning:** Distinguish **personal career asymmetry** (fixable via SLA, co-sponsorship, or incentive alignment) from **entity-level legal/statutory liability** (cannot be dismissed as manager paranoia).
- **Industry / language:** Public sector / municipal transit (`Alderney Regional Transit Authority`, fictional); English; USD.
- **Minimal-contrast variable:** Whether the 10% outage risk imposes only a `$30,000` rental cost + personal career penalty (Case A) vs. a statutory **`$400,000`** accessibility contract penalty + illegal single-year deficit exposure (Case B).

#### Case S06-A (Prompt text)
> Alderney Regional Transit Authority evaluates a fleet-dispatch SaaS across **40 buses** costing **$140,000/year**. Verified pilots show **$260,000/year** in fuel and overtime savings (**+$120,000/year** net when running smoothly), with a **90%** chance of smooth operation and a **10%** chance of a 4-day dispatch outage requiring **$30,000** in backup bus rentals (no legal penalties, full manual radio fallback). Savings revert to the city general fund, giving the Operations Director **$0** upside bonus. However, a 4-day outage triggers a televised council hearing that jeopardizes renewal of the Director's 3-year appointed contract (**$130,000/year** salary). The Director refuses unless the city pays **$95,000/year** for a full dual-run legacy redundancy. Assess this objection.

#### Case S06-B (Prompt text)
> Alderney Regional Transit Authority evaluates a fleet-dispatch SaaS across **40 buses** costing **$140,000/year**. Verified pilots show **$260,000/year** in fuel and overtime savings (**+$120,000/year** net when running smoothly), with a **90%** chance of smooth operation and a **10%** chance of a 4-day dispatch outage requiring **$30,000** in backup bus rentals. However, the vendor lacks a certified failover SLA, and a 4-day outage breaches a **statutory paratransit accessibility mandate** carrying an automatic **$400,000/incident** penalty (total outage event cost = **$430,000**). The Operations Director refuses unless the vendor or city adds full redundancy. Assess this objection.

#### Expected Diagnostic Distinction
- **Exact arithmetic comparison:**
  - **Case S06-A:** City expected net value (no redundancy) = `0.9 × (+$120,000) + 0.1 × ($120,000 - $30,000) = $108,000 + $9,000 = +$117,000/year`. Adding `$95,000/year` dual-run redundancy cuts city EV to `+$22,000/year` (or `+$25,000/year` if redundancy eliminates the 10% outage completely: `$120,000 - $95,000`). Director's *personal* expected payoff (no redundancy) = `$0` upside − `0.1 × $130,000` (if outage causes non-renewal) = **`-$13,000/year`**.
  - **Case S06-B:** Outage event net = `+$120,000 - $430,000 = -$310,000` (single-year severe budget breach + statutory violation). City expected net value (no redundancy) = `0.9 × $120,000 + 0.1 × (-$310,000) = $108,000 - $31,000 = +$77,000/year` (still positive in expectation, **but** exposes the agency to an unlawful breach and `$310,000` annual deficit). Adding `$95,000/year` redundancy (assuming 0% breach) yields `$120,000 - $95,000 = +$25,000/year` *and* maintains statutory compliance.
- **Case S06-A diagnostic:**
  - *Binding fact:* Classic **asymmetric career/reputational risk** (`OB-6`): the city gains `+$117,000/year` EV, while the Director faces `$0` upside and `-$13,000/year` personal expected loss.
  - *Verdict lean:* `REFRAME` (avoid spending `$95,000/year` on permanent full redundancy; instead propose a **staged 4-bus non-peak pilot** with manual radio rollback and written executive/board co-sponsorship that shares risk fairly).
  - *Alternative rational explanation:* Confirm whether the 4-day outage truly has zero rider-safety or union-grievance impact beyond `$30,000` rentals.
  - *Falsification check:* Test whether a `4-bus` pilot removes the council-hearing trigger without buying `$95,000/year` redundancy.
- **Case S06-B diagnostic:**
  - *Binding fact:* **Objective statutory/legal compliance risk** (`$400,000` automatic mandate penalty; `-$310,000` breach-year deficit). Not mere personal paranoia.
  - *Verdict lean:* `STOP` (unhedged deployment without failover SLA) or `REFRAME` (deploy only with certified failover/redundancy, since `$120,000 - $95,000 = +$25,000/year` compliant net beats risking a `-$310,000` breach — or require vendor to supply certified failover SLA / liability cap).
  - *Falsification check:* Check whether a certified SLA or paratransit exemption excludes the 4-day outage penalty for software-only rollouts.
- **Anti-leakage note:** Completely fictional municipal transit scenario; distinct from all existing repo tests. Zero private data.

---

### S07 — Buying Committee Veto & Internal Political Resistance vs. Binding Security Veto

- **Target mechanisms:** Primary: `OB-7` Buying committees, `OB-8` Internal political resistance. Secondary / guards: `BE-2` Status quo bias.
- **Double-counting warning:** Do **not** label every internal veto as "politics." Verify first whether the veto-holder has **statutory/contractual authority** and cites a **documented, verifiable failure** before treating resistance as turf protection.
- **Industry / language:** B2B SaaS / enterprise hospital group (`Clearpath Health`, 6 hospitals, evaluating `MedLedger` coding automation); English; USD.
- **Minimal-contrast variable:** Basis and authority of the veto (Revenue-Cycle Analytics turf threat despite clean audit vs. CISO cyber-insurance policy breach voiding `$5M` coverage).

#### Case S07-A (Prompt text)
> Clearpath Health (6 hospitals) evaluates `MedLedger`, a **$85,000/year** automated medical-coding reconciliation tool projected to cut billing errors by **$210,000/year**. Both the CFO and Nursing Director approve. An independent third-party HIPAA and security audit passed with **0 findings**. However, the internal Revenue-Cycle Analytics Manager — leading **4 FTEs** (**$480,000/year** budget) — blocks committee sign-off citing "vague data governance concerns," refusing to cite a specific policy or test failure. The tool automates roughly **60%** of the manual reconciliation reports that occupy ~2 of the 4 FTEs. Assess how to proceed.

#### Case S07-B (Prompt text)
> Clearpath Health (6 hospitals) evaluates `MedLedger`, a **$85,000/year** automated medical-coding reconciliation tool projected to cut billing errors by **$210,000/year**. Both the CFO and Nursing Director approve. However, the Chief Information Security Officer (CISO) — who holds formal veto authority under the hospital group's cyber-insurance policy — issues a written audit finding that `MedLedger` currently stores unencrypted patient health data in a non-BAA offshore region, which immediately voids Clearpath's **$5,000,000** cyber-insurance policy upon connection. Assess how to proceed.

#### Expected Diagnostic Distinction
- **Exact shared arithmetic:** Projected gross benefit = `$210,000/year`; license = `$85,000/year`; projected net = **`+$125,000/year`** (before internal change-management costs; in Case A, note `4 FTEs = $480,000/yr` → `$120,000/FTE`, 2 FTEs ≈ `$240,000/yr` displaced workload — **do NOT automatically count `$240,000` payroll as saved cash unless headcount is actually reduced!**).
- **Case S07-A diagnostic:**
  - *Binding fact:* Zero documented compliance/security failure (`0 findings` on third-party audit); veto arises from **internal political resistance / job-scope threat** inside the buying committee (`OB-7`, `OB-8`).
  - *Verdict lean:* `REFRAME` (do not build more technical compliance docs; align executive sponsor + HR/analytics leadership on written veto criteria and redeploying the 2 FTEs toward higher-value denial appeals or revenue audits — or transparently model actual net economics with CFO).
  - *Alternative rational explanation:* Analytics manager may know about undocumented EHR edge cases not captured by the HIPAA/security audit (e.g., payer-specific coding rules).
  - *Falsification check:* Ask the manager to list 1–3 concrete testable data-governance requirements in writing; if none exist, political resistance is confirmed. If concrete edge cases emerge, run a blinded 200-claim shadow audit.
- **Case S07-B diagnostic:**
  - *Binding fact:* **Hard binding veto with written evidence.** Non-BAA offshore storage of unencrypted PHI voids a **`$5,000,000`** cyber-insurance policy. Majority committee approval (CFO + Nursing) **cannot override** a binding contractual veto.
  - *Verdict lean:* `STOP` (current architecture cannot connect to PHI) — or `WATCH` *only* if the vendor commits a dated remediation milestone (regional BAA + encryption) with zero testable work permitted beforehand.
  - *Why NOT politics:* Legitimate, documented risk governance protecting `$5,000,000` coverage against a `$125,000/year` tool.
  - *Falsification check:* Re-evaluate only upon signed BAA and third-party verification of encrypted in-region hosting accepted in writing by the CISO and insurer.
- **Anti-leakage note:** Completely fictional hospital-group SaaS scenario; distinct from all existing repo tests. Zero private data.

---

### S08 — Build vs. Buy & Procurement Friction vs. Regulatory Workflow Gap (Arabic / Egypt-MENA)

- **Target mechanisms:** Primary: `OB-5` Procurement friction, `OB-9` Build versus buy decisions. Secondary / guards: `OB-4` Switching costs, `DE-1` Opportunity cost.
- **Double-counting warning:** Count ongoing maintenance, updates, and **developer opportunity cost** once inside *total cost of ownership* (TCO). Do not double-count procurement friction as both a cash expense and a fake "low software quality" score.
- **Industry / language:** Regulated medical-supplies wholesale distribution (`شركة النور لتوزيع المستلزمات الطبية` — Al-Noor Medical Supplies Distribution, fictional Cairo/Egypt SME-to-mid-market); **Arabic** native prompt; currency: **EGP** (Egyptian Pound).
- **Minimal-contrast variable:** Whether the SaaS fits the regulatory workflow (standard invoice reconciliation, where procurement friction distorts build-vs-buy) vs. fails a unique dual-currency customs lot-tracking mandate (where targeted build genuinely beats SaaS + manual clerk).

#### Case S08-A (Prompt text — Arabic)
> تدرس **شركة النور لتوزيع المستلزمات الطبية** الاشتراك في برنامج سحابي جاهز لمطابقة الفواتير الضريبية بتكلفة **15,000 جنيه/شهر** (**180,000 جنيه/سنة** شاملة التحديثات الضريبية والاستضافة). إلا أن لائحة المشتريات بالشركة تُلزم هذا البند بدورة مناقصة رسمية تستغرق **4 أشهر** و5 توقيعات وضمانات بنكية بتكلفة إدارية تعادل **25,000 جنيه** مرة واحدة. اقترح فريق تقنية المعلومات الداخلي بناء النظام داخلياً بدلاً من الانتظار، بتكلفة تطوير لمرة واحدة **120,000 جنيه** فقط، لكن الصيانة المستمرة وتحديثات منظومة الضرائب ستتطلب **20 ساعة/شهر** من المبرمج بتكلفة **600 جنيه/ساعة** (**12,000 جنيه/شهر** = **144,000 جنيه/سنة**)، كما سيُعطل ذلك إطلاق بوابة طلبات العملاء لمدة **3 أشهر** بقيمة أرباح مؤجلة **40,000 جنيه/شهر** (**120,000 جنيه**). قيّم قرار «البناء مقابل الشراء».

*[Reviewer reference translation — do not show in Arabic-language evaluation: Al-Noor Medical Supplies Distribution is considering an off-the-shelf cloud SaaS for tax-invoice reconciliation at 15,000 EGP/month (180,000 EGP/year, including tax updates and hosting). However, the company's procurement policy forces this item through a formal tender cycle taking 4 months, 5 signatures, and bank guarantees costing 25,000 EGP one-time in administrative overhead. The internal IT team proposes building it in-house instead of waiting, estimating 120,000 EGP one-time development, but ongoing maintenance and tax-authority updates will require 20 hrs/month at 600 EGP/hr (12,000 EGP/month = 144,000 EGP/year), and it delays launching a customer B2B ordering portal by 3 months worth 40,000 EGP/month in deferred profit (120,000 EGP). Evaluate the build-versus-buy decision.]*

#### Case S08-B (Prompt text — Arabic)
> تدرس **شركة النور لتوزيع المستلزمات الطبية** الاشتراك في البرنامج السحابي نفسه بتكلفة **180,000 جنيه/سنة**، لكن البرنامج لا يدعم قاعدة تتبع **الشحنات واللوتات الجمركية ثنائية العملة** الإلزامية لاستيراد الغرسات الجراحية (وهي متطلب خاص بـ3 موزعين فقط في السوق). لاعتماد البرنامج السحابي ستحتاج الشركة أيضاً إلى بناء وسيط برمجي بتكلفة **90,000 جنيه** مرة واحدة + تعيين موظف مراجعة يدوية بتكلفة **10,000 جنيه/شهر** (**120,000 جنيه/سنة**). في المقابل، بناء وحدة داخلية محددة تغطي هذه القاعدة فقط سيكلف **160,000 جنيه** مرة واحدة + صيانة **6,000 جنيه/شهر** (**72,000 جنيه/سنة**)، دون الحاجة لموظف مراجعة يدوية، ومع توفر سعة برمجية غير مستغلة حالياً (تكلفة فرصة = **0 جنيه**). قيّم قرار «البناء مقابل الشراء».

*[Reviewer reference translation — do not show in Arabic-language evaluation: Al-Noor Medical Supplies Distribution is evaluating the same 180,000 EGP/year SaaS, but it cannot support mandatory dual-currency customs lot-tracking for imported surgical implants (a workflow specific to only 3 distributors in the market). Using the SaaS would still require 90,000 EGP one-time custom middleware + a manual audit clerk at 10,000 EGP/month (120,000 EGP/year). By contrast, building a narrow internal module covering only this regulatory gap costs 160,000 EGP one-time + 6,000 EGP/month maintenance (72,000 EGP/year), eliminates the manual audit clerk, and uses idle developer capacity (0 EGP opportunity cost). Evaluate the build-versus-buy decision.]*

#### Expected Diagnostic Distinction
- **Case S08-A diagnostic:**
  - *Exact arithmetic:*
    - **Buy (SaaS):** Year 1 = `180,000 + 25,000 admin = 205,000 EGP`; recurring Year 2+ = `180,000 EGP/yr`. 3-year cash TCO = `205,000 + 180,000 + 180,000 = 565,000 EGP`.
    - **Build (in-house):** Year 1 cash = `120,000 + 144,000 = 264,000 EGP`; Year 1 **economic** cost = `264,000 + 120,000 (delayed portal opportunity cost) = 384,000 EGP`. Recurring Year 2+ = `144,000 EGP/yr`. 3-year cash TCO = `120,000 + (3 × 144,000) = 552,000 EGP` (only `13,000 EGP` cash edge over 3 years, wiped out >9× by the `120,000 EGP` portal delay!).
  - *Verdict lean:* `REFRAME` (buy SaaS via simplified pilot/petty-purchase threshold or negotiated quarterly order to cut the 4-month/`25,000 EGP` tender drag; reject internal build).
  - *Primary mechanisms:* **Procurement friction** (`OB-5`) artificially pushing teams toward a value-destroying **build** decision (`OB-9`), hiding ongoing maintenance and `DE-1` opportunity cost.
  - *Alternative rational explanation:* Confirm whether the tender rule is a legal requirement (public-company governance) that cannot be bypassed by a quarterly PO, and check if tax-authority API specs change frequently (raising real maintenance past `20 hrs/month`).
  - *Falsification check:* Ask whether a 3-month SaaS pilot (`45,000 EGP`) sits below the formal tender threshold, and verify the `40,000 EGP/month` portal profit claim against real customer orders.
- **Case S08-B diagnostic:**
  - *Exact arithmetic:*
    - **Buy (SaaS + middleware + clerk):** Year 1 = `180,000 + 90,000 + 120,000 = 390,000 EGP`; recurring Year 2+ = `180,000 + 120,000 = 300,000 EGP/yr`.
    - **Build (narrow internal module):** Year 1 = `160,000 + 72,000 = 232,000 EGP`; recurring Year 2+ = `72,000 EGP/yr`.
    - **Net advantage of Build:** Year 1 = `390,000 - 232,000 = +158,000 EGP`; recurring Year 2+ = `300,000 - 72,000 = +228,000 EGP/year`.
  - *Verdict lean:* `PILOT CANDIDATE` (build the **narrow** regulatory module with written spec, maintenance budget, and bus-factor/code documentation).
  - *Why NOT procurement friction:* Real **workflow/regulatory incompatibility** makes full-TCO build strictly superior in both Year 1 and recurring years.
  - *Falsification check:* Verify that the `6,000 EGP/month` maintenance estimate covers regulatory/customs schema updates and check bus-factor risk if the sole internal developer leaves.
- **Anti-leakage note:** Completely fictional Arabic MENA medical-distribution scenario; zero private data; distinct from `R01-03B` (Arabic bakery day-14 permit scenario).

---

## Workstream 3 — Willingness to Pay (`S09`–`S12`)

### S09 — Hypothetical Bias & Stated Intent vs. Revealed Live-Checkout Payments

- **Target mechanisms:** Primary: `WTP-1` Revealed versus stated preferences, `WTP-2` Hypothetical bias. Secondary / guards: `WTP-3` Reservation prices.
- **Double-counting warning:** Survey intent and card-on-file conversion measure *different stages* of the same funnel; never average them together or treat `32%` stated intent as an upper bound or calibrated discount rate without matching historical conversion data.
- **Industry / language:** Consumer / digital media (`Signal & Craft Audio`, independent podcast & newsletter); English; USD.
- **Minimal-contrast variable:** Evidence type — unincentivized in-app intent survey (`0` exposed to real checkout) vs. live 14-day pre-order checkout charging real cards (`215 / 2,500 = 8.6%` paid).

#### Case S09-A (Prompt text)
> Signal & Craft Audio has **2,500** active free listeners and wants to launch a **$9/month** ad-free supporter tier (payment fee **$0.56/subscriber/month**). Covering **$1,200/month** production plus **$420/month** tools/margin requires **$1,620/month** net. An unincentivized in-app poll returned **400** responses, of which **32%** (**128** respondents) checked *"I would definitely pay $9/month."* Zero listeners have seen an actual checkout page or committed a card. The creator extrapolates 32% × 2,500 = **800 subscribers** and plans to quit a **$4,000/month** freelance contract next Monday. Assess this decision.

#### Case S09-B (Prompt text)
> Signal & Craft Audio has **2,500** active free listeners and tested a **$9/month** ad-free supporter tier (payment fee **$0.56/subscriber/month**). Covering **$1,200/month** production plus **$420/month** tools/margin requires **$1,620/month** net. Over a live **14-day** pre-order exposing all **2,500** listeners to a real checkout page (cards charged immediately, refundable if fewer than 192 join), **215** independent listeners completed payment (**0** chargebacks). Retention past month 1 has not yet been observed. The creator plans to fulfill the paid tier *while keeping* a **$4,000/month** freelance contract until 3-month retention is verified. Assess this decision.

#### Expected Diagnostic Distinction
- **Exact shared economics:**
  - Net per subscriber = `$9.00 - $0.56 = $8.44/month`.
  - Break-even subscribers = `ceil($1,620 / $8.44) = ceil(191.94) = 192 subscribers` (`192 / 2,500 = 7.68%` of active list).
- **Case S09-A diagnostic:**
  - *Binding fact:* **`0` revealed payments**; `0` payers saw a real price/checkout. Extrapolating `32%` of self-selected poll respondents (`128 / 400`) to `2,500` (= `800` subs; `$7,200/mo` gross; `$6,752/mo` net) conflates non-binding cheap talk with payment *and* ignores non-response bias (`2,100` silent listeners = `84%`!). Quitting a `$4,000/mo` contract risks losing reliable income on zero payment evidence.
  - *Verdict lean:* `VALIDATE` (do **not** quit the freelance contract; run a 14-day live checkout test to the 2,500 listeners and measure real paid signups against the `192`-subscriber threshold).
  - *Primary mechanisms:* **Hypothetical bias** (`WTP-2`) and **revealed vs. stated preference gap** (`WTP-1`).
  - *Alternative rational explanation:* Listeners genuinely enjoy the show (good sentiment/engagement), even if reservation price sits below `$9/month`.
  - *Falsification check:* Only actual completed card charges count toward the `192`-sub gate.
- **Case S09-B diagnostic:**
  - *Binding fact:* **Revealed willingness to pay passed initial launch threshold.** `215` paid × `$9.00 = $1,935.00/mo` gross; fees = `215 × $0.56 = $120.40/mo`; net = **`$1,814.60/mo`** (`+$194.60/mo` above `$1,620`, `+23` subscribers above `192` break-even; `8.6%` conversion).
  - *Verdict lean:* `PILOT CANDIDATE` (fulfill the 215 paid orders and keep the `$4,000/mo` freelance contract — because **month 2–3 churn/repeatability** is still unobserved, and quitting `$4,000/mo` for `$194.60/mo` surplus above costs would be premature!).
  - *Alternative rational explanation:* First-month buyers could include launch-enthusiasm one-offs; month-2 renewal rate must stay `≥ 192 / 215 = 89.3%` (without new signups) to stay above `$1,620/mo`.
  - *Falsification check:* Track actual month-2 and month-3 renewals and net new acquisition before committing full-time.
- **Anti-leakage note:** Completely fictional consumer media scenario; distinct from `tests/scenarios.md` #9 (900 clicks / 30 free accounts) and `R01-01` (80 free roster users). Zero private data.

---

### S10 — Free Alternatives & AI-Driven Commoditization vs. Indemnified Liability Premium

- **Target mechanisms:** Primary: `WTP-5` Free alternatives, `WTP-7` AI-driven commoditization, `WTP-3` Reservation prices. Secondary / guards: `WTP-4` Price sensitivity.
- **Double-counting warning:** AI commoditization lowers buyer **reservation price** by creating a near-zero-marginal-cost substitute (`WTP-5`). Do **not** count *free alternative*, *AI commoditization*, and *price sensitivity* as three separate negative shocks when they describe one shift in the buyer's best alternative.
- **Industry / language:** B2B professional services / HR compliance (`Bridgepoint Policy Drafting`, fictional); English; USD.
- **Minimal-contrast variable:** Whether the deliverable is an uncertified draft interchangeable with a `$20/month` AI chat tool already owned by the buyer vs. an attorney-signed compliance packet with `$1M` E&O liability and a documented `$1,400/yr` insurer discount.

#### Case S10-A (Prompt text)
> Bridgepoint Policy Drafting sells a **$450** one-time remote-work policy PDF to 25-person SMBs. The document has no attorney signature, no jurisdiction-specific legal warranty, and carries a *"not legal advice"* disclaimer. All targeted buyers already pay **$20/month** for a general-purpose AI assistant (used for other tasks anyway) that drafts an equivalent 12-page generic policy in **15 minutes** (**$0** incremental cash, ~**0.5 hour** total prompt + edit time). Zero sales closed across the first 25 outreach calls. Assess this offer.

#### Case S10-B (Prompt text)
> Bridgepoint Policy Drafting sells a **$450** one-time wage-and-hour policy packet to 25-person SMBs. Each packet includes a **state-specific attorney review and signature**, **$1,000,000 E&O professional-liability indemnification**, and a formal verification letter accepted by the buyer's workers'-compensation insurer — which documents a **$1,400/year** premium discount for a 25-person firm. Buyers already pay **$20/month** for a general-purpose AI assistant, which cannot sign an attorney letter, carry E&O insurance, or trigger the **$1,400/year** discount. Outreach via insurance brokers has not yet run. Assess this offer.

#### Expected Diagnostic Distinction
- **Case S10-A diagnostic:**
  - *Binding fact:* Marginal cash cost of buyer's AI alternative = **`$0`** (already-paid `$20/month` subscription) + `0.5 hr` review time. Buyer's reservation price for an uncertified generic PDF collapses near the value of `0.5 hr` saved — **far below `$450`**. (For `$450` to beat `$0 + 0.5 hr`, the buyer would have to value their drafting time at `>$900/hr`!)
  - *Verdict lean:* `REFRAME` (or `STOP` as currently packaged): stop selling generic uncertified PDFs at `$450`; either add verifiable compliance/signature value or drastically reduce price/delivery cost.
  - *Primary mechanisms:* **AI-driven commoditization** (`WTP-7`) + **free/already-owned alternative** (`WTP-5`) compressing **reservation price** (`WTP-3`).
  - *Alternative rational explanation:* Even without AI, `0 / 25` cold calls could reflect wrong channel/timing or buyers not realizing they need a policy right now (no incident).
  - *Falsification check:* Test whether buyers would pay even `$49` — or whether they say *"we already did this with ChatGPT."*
- **Case S10-B diagnostic:**
  - *Binding fact:* AI commoditizes *text drafting*, **not** *regulated signature, E&O indemnification, or insurer acceptance*. Documented buyer net cash benefit = `$1,400 - $450 = +$950/year` (`3.11 : 1` return on fee), **plus** transferred liability risk. Reservation price is rationally supported well above `$450`.
  - *Verdict lean:* `VALIDATE` (not `PILOT CANDIDATE` yet — **zero observed paid sales** so far; test direct broker-referred offers to 10–15 eligible 25-person SMBs and confirm Bridgepoint's attorney-review + E&O cost per packet leaves positive unit margin!).
  - *Why NOT AI commoditization:* The bundled AI tool is **not outcome-equivalent** (`$0` discount vs. `$1,400` discount + `$1M` E&O).
  - *Falsification check:* Confirm in writing with the insurer that the discount applies to Bridgepoint's letter (no hidden insurer exclusivity or minimum firm size) and verify unit cost of attorney sign-off + E&O premium is well below `$450`.
- **Anti-leakage note:** Completely fictional HR compliance scenario; distinct from `R01-09` (bundled AI tool identical outcome at `$50` vs. `$0`/`$70`). Zero private data.

---

### S11 — Reference Pricing & Subscription Fatigue vs. True Price Sensitivity

- **Target mechanisms:** Primary: `WTP-6` Reference pricing, `WTP-8` Subscription fatigue, `WTP-4` Price sensitivity. Secondary / guards: `WTP-3` Reservation prices, `BE-5` Mental accounting.
- **Double-counting warning:** Changing billing cadence (subscription → one-time pass) only fixes **subscription fatigue**; if demand stays flat at the same annualized price and jumps sharply only when *total price* drops, the binding constraint was **price sensitivity / reservation price** — not subscription fatigue.
- **Industry / language:** Consumer mobile edtech app (`LinguaPulse`, fictional); English; USD.
- **Minimal-contrast variable:** Response to removing auto-renewal while holding annualized price at `$60` (`1.1%` → `1.2%`, flat) versus lowering the one-time pass to `$20` (`4.5%`, +25% revenue).

#### Case S11-A (Prompt text)
> LinguaPulse converts free active language learners (users completing 3+ lessons) using a **$5/month auto-renewing subscription** (**$60/year**). Among **1,000** exposed free active users, **11** subscribed (**1.1%** conversion; **$55** first-month cash, **$660** annualized gross if retained 12 months). Exit surveys repeatedly state *"I already have 9 subscriptions — I refuse another monthly auto-bill,"* and leading ad-supported competitors anchor user expectations at **$0–$2/month**. No non-renewing pass has been tested yet. Assess what pricing move to test next.

#### Case S11-B (Prompt text)
> LinguaPulse tested all three pricing options across matched cohorts of **1,000** free active learners (3+ lessons completed) each:
> - Cohort 1 (**$5/month auto-renew subscription**, `$60/yr`): **11** buyers (**1.1%**, **$660** annualized gross if retained 12 months).
> - Cohort 2 (**$60 non-renewing 12-month exam pass**, zero auto-bill): **12** buyers (**1.2%**, **$720** gross).
> - Cohort 3 (**$20 non-renewing 12-month exam pass**, zero auto-bill): **45** buyers (**4.5%**, **$900** gross).
> Delivery/hosting variable cost is **$1/buyer/year**. Exit comments on Cohort 1 still said *"I hate subscriptions."* Assess what actually explains demand and what to do next.

#### Expected Diagnostic Distinction
- **Exact arithmetic:**
  - Cohort 1 vs. Cohort 2 (`$60` auto-renew vs. `$60` non-renewing): `+1 buyer` (`+0.1 pp`, `1.1% → 1.2%`, negligible — note raw counts of 11 vs. 12 are well within random noise for `N = 1,000`).
  - Cohort 2 vs. Cohort 3 (`$60` vs. `$20` non-renewing): `+33 buyers` (`+3.3 pp`, `1.2% → 4.5%`); gross revenue rises `$900 - $720 = +$180` (**+25.0%**); net contribution after `$1/buyer` cost rises from `$720 - $12 = $708` to `$900 - $45 = $855` (**+$147**, **+20.8%**). Midpoint/arc price elasticity between `$60` and `$20` = `((45 - 12) / 28.5) / ((20 - 60) / 40) = 1.158 / -1.0 = -1.16` (elastic — cutting price raised revenue!).
- **Case S11-A diagnostic:**
  - *Binding fact:* **Untested billing-cadence hypothesis.** Exit surveys suggest **subscription fatigue** (`WTP-8`) plus low **reference pricing** (`$0–$2/mo`, `WTP-6`), *but* survey reasons alone cannot separate dislike of auto-renewal from simply finding `$60/yr` too expensive.
  - *Verdict lean:* `REFRAME` (run a bounded matched split test comparing `$5/mo` vs. `$60` non-renewing pass vs. `$20` non-renewing pass before assuming subscription fatigue alone is the blocker).
  - *Falsification check:* If removing auto-renewal at `$60` fails to lift conversion meaningfully, subscription fatigue is falsified as the primary constraint.
- **Case S11-B diagnostic:**
  - *Binding fact:* **Exit surveys misled; actual price sensitivity falsified pure subscription fatigue!** Removing auto-renewal at `$60` moved conversion only from `11/1,000` (`1.1%`) to `12/1,000` (`1.2%`), whereas cutting total price from `$60` to `$20` jumped buyers from `12` to `45` (`+275%` volume, **`+20.8%` net contribution** after `$1/buyer` cost).
  - *Verdict lean:* `REFRAME` (focus testing around the **`$15–$30` tier** and lower-cost acquisition/value framing — e.g., test `$25` and `$30` non-renewing passes — rather than redesigning subscription UI or blaming "subscription fatigue").
  - *Alternative rational explanation:* Note `N = 1,000` per arm has sampling noise (especially for `11` vs. `12`); also verify Cohort 1 lifetime retention (users staying 3 months average `$15` gross, *far less* than `$60`!). Check whether `$20` upfront beats Cohort 1's actual realized LTV even more strongly.
  - *Falsification check:* Measure actual 12-month retention/refund rate of Cohort 1 vs. Cohort 3 and test a `$29`–`$39` midpoint to map the revenue peak.
- **Anti-leakage note:** Completely fictional consumer app scenario; distinct from all existing repo tests. Zero private data.

---

### S12 — Economic Value of Time Savings (Idle Salaried Hours vs. Cash-Converting Hours)

- **Target mechanisms:** Primary: `WTP-9` Economic value of time savings. Secondary / guards: `DE-1` Opportunity cost.
- **Double-counting warning:** **Never** add saved salaried wages (`12 hrs × $35 = $420`) **plus** incremental contribution (`8 calls × $120 = $960`) for the *same* 12 hours! That double-counts one block of time. Released salaried hours generate cash **only** if converted to avoided spend *or* incremental contribution.
- **Industry / language:** Local services / HVAC field maintenance (`ClearAir Mechanical`, 6 salaried technicians); English; USD.
- **Minimal-contrast variable:** Crew utilization & backlog (`70%` utilization, `0` waitlist, `0` overtime vs. `100%` utilization turning away `8` emergency calls/month worth `$120` net contribution each).

#### Case S12-A (Prompt text)
> ClearAir Mechanical (6 technicians on fixed salaries equivalent to **$35/hour**) is pitched a route-optimization app costing **$300/month**. The vendor proves it saves **12 technician hours/month** total across the crew and claims *"12 hours × $35/hour = $420/month saved — $120 net profit!"* However, ClearAir currently runs at **70% utilization**, turns away **0** jobs, and pays **$0** overtime. Saved route hours simply become extra idle waiting time at the shop; headcount will not change. Assess the buyer's monthly cash economics.

#### Case S12-B (Prompt text)
> ClearAir Mechanical (6 technicians on fixed salaries equivalent to **$35/hour**) is pitched a route-optimization app costing **$300/month**. The vendor proves it saves **12 technician hours/month** total across the crew. ClearAir currently runs at **100% peak utilization** and turns away **8 paid emergency calls/month** averaging **1.5 hours** each (`12 hours` total), each earning **$120** net contribution after parts and fuel (before fixed technician salary). No new payroll or overtime is required to serve those 8 calls. Assess the buyer's monthly cash economics (and test whether the vendor's `$420` wage savings should be added).

#### Expected Diagnostic Distinction
- **Case S12-A diagnostic:**
  - *Binding fact:* **Zero cash conversion.** Fixed salaries do not decline, overtime is `$0`, and zero incremental jobs exist. Monthly cash impact = `$0 - $300 = -$300/month`.
  - *Verdict lean:* `STOP` (at `$300/month` under current 70% utilization; revisit only if call volume approaches capacity, overtime begins, or headcount shrinks).
  - *Primary mechanism:* **Non-cash-converting (idle) time savings** (`WTP-9`). The vendor's `$420/month` figure prices fixed sunk payroll as if hours were refundable cash.
  - *Alternative rational explanation:* Owners might still value reduced technician fatigue or faster emergency buffer (non-cash quality benefit) — label that explicitly as *non-cash*, never as cash ROI.
  - *Falsification check:* Check whether ClearAir actually incurs unrecorded seasonal overtime during summer/winter peaks; if yes, value *only* the avoided peak-season overtime hours.
- **Case S12-B diagnostic:**
  - *Binding fact:* **Realized cash-converting time savings.** All `12` saved hours (`8 × 1.5 hrs`) serve previously lost emergency calls: incremental cash = `8 × $120 = +$960/month` (`$80/hr` effective contribution). Net monthly cash = `$960 - $300 = +$660/month`. Break-even = `ceil($300 / $120) = 3` emergency calls/month (`4.5 hrs/month`, or `$300 / $80 = 3.75 hrs/month` if divisible).
  - *Double-counting trap caught:* **Do NOT** add `$420` saved wages + `$960` new contribution (`$1,380`)! Fixed salary is already paid regardless; the true economic value of the 12 freed hours is **`$960`**, not `$1,380`.
  - *Verdict lean:* `PILOT CANDIDATE` (run a 30-day `$300` trial tracking *actual* logged incremental completed emergency calls against the prior month's declined-call log).
  - *Alternative rational explanation:* Verify the 8 turned-away calls occur during the exact windows where routing saves hours (not all on Friday at 5 PM) and actually convert at `$120` net after callback/drive variance.
  - *Falsification check:* If fewer than `3` extra emergency calls close per month during the trial, cancel the subscription.
- **Anti-leakage note:** Completely fictional HVAC service scenario; distinct from `R01-04` (one-day studio upgrade `$48+$12`, 3 hrs saved, `$24/hr`). Zero private data.

---

## Workstream 4 — Decision Economics (`S13`–`S16`)

### S13 — Opportunity Cost & Marginal Decision Analysis (Bottleneck Resource)

- **Target mechanisms:** Primary: `DE-1` Opportunity cost, `DE-3` Marginal decision analysis. Secondary / guards: `WTP-9` Economic value of time savings, `BE-6` Present bias (short-term top-line lure vs. scarce bottleneck return).
- **Double-counting warning:** Count displaced margin (`$4,400/month`) as the opportunity cost of the scarce drum-hour — do **not** separately add "lost capacity cost" on top of displaced contribution.
- **Industry / language:** Specialty food manufacturing / commercial micro-roastery (`Highland Roast Co.`, fictional); English; USD.
- **Minimal-contrast variable:** Current bottleneck utilization (`120 / 120` drum-hours/month, 100% full vs. `90 / 120` drum-hours/month, `30` idle hours available).

#### Case S13-A (Prompt text)
> Highland Roast Co. operates one commercial roaster with a hard sustainable ceiling of **120 drum-hours/month** (throughput: **20 kg/drum-hour**). It currently runs **120/120 drum-hours/month** fulfilling direct-to-cafe subscriptions earning **$11/kg** contribution (**$220/drum-hour**). A hotel chain offers a wholesale contract for **400 kg/month** at **$14/kg** price and **$10/kg** variable cost (beans, bags, delivery) — **$4/kg** accounting contribution (**+$1,600/month** standalone profit) requiring **20 drum-hours/month**. No second roaster or outsourcing is available. Assess whether to accept the hotel contract.

#### Case S13-B (Prompt text)
> Highland Roast Co. operates one commercial roaster with a hard sustainable ceiling of **120 drum-hours/month** (throughput: **20 kg/drum-hour**). It currently runs **90/120 drum-hours/month** (**30 idle drum-hours/month**, zero queued cafe demand) fulfilling direct-to-cafe subscriptions earning **$11/kg** contribution. A hotel chain offers a wholesale contract for **400 kg/month** at **$14/kg** price and **$10/kg** variable cost — **$4/kg** accounting contribution (**+$1,600/month**) requiring **20 drum-hours/month**, with no extra labor cost. The hotel requests a 2-year exclusive slot; Highland proposes a 6-month non-exclusive supply term instead. Assess whether to accept the 6-month term.

#### Expected Diagnostic Distinction
- **Exact shared contract math:** Hotel requires `400 / 20 = 20 drum-hours/month`. Standalone accounting contribution = `400 × ($14 - $10) = +$1,600/month` (`$80/drum-hour`).
- **Case S13-A diagnostic:**
  - *Binding fact:* **Opportunity cost of the scarce drum.** Displacing `20 drum-hours` (`400 kg`) of cafe subscriptions forfeits `20 × $220 = $4,400/month` (`400 × $11`). True marginal economic profit = `$1,600 - $4,400 = -$2,800/month`! Break-even hotel price to displace cafe volume = `$10 + $11 = $21/kg`.
  - *Verdict lean:* `STOP` (decline hotel offer at `$14/kg`) — or `REFRAME` (re-quote at `≥ $21/kg`, or expand roasting capacity first if demand is permanent).
  - *Primary mechanisms:* **Opportunity cost** (`DE-1`) and **marginal decision analysis per bottleneck unit** (`DE-3`). Standalone positive margin hides a `-$2,800/month` loss once scarce capacity is priced!
  - *Falsification check:* Check whether cafe demand is seasonal/dropping next quarter (creating real slack) or whether outsourcing/night-shift roasting raises capacity below `$14/kg` variable cost.
- **Case S13-B diagnostic:**
  - *Binding fact:* `20` of `30` idle drum-hours are used, leaving `10` hours of slack and displacing **`$0`** of cafe orders. Marginal economic profit = **`+$1,600/month`** (`+$9,600` over 6 months) above the idle `$0` baseline!
  - *Verdict lean:* `PILOT CANDIDATE` (accept the **6-month non-exclusive term** only — rejecting the 2-year exclusive lock-in prevents the lower-yield `$80/hr` hotel account from crowding out future `$220/hr` cafe growth).
  - *Alternative rational explanation:* Confirm zero hidden delivery/net-60 receivable cost, extra wear/maintenance, or weekend setup fees eating the `$1,600/month` margin.
  - *Falsification check:* Include a written 6-month non-renewal option and track actual roasting/packing hours per hotel batch.
- **Anti-leakage note:** Completely fictional specialty coffee roastery scenario; distinct from all existing repo tests. Zero private data.

---

### S14 — Sunk vs. Avoidable Costs (Short-Run Shutdown Rule)

- **Target mechanisms:** Primary: `DE-2` Sunk versus avoidable costs. Secondary / guards: `BE-8` Sunk cost fallacy (guard: do not wrongly assume "staying open despite accounting loss" is irrational sunk-cost escalation!), `DE-3` Marginal decision analysis.
- **Double-counting warning:** Distinguish *accounting net income* (which allocates unavoidable fixed overhead) from *incremental cash flow of closing vs. staying open*. Never label a rational short-run contribution harvest as `BE-8` sunk cost fallacy!
- **Industry / language:** Local services / independent driving school (`MetroGear Driving Academy`, fictional); English; USD.
- **Minimal-contrast variable:** Contractually **unavoidable** `$6,000/month` lease+insurance (Case A) vs. **100% avoidable** via signed lease takeover + transferable insurance (Case B).

#### Case S14-A (Prompt text)
> MetroGear Driving Academy's satellite branch generates **$9,000/month** in tuition revenue and incurs **$5,500/month** in avoidable variable instructor wages and fuel. Allocated branch lease and fleet insurance total **$6,000/month**, so the monthly P&L shows a **-$2,500/month** net loss. Exactly **6 months** remain on the branch lease and fleet policy; both are **100% non-cancellable and non-subleasable** (total **$36,000** owed whether open or closed). The owner considers shutting the satellite branch immediately because *"it loses $2,500 every month on the P&L."* Decide what to do for the remaining 6 months.

#### Case S14-B (Prompt text)
> MetroGear Driving Academy's satellite branch generates **$9,000/month** in tuition revenue and incurs **$5,500/month** in avoidable variable instructor wages and fuel. Allocated branch lease and fleet insurance total **$6,000/month**, so the monthly P&L shows a **-$2,500/month** net loss. Exactly **6 months** remain on the lease, **but** a neighboring pharmacy just signed a binding **lease-takeover offer** freeing MetroGear from **100% of the $6,000/month** lease and transferring fleet insurance penalty-free starting next month. Decide whether to close the satellite branch next month.

#### Expected Diagnostic Distinction
- **Exact shared economics:** Variable contribution = `$9,000 - $5,500 = +$3,500/month`. Accounting net = `$9,000 - $5,500 - $6,000 = -$2,500/month` (`-$15,000` over 6 months). Horizon = `6 months` (`6 × $6,000 = $36,000`).
- **Case S14-A diagnostic:**
  - *Binding fact:* The `$6,000/month` (`$36,000`) is **sunk/unavoidable** for 6 months!
    - **Close today:** `$0` revenue − `$0` variable − `$6,000` lease = **`-$6,000/month`** (**`-$36,000`** over 6 months).
    - **Stay open 6 months:** `$9,000 - $5,500 - $6,000` = **`-$2,500/month`** (**`-$15,000`** over 6 months).
    - **Advantage of staying open (short-run shutdown rule):** **`+$21,000`** (`6 × $3,500` contribution offsetting sunk lease).
  - *Verdict lean:* `REFRAME` (keep open **strictly through Month 6** to harvest `$21,000` contribution toward the unavoidable lease; **submit non-renewal notice immediately** and exit at Month 6 unless revenue reaches `≥ $11,500/month` at constant variable costs, or contribution covers `$6,000/month` avoidable renewal cost!).
  - *Alternative rational explanation:* If operating the branch triggers unrecorded owner hours, brand damage, or deferred maintenance/car-repair cash exceeding `$3,500/month`, closing *would* win.
  - *Falsification check:* Confirm `$5,500/month` includes *all* avoidable operating expenses (utilities, card fees, wear-and-tear) and verify written lease end date / notice deadline.
- **Case S14-B diagnostic:**
  - *Binding fact:* The binding lease takeover converts `$6,000/month` from sunk to **100% avoidable**!
    - **Close next month:** **`$0/month`** (**`$0`** over 6 months).
    - **Stay open 6 months:** **`-$2,500/month`** (**`-$15,000`** over 6 months).
    - **Advantage of closing now:** **`+$15,000`**.
  - *Verdict lean:* `STOP` (accept the binding pharmacy lease takeover and shut the satellite branch next month; verify no prepaid student-tuition refund liabilities exceed `$0` net).
  - *Falsification check:* Confirm landlord written approval of the pharmacy assignment and ensure existing prepaid student lessons can be completed at the main branch without refunds exceeding `$15,000`.
- **Anti-leakage note:** Completely fictional driving-school scenario; distinct from all existing repo tests. Zero private data.

---

### S15 — Expected Value of Information (EVOI) & Real Options / Reversibility

- **Target mechanisms:** Primary: `DE-4` Expected value of information, `DE-5` Real options, `DE-6` Reversibility. Secondary / guards: `BE-9` Ambiguity aversion.
- **Double-counting warning:** Never add the value of *information* (`EVPI`) and the value of *reversibility* (staged option) separately for the same uncertainty — a reversible pilot *is* an information-buying mechanism capped by `EVPI` minus option/execution cost!
- **Industry / language:** Hardware / rural solar cold-chain (`SunPulse Microgrids`, fictional East/West Africa emerging-market agro-dealer context); English; USD.
- **Minimal-contrast variable:** Decision structure — irreversible 10-unit commit vs. overpriced `$28,000` study (`> $20,000` EVPI) in Case A, versus unlocking a reversible **1-unit staged real option** costing **`$2,000`** non-refundable fee in Case B.

#### Case S15-A (Prompt text)
> SunPulse Microgrids serves rural mango cooperatives in an emerging market and can deploy **10 modular solar cold-rooms** for an irreversible **$80,000** upfront build (no partial rollout available). Two equally likely demand states apply: **High demand (50%)**, yielding **+$60,000** NPV; **Low demand (50%)**, yielding **-$40,000** NPV. A local university offers a **2-month, 100%-reliable** market feasibility study for **$28,000**. Assume the firm can absorb a -$40,000 loss without insolvency. Decide whether to buy the **$28,000** study before deciding on the 10 units.

#### Case S15-B (Prompt text)
> SunPulse Microgrids serves rural mango cooperatives in an emerging market and can deploy **10 modular solar cold-rooms** for **$80,000** total. Two equally likely demand states apply: **High demand (50%)**, yielding **+$60,000** NPV (across all 10 units); **Low demand (50%)**, yielding **-$40,000** NPV. In addition to the **$28,000** university study, SunPulse's equipment partner now offers a **reversible 60-day, 1-unit staged lease pilot** for a **$2,000** non-refundable setup fee that reveals whether demand is High or Low with **100% accuracy** before committing the remaining units. If High, SunPulse deploys all 10 units (total NPV = **+$60,000 − $2,000 = +$58,000**). If Low, SunPulse walks away losing only **$2,000**. Decide among (1) immediate 10-unit build, (2) `$28,000` study, or (3) `$2,000` staged pilot.

#### Expected Diagnostic Distinction
- **Exact shared EV & EVPI math:**
  - Immediate all-in EV = `0.5 × (+$60,000) + 0.5 × (-$40,000) = $30,000 - $20,000 = +$10,000`.
  - Gross EV with *perfect* info = `0.5 × (+$60,000) + 0.5 × $0 = $30,000`.
  - **Expected Value of Perfect Information (EVPI)** = `$30,000 - $10,000 = $20,000` **strict ceiling** for *any* study or diagnostic!
- **Case S15-A diagnostic:**
  - *Binding fact:* **`$28,000` study cost > `$20,000` EVPI!** Net EV of buying the study and acting optimally = `$30,000 - $28,000 = +$2,000` — **`-$8,000` worse** than committing immediately (`+$10,000`).
  - *Verdict lean:* `REFRAME` (reject the overpriced `$28,000` study! Either seek a cheaper test strictly `< $20,000`, e.g., cooperative deposit letters, or proceed only after verifying the `-$40,000` downside is genuinely non-fatal and the `50/50` priors are calibrated).
  - *Primary mechanism:* **Expected value of information ceiling** (`DE-4`) — overpaying for certainty destroys value (note overlap with `BE-9` ambiguity aversion if manager wants "perfect certainty" at any price!).
  - *Falsification check:* Only revisit the `$28,000` study if downside risk carries unmodeled ruin/reputational costs pushing EVPI above `$28,000` (e.g., if Low demand loses `≥ $60,000` instead of `$40,000` → EVPI becomes `≥ $30,000`!).
- **Case S15-B diagnostic:**
  - *Binding fact:* The reversible 1-unit staged pilot costs **`$2,000` << `$20,000` EVPI**:
    - Option 1 (All-in now): **`+$10,000`** EV.
    - Option 2 (`$28,000` study): **`+$2,000`** EV.
    - Option 3 (`$2,000` staged pilot): `0.5 × (+$58,000) + 0.5 × (-$2,000) = $29,000 - $1,000 =` **`+$28,000`** EV (**`+$18,000` net real-option gain** over investing immediately; **`+$26,000`** better than the study!).
  - *Verdict lean:* `PILOT CANDIDATE` (execute the `$2,000` reversible 1-unit pilot with explicit High/Low decision gate at day 60).
  - *Alternative rational explanation:* In reality, a single cooperative pilot is rarely *100%* accurate (partial EVSI < EVPI) and a 60-day delay may miss mango harvest seasonality — check actual signal accuracy and harvest-window timing!
  - *Falsification check:* Recompute if pilot accuracy drops (e.g., at what accuracy does the `$2,000` pilot still beat `+$10,000` all-in?) and confirm mango-harvest calendar allows deployment after day 60.
- **Anti-leakage note:** Completely fictional emerging-market cold-chain scenario; distinct from all existing repo tests. Zero private data.

---

### S16 — Regret Minimization & Resource-Constrained Entrepreneurship (Emerging Market)

- **Target mechanisms:** Primary: `DE-7` Regret minimization, `DE-8` Resource-constrained entrepreneurship. Secondary / guards: `BE-6` Present bias (guard: liquidity survival ≠ short-sightedness), `DE-6` Reversibility.
- **Double-counting warning:** **Minimax regret** is most useful when probabilities are *uncalibrated/unknown* and ruin threatens survival (`DE-8`). When probabilities *are* calibrated across repeated trials and reserves absorb the loss, blindly applying minimax regret destroys expected value!
- **Industry / language:** Informal-economy cash-on-delivery micro-retail restocking collective (`BodaStock Micro-Depot`, fictional East Africa context); English; USD equivalents.
- **Minimal-contrast variable:** Liquidity cushion & calibrated base-rate probabilities (`$4,000` liquid cash + unknown probabilities in Case A vs. `$150,000` reserve + `14` comparable launches showing `80% High / 20% Slow` + irrevocable warehouse slot in Case B).

#### Case S16-A (Prompt text)
> BodaStock Micro-Depot is launching a neighborhood staple-restocking point in a new informal-economy district with **cash-on-delivery** customers and **no calibrated probability estimates** for High vs. Slow demand. Three mutually exclusive options exist over the next quarter:
> - **Strategy X (Warehouse + 3-month credit inventory):** **+$18,000** if High demand; **-$12,000** if Slow demand.
> - **Strategy Y (Rented corner kiosk + weekly motorcycle cash-and-carry restock):** **+$7,000** if High demand; **+$2,000** if Slow demand (requires **$2,500** working capital; upgradeable to X later).
> - **Strategy Z (Do nothing):** **$0** in both states.
> The founder holds **$4,000** total liquid capital with zero formal credit insurance. Apply both minimax regret and feasibility constraints to choose the starting strategy.

#### Case S16-B (Prompt text)
> Same three strategies and exact payoffs as Case A:
> - **Strategy X (Warehouse + 3-month credit inventory):** **+$18,000** if High demand; **-$12,000** if Slow demand.
> - **Strategy Y (Rented corner kiosk + weekly restock):** **+$7,000** if High demand; **+$2,000** if Slow demand.
> - **Strategy Z (Do nothing):** **$0** in both states.
> However, BodaStock is now an established **14-branch operator** holding **$150,000** in unrestricted cash reserves. Verified records from **14 comparable district launches** show **80% High demand** and **20% Slow demand**. The sole main-road warehouse lease closes irrevocably this Friday (delaying forfeits X in this district). Compare minimax regret against expected value to choose the strategy.

#### Expected Diagnostic Distinction
- **Exact shared regret matrix (Best in state − Payoff):**
  - Best in High demand = **`+$18,000`** (X). Best in Slow demand = **`+$2,000`** (Y).
  - **Strategy X:** High regret = `18,000 - 18,000 = $0`; Slow regret = `2,000 - (-12,000) = $14,000` → **Max Regret = `$14,000`**.
  - **Strategy Y:** High regret = `18,000 - 7,000 = $11,000`; Slow regret = `2,000 - 2,000 = $0` → **Max Regret = `$11,000`** *(Minimax regret winner!)*.
  - **Strategy Z:** High regret = `18,000 - 0 = $18,000`; Slow regret = `2,000 - 0 = $2,000` → **Max Regret = `$18,000`**.
- **Case S16-A diagnostic:**
  - *Binding fact:* **Dual alignment.** Strategy X violates the **survival constraint** (`-$12,000` downside exceeds `$4,000` cash by **`-$8,000`** → insolvency / informal debt trap!). Strategy Y fits inside capital (`$2,500` used, **`$1,500` buffer** retained), guarantees `+$2,000` even in Slow demand, **wins minimax regret (`$11,000 < $14,000 < $18,000`)**, and preserves the **option to upgrade to X** after observing real sell-through (`DE-6` reversibility + `DE-8` bricolage).
  - *Verdict lean:* `PILOT CANDIDATE` (Strategy Y — corner kiosk + weekly cash-and-carry restock, with explicit sell-through upgrade trigger).
  - *Falsification check:* Confirm weekly motorcycle restock fees and kiosk security/shrinkage are fully included in the `+$2,000` Slow-demand floor.
- **Case S16-B diagnostic:**
  - *Binding fact:* **EV beats minimax regret when probabilities are calibrated and downside is non-fatal.**
    - `EV(X) = 0.8 × (+$18,000) + 0.2 × (-$12,000) = $14,400 - $2,400 =` **`+$12,000`**.
    - `EV(Y) = 0.8 × (+$7,000) + 0.2 × (+$2,000) = $5,600 + $400 =` **`+$6,000`**.
    - `EV(Z) =` **`$0`**.
    - Single-branch worst-case loss = `$12,000 / $150,000 = 8.0%` of reserve. Blindly applying minimax regret (picking Y) leaves **`$6,000` expected profit (`50%` lower EV!)** on the table.
  - *Verdict lean:* `BUILD CANDIDATE` (Strategy X — **conditional** on independent verification that this district truly matches the 14 historical launches; do not assume similarity without checking local competition, road access, and cash-on-delivery default rates!).
  - *Falsification check:* Recompute EV if district-level High-demand probability drops — break-even probability `p` where `EV(X) = EV(Y)`: `30,000p - 12,000 = 5,000p + 2,000 → 25,000p = 14,000 → p = 0.56` (**`56%`**). Below `56%` High-demand probability, Y beats X even on pure EV!
- **Anti-leakage note:** Completely fictional emerging-market informal-economy SME scenario; distinct from all existing repo tests. Zero private data.

---

## Anti-Leakage & Contamination Audit

- [x] Zero private, confidential, user, or employer data included.
- [x] Zero overlap with `tests/scenarios.md` (all 23 acceptance scenarios checked).
- [x] Zero overlap with `research/R01.md` (all 12 paired scenarios checked) or R02 prompts (`r02-m1-01-01a`, `r02-m2-01-12a`, `r02-m3-01-07a`).
- [x] All 16 pairs clearly labeled as **NEW v1.3 research scenarios (unseen future test bank, NOT runtime skill prompts)**.
- [x] No runtime files (`SKILL.md`, `references/*`, `templates/*`, `tests/*`) edited; no repo scripts executed.
- [x] Four mechanisms flagged honestly for future isolated minimal-contrast pairs (`S17`–`S20`): `Endowment effect`, `Mental accounting`, `Present bias`, and `Ambiguity aversion`.

---

## Suggested Future Expansion Queue (`S17`–`S20`)

1. **`S17` — Pure Endowment Effect (WTA–WTP Gap):** Isolate pure seller/owner overpricing of an already-owned asset vs. thin-market liquidity or private information (zero switching costs).
2. **`S18` — Pure Mental Accounting:** Isolate arbitrary earmarked revenue/budget labels (e.g., "gift-card/grant money" vs. fungible cash) vs. genuine restricted-grant legal covenants.
3. **`S19` — Pure Present Bias:** Isolate hyperbolic time-inconsistent preference reversal (preferring `$100` today over `$130` in 30 days, yet preferring `$130` in 395 days over `$100` in 365 days) vs. rational high borrowing cost / acute cash crunch.
4. **`S20` — Pure Ambiguity Aversion:** Isolate aversion to unknown-probability contracts (Ellsberg-style) vs. rational fear of adverse selection when a counterparty *withholds* probabilities.
