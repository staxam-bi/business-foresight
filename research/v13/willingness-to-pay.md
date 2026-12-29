# Business Foresight v1.3 — Workstream 3: Willingness to Pay (WTP)

> **Scope:** Evidence synthesis for Workstream 3 (Willingness to Pay) covering 9 core mechanisms, each structured across 12 standardized analytical subsections.
> **Evidence Policy:** Every author, year, title, venue, DOI/URL, sample size, and reported statistic is checked against live web search or direct publisher/repository inspection conducted on 2026-12-29. No DOIs, URLs, sample sizes, or effect sizes are fabricated or interpolated. All worked examples and counterexamples are completely fictional and non-private.
> **Verification Tag Definitions:**
> - **`[VERIFIED-LIVE]`**: Official publisher page, open-access full text, or official working-paper landing page inspected directly in this session via live page browse.
> - **`[ABSTRACT-ONLY]`**: Bibliographic metadata, DOI/URL, and abstract or publisher/repository summary verified in search results; full PDF/paywalled tables not inspected.
> - **`[METADATA-ONLY]`**: Bibliographic metadata (authors, year, title, venue, DOI/URL) verified in search results; internal numerical estimates either omitted or flagged if quoted from secondary summaries.
> - **`[UNVERIFIED-DO-NOT-TRUST]`**: Industry survey report or secondary-reported metric not independently audited inside the primary PDF or not peer-reviewed; must not be cited as settled causal evidence.

---

## Executive Summary of Evidence Maturity

| # | Mechanism | Maturity of Causal/Field Evidence | Key Emerging Gap / Contradiction |
|---|---|---|---|
| 1 | Revealed versus stated preferences | Mature (economics, transport, environment) | Convergent validity exists for well-specified binary/consequential SP designs (`WTP-02`, `WTP-04`), clashing with critiques that CVM is "hopeless" (`WTP-03`). |
| 2 | Hypothetical bias | Mature (4+ meta-analyses) | Huge magnitude spread: ~3.13× median in older non-market studies (`WTP-06`) vs. 1.35× median (`WTP-07`) vs. 21% in consumer goods (`WTP-10`); WTA can show null or *downward* HB (`WTP-15`, `WTP-16`). |
| 3 | Reservation prices | Mature (marketing science, experimental econ) | Classical point-threshold model challenged by interval/range (`WTP-20`) and comparative/situational (`WTP-22`) models; BDM comprehension bias distorts lab estimates. |
| 4 | Price sensitivity | Mature (econometric meta-analyses) | Mean brand elasticity rose from −1.76 (`WTP-23`) to −2.62 (`WTP-24`), driven partly by methodological endogeneity corrections and brand-switching vs. primary demand conflation. |
| 5 | Free alternatives | Mature-to-growing (field + lab + strategy) | Zero price triggers boosting affect when incidental costs are low, but a *boomerang* drop when incidental costs are high (`WTP-29`), plus social-norm caps on quantity (`WTP-30`) and B2B non-replication. |
| 6 | Reference pricing | Mature (scanner panels + B2B) | Strong asymmetric loss-aversion estimates (e.g., 2.5× in `WTP-34`) shrink substantially or vanish once price-response heterogeneity is controlled (`WTP-37`). |
| 7 | AI-driven commoditization | **Emerging (mixed peer-reviewed + working papers)** | Peer-reviewed evidence covers freelance/support labor (`WTP-41`, `WTP-42`) and AI disclosure trust penalties (`WTP-44`), *not* multi-year B2B SaaS price indices. Working paper `WTP-45` gives the strongest direct pricing-power evidence; `WTP-46` shows near-zero wage/hours effects in Denmark. |
| 8 | Subscription fatigue | **Emerging / fragmented (mostly cross-sectional surveys + industry reports)** | Peer-reviewed work (`WTP-48`–`WTP-51`) relies on self-reported survey scales (OTT/consumer apps, small-to-medium *n*) rather than multi-vendor bank-ledger causal identification of SaaS fatigue; industry churn benchmarks (`WTP-52`) are non-peer-reviewed. |
| 9 | Economic value of time savings | Mature (transport/labor econ + natural field experiments) | Standard government appraisals historically understate VOT relative to natural field experiments (`WTP-59`); wait/walk time carries 1.45×–1.76× penalties over in-vehicle time (`WTP-57`). |

---

## 1. Revealed versus Stated Preferences

### 1. Scientific definition
**Revealed preference (RP)** infers a buyer's ordering over alternatives from *observed, consequential market choices* made under binding budget constraints (what buyers actually paid, kept, or switched away from), formalized by Samuelson's (1938) axioms of consistent choice (`WTP-01`). **Stated preference (SP)** elicits preferences or willingness to pay (WTP) through *self-reported responses* to hypothetical or constructed scenarios—such as contingent valuation (CVM), discrete choice experiments (DCE), or direct survey questions—without an immediate binding purchase (`WTP-04`, `WTP-05`). The methodological tension between the two concerns **criterion validity** (do stated intentions predict actual expenditure?) and **scope of observability** (RP cannot directly value non-existent products, unpriced attributes, or non-use values).

### 2. Primary academic sources with DOI or verified URL
- **Samuelson, P. A. (1938).** "A Note on the Pure Theory of Consumer's Behaviour." *Economica*, 5(17), 61–71. DOI: `10.2307/2548836` — `[METADATA-ONLY]` (`WTP-01`)
- **Carson, R. T., Flores, N. E., Martin, K. M., & Wright, J. L. (1996).** "Contingent Valuation and Revealed Preference Methodologies: Comparing the Estimates for Quasi-Public Goods." *Land Economics*, 72(1), 80–99. URL: `https://econweb.ucsd.edu/~rcarson/papers/Handbook.pdf` (cited in handbook/RePEc bibliographies; journal DOI omitted as unverified in session) — `[METADATA-ONLY]` (`WTP-02`)
- **Hausman, J. (2012).** "Contingent Valuation: From Dubious to Hopeless." *Journal of Economic Perspectives*, 26(4), 43–56. DOI: `10.1257/jep.26.4.43` — `[ABSTRACT-ONLY]` (`WTP-03`)
- **Kling, C. L., Phaneuf, D. J., & Zhao, J. (2012).** "From Exxon to BP: Has Some Number Become Better than No Number?" *Journal of Economic Perspectives*, 26(4), 3–26. DOI: `10.1257/jep.26.4.3` — `[ABSTRACT-ONLY]` (`WTP-04`)
- **Johnston, R. J., Boyle, K. J., Adamowicz, W. (Vic), Bennett, J., Brouwer, R., et al. (2017).** "Contemporary Guidance for Stated Preference Studies." *Journal of the Association of Environmental and Resource Economists*, 4(2), 319–405. DOI: `10.1086/691697` — `[ABSTRACT-ONLY]` (`WTP-05`)

### 3. Empirical evidence and contradictory findings
- **RP–SP convergence under favorable conditions:** Carson et al. (1996) (`WTP-02`), widely cited in subsequent syntheses (`WTP-04`, `WTP-05`), compared CVM estimates with RP benchmarks (such as travel-cost and hedonic pricing models) for quasi-public goods and found broad statistical agreement—countering the claim that SP is uniformly disconnected from market behavior.
- **Sharp methodological dissent:** Hausman (2012) (`WTP-03`) argued that two decades of post-Exxon research left three unresolved failures in CVM: (1) hypothetical response bias inflating stated values, (2) persistent, large WTP–WTA divergences, and (3) **embedding/scope insensitivity**, concluding that respondents often construct answers "on the fly" rather than retrieving stable preferences.
- **Synthesis & modern consensus:** Kling, Phaneuf, & Zhao (2012) (`WTP-04`) and Johnston et al. (2017) (`WTP-05`) distinguish between *poorly constructed* SP surveys (open-ended, inconsequential, missing substitutes/budget reminders) and *state-of-the-art* SP designs (single binary choice, perceived consequentiality, clear attribute nesting). Under the latter, SP provides useful welfare approximations when RP data do not exist, though critics still contest non-use valuations.

### 4. Replication limitations and boundary conditions
- **Unobserved product space:** RP only observes choices inside the *existing* choice set at historical prices; it cannot identify demand for novel features or radical business-model shifts without extrapolation.
- **Collinearity and endogeneity in RP:** Market prices move alongside product quality, seasonality, and promotions, making pure RP elasticities biased if endogeneity is ignored (see Mechanism 4, `WTP-24`).
- **Context-dependent SP failure:** SP breaks down sharply for unfamiliar goods, socially desirable claims (sustainability, privacy, health), non-consequential surveys, and multi-attribute overload.
- **Welfare object mismatch:** RP and SP sometimes measure different objects (e.g., marginal transaction choices vs. holistic social approval or warm glow; `WTP-03`, `WTP-04`).

### 5. Observable business indicators
- **RP–SP conversion gap:** High "definitely would buy" survey scores (>50%) paired with low paid landing-page, pilot, or checkout conversion (<5%).
- **Feature-request vs. usage divergence:** Customers loudly request a capability in interviews/surveys, yet post-launch adoption or paid add-on attachment stays near zero.
- **Churn vs. NPS mismatch:** Flat or positive satisfaction surveys alongside rising silent cancellations or down-tiering.
- **Procurement vs. champion split:** End-user champion endorses the product enthusiastically in discovery calls (stated preference), but budget owner stalls or declines PO signature (revealed organizational constraint).

### 6. Alternative rational explanations
- **Timing and budget-cycle friction:** A buyer may genuinely prefer the product (honest stated preference) yet lack current-quarter budget authority, headcount to implement, or contract renewal timing to act immediately.
- **Information asymmetry / trust deficit:** Non-purchase of a new offering reflects perceived execution or reliability risk rather than insincere praise.
- **Option value of delaying:** Buyers may prefer to wait for product maturity or competitor response even when they expect to buy later (see Workstream 4: *Real options*).
- **Unobserved RP constraints:** Low historical sales may reflect poor distribution, broken checkout UX, or stockouts rather than low true preference.

### 7. Falsification conditions
- Treat the claim "buyers revealed a lack of preference" as **falsified** if, once awareness, distribution, switching friction, and payment mechanics are removed in a live test, paid conversion matches stated intent within sampling error.
- Treat the claim "stated preference accurately predicts commercial demand" as **falsified** if a well-powered consequential A/B price test or deposit-backed pre-order yields paid uptake statistically well below the stated-preference forecast (controlling for channel reach and fulfillment promises).

### 8. Practical decision rules
- **Hierarchy of evidence:** Weight behavioral data strictly above attitudinal data in forecasts: `Cleared payments > Signed non-binding LOIs with budget owner > Refundable deposits / waitlist with credit-card hold > Consequential binary choice experiments > Unincentivized surveys/interviews`.
- **Use SP for structure, RP for levels:** Use qualitative interviews and SP/conjoint to map *feature trade-offs, substitute sets, and objections*; use live price tests, painted-door tests, or paid pilots (RP) to estimate *conversion rates and price levels*.
- **Joint estimation / calibration:** When only SP is available pre-launch, anchor it to historical RP baselines from analogous categories (RP–SP calibration) and present demand forecasts as sensitivity ranges, never single-point commitments.
- **Non-deceptive validation:** Never run fake-checkout "smoke tests" that collect payment credentials for non-existent goods without immediate disclosure and zero charge; disclose waitlist/pre-order status transparently.

### 9. Fictional positive example
**Company:** *CairnFlow*, a fictional B2B logistics software startup testing a "Carbon-Routed Dispatch" add-on priced at USD 200/month.
- **Stated preference:** In a webinar survey (*n* = 120 operations managers), 65% (78 managers) checked "Very likely to buy at USD 200/month." Naive forecast: 78 × USD 200 = **USD 15,600/month** MRR.
- **Revealed preference test:** *CairnFlow* offers existing customers a transparent 60-day paid opt-in pilot at USD 200/month (cancel anytime, invoiced on next cycle) to the exact same 120 accounts.
- **Outcome:** 9 accounts opt in and stay past Day 60 (7.5% conversion) = **USD 1,800/month** MRR. The RP test reveals an 8.7× gap (65% stated vs. 7.5% revealed) between polite/aspirational interest and actual budget commitment, saving *CairnFlow* from staffing a dedicated 4-person team around an inflated forecast.

### 10. Fictional counterexample
**Company:** *BrambleHome*, a fictional regional hardware retailer testing a smart-thermostat installation bundle.
- **Apparent RP–SP gap:** Survey intent says 30% of homeowners would buy at USD 250 installed; actual week-1 web checkout conversion is only 1.8%. Leadership blames "customers lying in surveys."
- **Actual cause:** Audit reveals 72% of drop-off occurs on a checkout form demanding the homeowner's utility-account number and electric-panel breaker photos *before* booking, plus no financing option. When *BrambleHome* moves technical intake to a post-booking confirmation call (still disclosing total USD 250 price clearly), conversion rises to 19%. The low initial RP figure reflected **friction and missing checkout clarity**, not false stated preference.

### 11. Applicability across industries
- **B2B SaaS / Enterprise:** Critical — buyer interviews reflect champions' wishes, not procurement/CFO revealed allocation.
- **Consumer apps & digital media:** Very high — app-store ratings, waitlist signups, and survey interest dramatically diverge from paid conversion and retention.
- **Services & consulting:** High — clients praise proposed retainers but reveal true preference only when signing scope-of-work and depositing upfront fees.
- **Public sector & environmental policy:** Indispensable — SP (CVM/DCE) is often the *only* feasible tool for non-use values, making Johnston et al. (2017) (`WTP-05`) guidelines essential.
- **Labor / field ops:** High — workers' stated willingness to adopt safety/productivity tools often diverges from observed compliance on shift.
- **Emerging markets:** High — cash/liquidity timing and informal-credit availability create wide gaps between stated appreciation and immediate point-of-sale purchase.

### 12. Risks of misuse or double counting
- **Dismissing *all* qualitative discovery:** Treating RP supremacy as an excuse to stop talking to customers blinds firms to *why* buyers reject offers or what unbuilt alternatives they need.
- **Double counting with Mechanism 2 (*Hypothetical bias*):** The RP–SP gap is the *observable discrepancy*, whereas *Hypothetical bias* is the specific upward/downward distortion caused by lack of real economic consequence. Do not apply two separate "haircuts" (one for "RP vs. SP" and another for "hypothetical bias") to the same survey figure.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Social desirability, optimism bias, and present bias can widen RP–SP gaps beyond pure survey inconsequentiality.
  - *Workstream 2 (Organizational buying):* Low revealed adoption despite high end-user stated intent may actually be **Budget ownership**, **Procurement friction**, **Buying committees**, or **Career and reputational risk** — not insincere end-user preference.
  - *Workstream 4 (Decision economics):* Running a cheap RP pilot is a direct application of **Expected value of information (EVSI)** and **Reversibility**.

---

## 2. Hypothetical Bias

### 1. Scientific definition
**Hypothetical bias (HB)** is the systematic divergence between economic values (WTP or willingness to accept, WTA) elicited in *hypothetical, non-consequential* settings and values elicited under *real, binding monetary consequences* (`WTP-06`, `WTP-07`, `WTP-10`). Formally, in meta-analyses, HB is commonly measured as the **calibration factor (CF)** = `Hypothetical Value / Real Value` (where CF > 1 denotes upward overstatement of WTP) or percentage overstatement `((HWTP − RWTP) / RWTP) × 100%` (`WTP-06`, `WTP-10`). Theoretical work emphasizes that HB is not a single fixed constant: it depends on **perceived consequentiality**, **incentive compatibility** (`WTP-14`, `WTP-15`), **good type** (public vs. private; ordinary vs. specialty), and **direction of valuation** (WTP vs. WTA) (`WTP-08`, `WTP-15`, `WTP-16`).

### 2. Primary academic sources with DOI or verified URL
- **List, J. A., & Gallet, C. A. (2001).** "What Experimental Protocol Influence Disparities Between Actual and Hypothetical Stated Values?" *Environmental and Resource Economics*, 20(3), 241–254. DOI: `10.1023/A:1012791822804` — `[ABSTRACT-ONLY]` (`WTP-06`)
- **Murphy, J. J., Allen, P. G., Stevens, T. H., & Weatherhead, D. (2005).** "A Meta-analysis of Hypothetical Bias in Stated Preference Valuation." *Environmental and Resource Economics*, 30(3), 313–325. DOI: `10.1007/s10640-004-3332-z` — `[ABSTRACT-ONLY]` (`WTP-07`)
- **Penn, J. M., & Hu, W. (2018).** "Understanding Hypothetical Bias: An Enhanced Meta-Analysis." *American Journal of Agricultural Economics*, 100(4), 1186–1206. DOI: `10.1093/ajae/aay021` — `[ABSTRACT-ONLY]` (`WTP-08`)
- **Penn, J., & Hu, W. (2019).** "Cheap talk efficacy under potential and actual Hypothetical Bias: A meta-analysis." *Journal of Environmental Economics and Management*, 96, 22–35. DOI: `10.1016/j.jeem.2019.02.005` — `[ABSTRACT-ONLY]` (`WTP-09`)
- **Schmidt, J., & Bijmolt, T. H. A. (2020).** "Accurately measuring willingness to pay for consumer goods: a meta-analysis of the hypothetical bias." *Journal of the Academy of Marketing Science*, 48(3), 499–518. DOI: `10.1007/s11747-019-00666-6` — `[ABSTRACT-ONLY]` (`WTP-10`)
- **Cummings, R. G., & Taylor, L. O. (1999).** "Unbiased Value Estimates for Environmental Goods: A Cheap Talk Design for the Contingent Valuation Method." *American Economic Review*, 89(3), 649–665. DOI: `10.1257/aer.89.3.649` — `[METADATA-ONLY]` (`WTP-11`)
- **List, J. A. (2001).** "Do Explicit Warnings Eliminate the Hypothetical Bias in Elicitation Procedures? Evidence from Field Auctions for Sportscards." *American Economic Review*, 91(5), 1498–. DOI: `10.1257/aer.91.5.1498` — `[ABSTRACT-ONLY]` (`WTP-12`)
- **Carson, R. T., & Groves, T. (2007).** "Incentive and informational properties of preference questions." *Environmental and Resource Economics*, 37(1), 181–210. DOI: `10.1007/s10640-007-9124-5` — `[ABSTRACT-ONLY]` (`WTP-13`)
- **Carson, R. T., Groves, T., & List, J. A. (2014).** "Consequentiality: A Theoretical and Experimental Exploration of a Single Binary Choice." *Journal of the Association of Environmental and Resource Economists*. DOI: `10.1086/676450` — `[ABSTRACT-ONLY]` (`WTP-14`)
- **Penn, J. M., & Hu, W. (2021).** "The Extent of Hypothetical Bias in Willingness to Accept." *American Journal of Agricultural Economics*, 103(1), 126–141. DOI: `10.1111/ajae.12121` — `[ABSTRACT-ONLY]` (`WTP-15`)
- **Liu, P., & Tian, X. (2021).** "Downward Hypothetical Bias in the Willingness to Accept Measure for Private Goods: Evidence from a Field Experiment." *American Journal of Agricultural Economics*, 103(5), 1679–1699. DOI: `10.1111/ajae.12205` — `[ABSTRACT-ONLY]` (`WTP-16`)

### 3. Empirical evidence and contradictory findings
- **Large spread in WTP overstatement:**
  - **List & Gallet (2001)** (`WTP-06`; 29 studies, primarily environmental/experimental valuation) reported a mean median calibration factor of **~3.13** (widely cited as "roughly a factor of three"; note mean CF across min/median/max specifications reported in Little & Berrens 2004 replication table: 2.93 / 3.13 / 3.34).
  - **Murphy et al. (2005)** (`WTP-07`; 28 studies restricted to matching elicitation formats) found a markedly smaller, right-skewed distribution: **median CF = 1.35**, **mean CF = 2.60**.
  - **Schmidt & Bijmolt (2020)** (`WTP-10`; 77 studies, 47 papers, 115 effect sizes; 24,347 HWTP and 20,656 RWTP observations for *consumer goods*) found an **average hypothetical bias of 21%** — substantially smaller than non-market public-good ratios, though **higher** for higher-value products, specialty goods, and within-subject designs.
- **Contradiction on direct vs. indirect methods:** Contrary to common marketing folklore that choice-based conjoint eliminates HB better than open-ended questions, Schmidt & Bijmolt (2020) (`WTP-10`) found that **indirect methods overestimated real WTP significantly *more* than direct methods**.
- **Contradiction on "cheap talk" (explicit warnings):** Cummings & Taylor (1999) (`WTP-11`) showed cheap talk could align hypothetical and real choices. Yet List (2001) (`WTP-12`) found cheap talk **failed to eliminate HB** among experienced sportscard dealers (actual top bids USD 275 / USD 180 vs. hypothetical+cheap-talk USD 500 / USD 350 vs. hypothetical USD 600 / USD 400). Penn & Hu's (2019) (`WTP-09`) meta-analysis of 67 studies reconciled the mixed record: cheap talk reduces stated values by **~20% on average**, working best for public goods, with explicit budget/substitute reminders, and when underlying HB is large.
- **Contradiction on auctions & WTA:** Penn & Hu (2018) (`WTP-08`) found that, holding other factors constant, auctions did *not* reduce HB much relative to referendum votes, whereas choice experiments, cheap talk, consequentiality, and certainty follow-ups significantly contributed to reducing HB. For **WTA**, Penn & Hu (2021) (`WTP-15`; 86 records across 21 studies + honey field experiment) found *less* severe or null HB compared to WTP, challenging prior orthodoxy; Liu & Tian (2021) (`WTP-16`; livestock BDM field experiment in China) even documented **~12% *downward* HB** in WTA (hypothetical < consequential).

### 4. Replication limitations and boundary conditions
- **Do not apply a universal "divide by 3" rule:** Using List & Gallet's (2001) 3× ratio on everyday consumer goods severely under-predicts demand, while using Schmidt & Bijmolt's (2020) 21% benchmark on novel high-ticket B2B software or public goods risks massive over-prediction.
- **Inconsequentiality confound:** Carson & Groves (2007) (`WTP-13`) and Carson, Groves, & List (2014) (`WTP-14`) argue that purely hypothetical lab experiments lack incentive-compatible truth-telling; "bias" may reflect rational indifference or strategic signaling rather than cognitive error.
- **Cross-cultural variation:** Certainty follow-ups and cheap talk do not generalize uniformly across countries or income tiers.
- **Experience moderation:** Domain-experienced buyers behave differently from novices when given cheap-talk scripts (`WTP-12`).

### 5. Observable business indicators
- Unusually high stated purchase intent on unincentivized concept-test surveys paired with weak checkout/pilot conversion.
- Respondents praising "would-be" features or ESG/premium attributes with zero mention of **which existing budget line or tool** they would cut to pay for it.
- Large variance between *within-subject* price-ladder tests (where buyers anchor/perform consistency) and *between-subject* live landing-page pricing tests.
- Customers answering "definitely yes" on hypothetical upgrades, then selecting "none / keep current plan" when real credit-card authorization is required (echoing `WTP-21`).

### 6. Alternative rational explanations
- **Strategic bargaining (downward bias):** In B2B renewal/pricing surveys, rational buyers *understate* WTP to discourage sellers from raising prices (strategic bias, opposite sign to classic upward HB).
- **Budget-constraint omission:** Respondents may truthfully state standalone value (e.g., "worth USD 50/month") while forgetting competing obligations until actual checkout.
- **Warm glow / civic approval:** For sustainability, health, or cause-linked goods, respondents use surveys to express *moral support* rather than transactional WTP (`WTP-03`, `WTP-04`).
- **Ambiguous framing / missing outside options:** If a survey fails to show competing free or lower-cost substitutes, respondents implicitly value the concept against *no solution*.

### 7. Falsification conditions
- Hypothetical bias is **absent / falsified** for a specific instrument if a randomized split-sample test (identical offer, identical population, consequential real-payment arm vs. hypothetical arm) shows no economically or statistically meaningful difference between `HWTP` and `RWTP` (e.g., equivalence bound within ±5%–10%).
- Upward HB is **reversed** (strategic understatement) if live market clearing prices consistently exceed pre-launch survey WTP medians.

### 8. Practical decision rules
- **Design for consequentiality (never pure hypotheticals):** Frame valuation questions as single binary take-it-or-leave-it choices tied to a plausible product/price decision (`WTP-13`, `WTP-14`).
- **Combine ex-ante + ex-post safeguards if forced to survey:** Add a concise, neutral budget/substitute reminder (cheap talk, ~20% average reduction context from `WTP-09`) *plus* a certainty follow-up scale ("How certain are you that you would actually pay this price today?"), treating only top-box certain responses as likely buyers while monitoring for over-correction.
- **Apply category-matched uncertainty bands, not magic multipliers:** For ordinary private consumer goods, model at least a 20%–35% downside sensitivity relative to raw hypothetical WTP (`WTP-10` mean 21%, higher for specialty/high-value items); for novel B2B/public-good claims, test wide bands up to 2×–3× downward until real payment data arrive (`WTP-06`, `WTP-07`).
- **Run between-subject live tests before committing capex:** Replace multi-price hypothetical ladders with randomized between-subject live price exposure whenever ethically and legally permissible (respecting transparent pricing; no bait-and-switch).

### 9. Fictional positive example
**Company:** *PebbleGrid*, a fictional specialty cycling-accessory brand launching a GPS-integrated rear light.
- **Survey result:** An online concept survey (*n* = 400 cyclists, within-subject indirect conjoint) reports mean `HWTP` = **USD 160** per unit. Unit landed COGS + fulfillment = **USD 95**. Leadership projects gross profit of USD 65/unit (40.6% gross margin) on 2,000 units = **USD 130,000**.
- **Bias adjustment (specialty, high-value, indirect, within-subject):** Citing `WTP-10` (21% average HB, *greater* for specialty goods, high-value goods, and within-subject indirect designs), the pricing analyst runs a stress test at −25% and −35% `HWTP`:
  - At −25%: `RWTP` ≈ USD 120 → gross profit USD 25/unit × 2,000 = **USD 50,000**.
  - At −35%: `RWTP` ≈ USD 104 → gross profit USD 9/unit × 2,000 = **USD 18,000** (barely covers marketing CAC).
- **Live pre-order verification:** A transparent, refundable USD 15 deposit pre-order campaign priced at USD 159 converts at 1.1%; priced at USD 119 it converts at 4.4%. Accounting for HB prevented over-ordering 2,000 high-cost units at an unviable retail price.

### 10. Fictional counterexample
**Company:** *AlderCloud*, a fictional B2B dev-tools vendor surveying *existing enterprise IT directors* about an upcoming audit-log module.
- **Observation:** Surveyed mean `HWTP` = **USD 400/month**. Relying blindly on List & Gallet's (2001) 3× calibration factor (`WTP-06`), the VP of Product cuts the launch price to USD 135/month.
- **Outcome:** Inbound sales close rapidly with virtually zero price pushback, and win/loss interviews reveal competitors charge USD 450–USD 600/month.
- **Actual cause:** Existing B2B buyers answered *strategically* to anchor vendor pricing low (downward strategic bias), **not** upward hypothetical bias. Blindly applying an environmental-economics 3× haircut cost *AlderCloud* ~USD 300/month per account in foregone value capture.

### 11. Applicability across industries
- **Consumer apps, e-commerce, & specialty hardware:** High — `WTP-10` (21% mean, higher for specialty/high-value) is the closest empirical benchmark.
- **B2B SaaS / Enterprise:** Moderate-to-complex — upward HB dominates *early prospect discovery* and *non-budget-holding champions*, while downward strategic understatement appears in *procurement/renewal negotiations*.
- **Digital media / ESG / mission-driven goods:** Very high — warm-glow and social-desirability inflation push HB closer to public-good ratios (`WTP-06`, `WTP-07`).
- **Services (home, repair, B2B consulting):** Moderate-to-high — scope ambiguity inflates `HWTP` before written contract terms are visible.
- **Public sector / infrastructure:** Very high — core literature origin (`WTP-06`–`WTP-09`, `WTP-13`, `WTP-14`).
- **Emerging markets:** High, with cultural/sample caveats on mitigation effectiveness (e.g., certainty follow-ups can over-correct in some country samples).

### 12. Risks of misuse or double counting
- **Blindly applying a 3× haircut everywhere:** Confuses *non-market environmental surveys* (`WTP-06`) with *private consumer goods* (`WTP-10`) or *strategic B2B negotiations*.
- **Double counting:** Do not deduct both a "stated preference penalty" (Mechanism 1) and a "hypothetical bias haircut" (Mechanism 2) from the same estimate.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Overlaps with optimism bias, present bias, and social desirability.
  - *Workstream 2 (Organizational buying):* Low conversion of *surveyed* B2B buyers may reflect **Principal-agent problems** or **Buying committees**, not HB.
  - *Workstream 4 (Decision economics):* Spending a modest budget to eliminate HB via a live test is governed by **Expected value of information (EVSI)**; over-investing in elaborate lab auctions when a fast reversible pilot is cheaper wastes capital.

---

## 3. Reservation Prices

### 1. Scientific definition
In classical microeconomics and marketing, a buyer's **reservation price** (often used synonymously with point WTP) is the **maximum price** the buyer is willing to pay for one unit (or specified quantity) of a good or service—making the buyer indifferent between buying and retaining the money (`WTP-18`, `WTP-19`). To elicit it truthfully, **Becker, DeGroot, and Marschak (1964)** (`WTP-17`) designed the incentive-compatible **BDM mechanism**: the buyer states a bid *b*, a random price *p* is drawn from a distribution, and the buyer purchases at *p* (not *b*) if *b* ≥ *p*. More recent scholarship replaces the single-number model with two refinements:
1. **Reservation price as an interval/range** (`WTP-20`): bounded by a *floor* (100% purchase probability), *indifference* (50%), and *ceiling* (0%) reflecting quality and preference uncertainty.
2. **Comparative and situational WTP** (`WTP-22`): WTP modeled as a *distribution* constructed from customers, comparison sets, and purchase situations.

### 2. Primary academic sources with DOI or verified URL
- **Becker, G. M., DeGroot, M. H., & Marschak, J. (1964).** "Measuring Utility by a Single-Response Sequential Method." *Behavioral Science*, 9(3), 226–232. DOI: `10.1002/bs.3830090304` — `[METADATA-ONLY]` (`WTP-17`)
- **Wertenbroch, K., & Skiera, B. (2002).** "Measuring Consumers' Willingness to Pay at the Point of Purchase." *Journal of Marketing Research*, 39(2), 228–241. DOI: `10.1509/jmkr.39.2.228.19086` — `[METADATA-ONLY]` (`WTP-18`)
- **Jedidi, K., & Zhang, Z. J. (2002).** "Augmenting Conjoint Analysis to Estimate Consumer Reservation Price." *Management Science*, 48(10), 1350–1368. DOI: `10.1287/mnsc.48.10.1350.272` — `[ABSTRACT-ONLY]` (`WTP-19`)
- **Wang, T., Venkatesh, R., & Chatterjee, R. (2007).** "Reservation Price as a Range: An Incentive-Compatible Measurement Approach." *Journal of Marketing Research*, 44(2), 200–213. DOI: `10.1509/jmkr.44.2.200` — `[ABSTRACT-ONLY]` (`WTP-20`)
- **Miller, K. M., Hofstetter, R., Krohmer, H., & Zhang, Z. J. (2011).** "How Should Consumers' Willingness to Pay Be Measured? An Empirical Comparison of State-of-the-Art Approaches." *Journal of Marketing Research*, 48(1), 172–184. DOI: `10.1509/jmkr.48.1.172` — `[ABSTRACT-ONLY]` (`WTP-21`)
- **He, S., Anderson, E. T., & Rucker, D. D. (2024; online Aug 2023).** "Measuring Willingness to Pay: A Comparative Method of Valuation." *Journal of Marketing*, 88(3), 50–68. DOI: `10.1177/00222429231195564` — `[ABSTRACT-ONLY]` (`WTP-22`)

### 3. Empirical evidence and contradictory findings
- **BDM & point-of-purchase elicitation:** Wertenbroch & Skiera (2002) (`WTP-18`) popularized point-of-purchase BDM field elicitation as a practical alternative to open-ended surveys. Jedidi & Zhang (2002) (`WTP-19`) augmented conjoint analysis with an outside option to derive consumer-level reservation prices, simultaneously modeling *switching*, *cannibalization*, and *market expansion*.
- **Range vs. point reservation prices:** Wang, Venkatesh, & Chatterjee (2007) (`WTP-20`) proposed **ICERANGE** to elicit floor/indifference/ceiling reservation prices, showing that range width grows with *performance and preference uncertainty* and outperforms point-estimate benchmarks in predictive validity.
- **Method comparison vs. real purchases:** Miller et al. (2011) (`WTP-21`) compared open-ended (OE), choice-based conjoint (CBC), BDM, and incentive-aligned CBC (ICBC) against real purchase data (`REAL`). BDM and ICBC passed statistical/decision tests, *but* respondents were **more price-sensitive** and chose **"none" more often** under ICBC than under hypothetical CBC or even `REAL`! Strikingly, even when OE and CBC produced hypothetical bias in *levels*, they could still recover the right *demand curve shape and optimal pricing decisions*.
- **Situational relativity:** He, Anderson, & Rucker (2024) (`WTP-22`) demonstrated across 9 main studies (+4 Web Appendix studies) that WTP is inherently **comparative and situational**, not an immutable latent scalar stored in the buyer's head; their Comparative Method of Valuation (CMV) outperformed standard single-object measures when comparison sets shift.

### 4. Replication limitations and boundary conditions
- **BDM comprehension failure:** Buyers frequently misunderstand random-price draws in BDM (mistaking it for a conventional auction or bargaining game), which breaks theoretical incentive compatibility when WTP itself is uncertain.
- **Censored market observability:** Actual transactions only reveal *inequalities* — a purchase at *P* proves `RP ≥ P` (right-censored), and a non-purchase proves `RP < P` (left-censored), never the exact scalar `RP`.
- **Single-unit assumption:** Classical reservation price theory applies cleanly to single-unit discrete choices; multi-seat SaaS licenses, volume tiers, and bundles require separate marginal reservation-price curves for each incremental unit.
- **Endogenous reference shifts:** Showing a buyer a BDM price range or competitor table can *shift* the reservation price being measured (anchoring; see Mechanism 6).

### 5. Observable business indicators
- Sharp conversion cliffs ("dead zones") at specific price tiers or procurement-approval thresholds (e.g., USD 10,000 discretionary cap).
- Wide dispersion in closed-won vs. closed-lost deal sizes for identical SKUs, signaling heterogeneous reservation-price distributions across segments.
- Sales reps resorting to ad-hoc discounting to uncover buyers' hidden ceilings, creating noisy transaction-price scatter.
- Frequent "maybe / ask me next quarter" stalls in a mid-price band — consistent with a wide *uncertainty range* between floor and ceiling (`WTP-20`).

### 6. Alternative rational explanations
- **Budget/liquidity constraints (ability to pay ≠ willingness to pay):** A buyer's true valuation may exceed price while available cash or approved budget falls below price.
- **Procurement approval thresholds:** In B2B, an apparent reservation price of USD 24,999 is often a *governance threshold* (e.g., VP signature required at USD 25,000), not a valuation cliff (see Workstream 2: *Budget ownership*, *Procurement friction*).
- **Search and option value:** Rejecting a price today may reflect expected future discounts or a pending competitor quote rather than `RP < P`.

### 7. Falsification conditions
- A single-point reservation-price model is **falsified** for a segment if buyers exhibit stable probabilistic buying (e.g., buying 40%–60% of the time at the same price across repeated, randomized occasions without information changes), supporting a *range/distribution* (`WTP-20`, `WTP-22`) instead.
- A claimed segment reservation ceiling is **falsified** if a clean, randomized price step *above* that ceiling retains revenue- or gross-profit-maximizing conversion without elevated churn.

### 8. Practical decision rules
- **Think in distributions and intervals, never one "magic number":** Segment buyers by observable firmographics/use cases and estimate `Floor (near-certain buy)`, `Indifference (~50% buy)`, and `Ceiling (near-zero buy)` bands (`WTP-20`) alongside gross margin.
- **Optimize profit across the demand curve, not conversion at one price:** Using censored transaction data `(price_offered, bought∈{0,1})`, plot expected gross profit `Q(P) × (P − MC)` across candidate tiers.
- **Narrow buyer uncertainty to lift the floor:** Because wide `Floor–Ceiling` ranges reflect performance uncertainty (`WTP-20`), transparent trials, verified case outcomes, and clear SLAs narrow uncertainty and raise effective reservation prices without deceptive urgency.
- **Avoid unfair personalized price extraction:** Do not deploy opaque individualized surveillance pricing designed to extract 100% of every buyer's reservation price; it destroys perceived fairness and trust (`WTP-26`). Use transparent tiering/self-selection (good-better-best packaging) instead.

### 9. Fictional positive example
**Company:** *LoomDesk*, a fictional collaborative design tool evaluating a Pro tier price across **1,000 prospective SMB teams/month** (marginal serving cost `MC` = USD 5/team/month).
- **Observed randomized pricing test (between-subject, 250 teams per arm):**
  - At **USD 20/mo**: 50% buy (500 teams eq.) → Profit = 500 × (20 − 5) = **USD 7,500/mo**
  - At **USD 35/mo**: 36% buy (360 teams eq.) → Profit = 360 × (35 − 5) = **USD 10,800/mo**
  - At **USD 50/mo**: 22% buy (220 teams eq.) → Profit = 220 × (50 − 5) = **USD 9,900/mo**
  - At **USD 70/mo**: 10% buy (100 teams eq.) → Profit = 100 × (70 − 5) = **USD 6,500/mo**
- **Decision:** Rather than pricing at the sample median indifference point (~USD 20) or chasing high conversion, *LoomDesk* picks **USD 35/mo** (maximizing monthly gross profit at USD 10,800/mo) and explores a clearly differentiated Team tier at USD 60/mo only if higher-RP cohorts self-select on extra governance features.

### 10. Fictional counterexample
**Company:** *NorthStar Freight*, a fictional freight broker attempting to estimate customer reservation prices using a single BDM-inspired survey question sent to 80 shippers: *"Name the max per-load fee you would pay; a computer will pick a random fee and charge you if it's below your answer."*
- **Outcome:** 45% of respondents submit artificially low bids (USD 0–USD 10) or skip the survey. Leadership concludes reservation prices collapsed.
- **Actual cause:** Shippers did not understand the random-draw rule and rationally feared that stating a true ceiling would hand the broker leverage in *future* contract negotiations (violating BDM independence + comprehension). A follow-up check against actual spot-market loads showed median cleared fees of USD 140/load.

### 11. Applicability across industries
- **B2B SaaS & Enterprise:** High — multi-tier packaging works precisely because buyer reservation prices vary widely by team size, compliance risk, and workflow criticality.
- **E-commerce & consumer goods:** High — testable via clean A/B pricing or promo holdouts; `WTP-21` shows CBC/ICBC differences matter for launch pricing.
- **Digital media / events / ticketing:** Very high — finite capacity + heterogeneous fan WTP drives tiered transparent pricing.
- **Services & contracting:** High — buyers rarely know exact reservation prices upfront; `Floor–Ceiling` range framing (`WTP-20`) matches RFP negotiation reality.
- **Emerging markets:** High — liquidity and sachet/micro-tier pricing reflect low *cash-outlay* thresholds per transaction even when cumulative WTP over time is higher.

### 12. Risks of misuse or double counting
- **Treating WTP as a fixed intrinsic constant:** Ignores `WTP-22` — changing the comparison set (competitors, free tier, bundle) *creates* a different reservation price.
- **Confusing reservation price with *reference price*:** A buyer's *reference price* (Mechanism 6) is what they judge as "normal/fair" — they can judge a price "fair" yet still not buy (`RP < P`), or judge it "expensive" yet buy anyway (`RP ≥ P`).
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Endowment effect creates a wedge between buyer WTP and seller WTA.
  - *Workstream 2 (Organizational buying):* **Budget ownership** ceilings masquerade as individual reservation prices.
  - *Workstream 4 (Decision economics):* **Opportunity cost** of the next-best alternative sets the rational upper bound on a buyer's reservation price.

---

## 4. Price Sensitivity

### 1. Scientific definition
**Price sensitivity** measures the responsiveness of quantity demanded (or choice probability) to changes in price. Formally, **own-price elasticity of demand** is:

`ε = (%ΔQ) / (%ΔP) = (∂Q / ∂P) × (P / Q)`

Demand is **elastic** when `|ε| > 1` (price cuts raise revenue; price hikes cut revenue) and **inelastic** when `|ε| < 1` (price hikes raise revenue). Importantly, **brand-level (selective) elasticity**—which includes brand switching—is systematically much larger in magnitude than **primary/category-level elasticity** (`WTP-23`, `WTP-24`). In practitioner pricing research, survey-based **Van Westendorp Price Sensitivity Meter (PSM)** asks four direct threshold questions ("too cheap," "bargain," "getting expensive," "too expensive") to map acceptable price zones (`WTP-27`).

### 2. Primary academic sources with DOI or verified URL
- **Tellis, G. J. (1988).** "The Price Elasticity of Selective Demand: A Meta-Analysis of Econometric Models of Sales." *Journal of Marketing Research*, 25(4), 331–341. DOI: `10.1177/002224378802500401` — `[ABSTRACT-ONLY]` (`WTP-23`)
- **Bijmolt, T. H. A., van Heerde, H. J., & Pieters, R. G. M. (2005).** "New Empirical Generalizations on the Determinants of Price Elasticity." *Journal of Marketing Research*, 42(2), 141–156. DOI: `10.1509/jmkr.42.2.141.62296` — `[ABSTRACT-ONLY]` (`WTP-24`)
- **Mela, C. F., Gupta, S., & Lehmann, D. R. (1997).** "The Long-Term Impact of Promotion and Advertising on Consumer Brand Choice." *Journal of Marketing Research*, 34(2), 248–261. DOI: `10.1177/002224379703400205` — `[ABSTRACT-ONLY]` (`WTP-25`)
- **Kahneman, D., Knetsch, J. L., & Thaler, R. H. (1986).** "Fairness as a Constraint on Profit Seeking: Entitlements in the Market." *American Economic Review*, 76(4), 728–741. URL: `https://www.jstor.org/stable/1806070` — `[ABSTRACT-ONLY]` (`WTP-26`)
- **Huettermann, M., Haefliger, F., & Stallone, V. (2021).** "Video Production and Distribution Platform in Swiss Sports Teams: An Analysis of Acceptance and Willingness to Pay." *Frontiers in Sports and Active Living*, 3, 722043. DOI: `10.3389/fspor.2021.722043` — `[ABSTRACT-ONLY]` (`WTP-27`) *(empirical application + reliability critique citing Van Westendorp 1976 / Reinecke et al. 2009)*

### 3. Empirical evidence and contradictory findings
- **Meta-analytic brand elasticities:** Tellis (1988) (`WTP-23`) synthesized **367 price elasticities** and found a mean selective-demand elasticity of **−1.76**. Updating this with **1,851 price elasticities from 81 studies**, Bijmolt, van Heerde, & Pieters (2005) (`WTP-24`) found a mean of **−2.62** and reported that *sales* elasticities grew significantly larger in magnitude over four decades (whereas market-share and choice elasticities stayed roughly flat).
- **Methodological drivers & null findings:** Bijmolt et al. (2005) (`WTP-24`) demonstrated that accounting for **price endogeneity** strongly *increases* estimated elasticity magnitude (OLS underestimates sensitivity when firms raise prices during high-demand periods!). Strikingly, they also reported a **null result**: explicitly modeling consumer *heterogeneity* did not significantly shift mean elasticity estimates.
- **Dynamic elasticity — promotions train sensitivity:** Mela, Gupta, & Lehmann (1997) (`WTP-25`) analyzed 8¼ years of panel data for a packaged good and found consumers became *more* price- and promotion-sensitive over time as firms cut brand advertising and increased temporary price promotions.
- **Fairness constraint:** Kahneman, Knetsch, & Thaler (1986) (`WTP-26`) showed price sensitivity spikes when buyers judge a price change *unfair* (exploiting demand surges rather than passing through cost shocks); in their parallel labor vignette, 67% judged a 5% pay cut fair when business was poor vs. only 25% when business was profitable.
- **Van Westendorp interpretation caveat:** While widely used for novel tech without direct comps, peer-reviewed evaluations note that Van Westendorp PSM suffers from weak *reliability of interpretation* because multiple intersection points ("optimal price point," "indifference price point," acceptable range) can yield conflicting business recommendations (`WTP-27`).

### 4. Replication limitations and boundary conditions
- **CPG/scanner skew:** Both Tellis (1988) and Bijmolt et al. (2005) draw heavily on frequently purchased consumer packaged goods (short-term promotional price cuts, stock-up/pull-forward behavior, and store-level brand switching). Translating `−2.62` blindly to B2B SaaS annual renewals or enterprise contracts is invalid.
- **Short-run vs. long-run divergence:** Temporary discounts inflate *short-term* apparent elasticity via **pull-forward stockpiling** and *steal* from future full-price periods; long-run regular-price elasticity can be far smaller (or larger, if competitors match cuts or buyers switch platforms after contracts expire).
- **Non-constant elasticity:** Constant-elasticity log-log models (`ln Q = α + ε ln P`) break down across steep price steps, psychological thresholds, or zero-price boundaries (Mechanism 5).
- **Income & budget share:** Elasticity tends to be larger when the good consumes a larger share of the buyer's budget or when close substitutes are easily discoverable.

### 5. Observable business indicators
- Steep spikes in sales volume during discounting followed by post-promotion troughs ("forward buying" rather than true category expansion).
- Escalating share of revenue sold "on deal" / promo code, with eroding baseline full-price velocity.
- Rapid comparison shopping, coupon-extension activity, or RFP procurement bake-offs focusing almost exclusively on unit price.
- Sudden churn surges after modest, unannounced price increases relative to peer SaaS/media benchmarks.

### 6. Alternative rational explanations
- **Apparent low elasticity = high switching costs / lock-in:** Low churn after a price hike may reflect contractual lock-in, migration effort, or regulatory retraining (Workstream 2: *Switching costs*), not true indifference to price. Customers may churn *silently* at the next major renewal cycle.
- **Apparent high elasticity = poor value differentiation:** When two products are indistinguishable, rational buyers sort purely by price (`ε` approaches very high negative values).
- **Composition shift:** A price cut can attract low-retention, high-support-cost cohorts that mimic elastic volume growth while destroying net LTV.

### 7. Falsification conditions
- The hypothesis "buyers are too price-sensitive to raise price" is **falsified** if a controlled price increase (e.g., +10% on new cohorts or clean A/B test) meets the **profit break-even volume threshold**:

  `Break-even %ΔQ = −ΔP / (P₀ − MC + ΔP)`

  i.e., if actual unit volume falls by *less* than that threshold (and cohort retention/CAC do not deteriorate).
- The hypothesis "a discount drives profitable growth" is **falsified** if unit lift falls below the discount break-even formula `m / (m − d) − 1` (where `m` = gross margin fraction, `d` = discount fraction), netting out post-promo dips and cannibalization.

### 8. Practical decision rules
- **Always evaluate *profit* elasticity, not revenue elasticity:** Elastic demand (`|ε| > 1`) means discounts raise *revenue*, **never** that they automatically raise *gross profit*. At a 40% gross margin (`m = 0.40`), a 10% discount (`d = 0.10`) requires `0.40 / (0.40 − 0.10) − 1 = +33.3%` extra unit volume just to *break even* on gross profit (excluding fulfillment/support costs).
- **Separate acquisition, renewal, and expansion elasticities:** Measure them separately rather than using one blended `ε`.
- **Use disciplined price-change communication:** Explain genuine cost or capability drivers clearly; avoid exploiting temporary emergency demand spikes (`WTP-26`).
- **Protect long-run price integrity:** Limit ad-hoc discounting that trains buyers to wait for deals (`WTP-25`).

### 9. Fictional positive example
**Company:** *RoastMetric*, a fictional specialty coffee subscription box.
- **Baseline:** Price `P₀` = **USD 50/box**, unit variable cost `MC` = **USD 30/box** (gross margin `m` = 40%, unit gross profit = **USD 20**), volume `Q₀` = **1,000 boxes/mo** → Gross profit = **USD 20,000/mo**.
- **Proposed move:** Cut price **10%** (`d = 0.10`) to **USD 45/box** (new unit gross profit = USD 15), assuming category elasticity `ε = −2.0`.
- **Check:** At `ε = −2.0`, a 10% price cut lifts volume roughly `+20%` (`1,200` boxes).
  - Revenue rises: 1,200 × USD 45 = **USD 54,000** vs. USD 50,000 (+8% — looks like a win!).
  - **Gross profit falls:** 1,200 × USD 15 = **USD 18,000** vs. USD 20,000 (**−10% profit loss!**).
  - Break-even lift needed: `0.40 / (0.40 − 0.10) − 1 = +33.3%` (1,334 boxes, requiring ~−3.3× arc elasticity).
- **Decision:** Reject the permanent 10% cut; retain USD 50/box.

### 10. Fictional counterexample
**Company:** *CloudVault*, a fictional B2B backup SaaS.
- **Historical regression:** Analyst regresses past monthly signups against average realized price per seat and finds `ε = +0.4` (apparently *positive* — raising price appears to increase demand!).
- **Actual cause:** **Price endogeneity** (`WTP-24`) — *CloudVault* only removed discounts and raised list prices during peak Q4 compliance-audit demand and after major enterprise feature launches. Using an uninstrumented historical correlation confuses *demand shocks* with *price sensitivity*, risking a catastrophic hike during a slow quarter.

### 11. Applicability across industries
- **CPG / retail / e-commerce:** Very high — direct match to `WTP-23`, `WTP-24`, `WTP-25`.
- **B2B SaaS:** High, with major nuance — *SMB self-serve* behaves closer to elastic consumer SaaS, while *entrenched enterprise core systems* show low short-run elasticity but nonlinear multi-year RFP switching.
- **Digital media / streaming:** High — low switching costs amplify cross-platform sensitivity.
- **Healthcare / regulated necessities:** Low short-run primary elasticity, high policy/fairness scrutiny (`WTP-26`).
- **Labor / field ops services:** Moderate-to-high for commodity tasks; low for certified, SLA-bound, mission-critical work.
- **Emerging markets:** Very high — tight disposable-income constraints elevate sensitivity to upfront ticket size.

### 12. Risks of misuse or double counting
- **Revenue-vs.-margin illusion:** Treating `|ε| > 1` as a blanket green light for discounting.
- **Ignoring endogeneity:** Estimating elasticity from observational promo calendars without exogenous variation or instrumental variables (`WTP-24`).
- **Double counting with Mechanism 6 (*Reference pricing*):** If a regression already estimates separate `Price > Ref` and `Price < Ref` slopes, do not add a separate "elasticity penalty" on top.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Perceived fairness (`WTP-26`) and loss aversion around anchors distort local elasticity.
  - *Workstream 2 (Organizational buying):* Low apparent elasticity can disguise **Switching costs** or **Principal-agent problems** (buyer isn't spending own money).
  - *Workstream 4 (Decision economics):* **Marginal decision analysis** uses contribution margin `(P − MC)` and `ε` jointly to evaluate price moves.

---

## 5. Free Alternatives

### 1. Scientific definition
**Free alternatives** encompass both (a) **zero-price offers** directly evaluated against arbitrarily low positive prices — the **zero-price effect (ZPE)** where demand jumps discontinuously when price drops from *ε* > 0 to 0 (`WTP-28`), and (b) **competing zero-priced substitutes** (open-source software, ad-supported platforms, "free" tiers in freemium models, pirated/free content, or manual DIY status quo). Recent scholarship shows zero price is *psychologically special* in **both directions**: it raises positive affect (`WTP-28`), triggers **cognitive scrutiny of incidental non-monetary costs** (`WTP-29`), and activates **social norms** rather than pure market norms (`WTP-30`).

### 2. Primary academic sources with DOI or verified URL
- **Shampanier, K., Mazar, N., & Ariely, D. (2007).** "Zero as a Special Price: The True Value of Free Products." *Marketing Science*, 26(6), 742–757. DOI: `10.1287/mksc.1060.0254` — `[ABSTRACT-ONLY]` (`WTP-28`)
- **Fan, X., Cai, F. C., & Bodenhausen, G. V. (2022).** "The boomerang effect of zero pricing: when and why a zero price is less effective than a low price for enhancing consumer demand." *Journal of the Academy of Marketing Science*, 50(3), 521–537. DOI: `10.1007/s11747-022-00842-1` (PMCID: `PMC8852885`) — `[VERIFIED-LIVE]` (`WTP-29`)
- **Zhang, X., Lane, T., & Grisolía, J. M. (2026).** "The role of social norms in zero price effects." *Experimental Economics*, 28(5), 1101–1122. DOI: `10.1017/eec.2026.10045` — `[ABSTRACT-ONLY]` (`WTP-30`)
- **Rietveld, J. (2018).** "Creating and capturing value from freemium business models: A demand-side perspective." *Strategic Entrepreneurship Journal*, 12(2), 171–193. DOI: `10.1002/sej.1279` — `[ABSTRACT-ONLY]` (`WTP-31`)
- **Boudreau, K. J., Jeppesen, L. B., & Miric, M. (2022).** "Competing on freemium: Digital competition with network effects." *Strategic Management Journal*, 43(7), 1374–1401. DOI: `10.1002/smj.3366` — `[ABSTRACT-ONLY]` (`WTP-32`)
- **Tyrväinen, O., & Karjaluoto, H. (2024).** "Willingness to pay for freemium services: Addressing the differences between monetization strategies." *International Journal of Information Management*, 77, 102787. DOI: `10.1016/j.ijinfomgt.2024.102787` — `[ABSTRACT-ONLY]` (`WTP-33`)

### 3. Empirical evidence and contradictory findings
- **Classic positive ZPE:** Shampanier, Mazar, & Ariely (2007) (`WTP-28`) documented a sharp preference flip in a classic chocolate experiment: when Lindt truffles were 15¢ and Hershey's Kisses were 1¢, **73% chose Lindt**; reducing *both* prices by 1¢ (Lindt 14¢, Hershey's **free**) flipped choice to **69% Hershey's / 31% Lindt**.
- **The "boomerang" contradiction (incidental costs):** Fan, Cai, & Bodenhausen (2022) (`WTP-29`; 5 studies including **3,502 K–12 after-school classes** in China) proved that zero pricing *reverses* when **incidental non-monetary costs** (e.g., commute time, effort, physical risk) are high. For *online* classes (low incidental cost), demand declined linearly with price (`b = −1.63e-3, p = .003`). For *offline* classes (high commute cost), price had an **inverted-U** shape (`linear b = 4.85e-3, p < .001; quadratic b = −8.01e-5, p < .001`) — dropping to zero *lowered* sign-ups compared to a low nonzero price! Excluding the 1,082 zero-priced classes eliminated the quadratic curve (`p = .483`).
- **Social-norm reversal on quantity:** Zhang, Lane, & Grisolía (2026) (`WTP-30`; online norm-elicitation *n* = 577 + natural field experiment in China) found zero pricing **increased the share of people taking something** *but* **reduced average quantity taken per taker**, because taking high quantities of free goods is judged less socially appropriate than taking them at 1 cent.
- **Freemium value-capture contradictions:**
  - Rietveld (2018) (`WTP-31`) showed in video games that freemium versions can be *less used* and generate *lower revenues* than single-price premium versions unless offset by ads, network effects, or lower costs.
  - Boudreau, Jeppesen, & Miric (2022) (`WTP-32`) exploited Apple's Game Center rollout as a natural experiment and found stronger network effects amplified revenues **only for market leaders using freemium** — *not* for followers!
  - Tyrväinen & Karjaluoto (2024) (`WTP-33`; meta-analysis of 55 studies + 15 interviews) found functional, hedonic, social, and price value derived from a free tier predict WTP *mediated by trust* in the provider, moderated by monetization model (feature-gating vs. virtual items).
- **B2B non-replication:** Note that at least one peer-reviewed B2B survey experiment on multi-component online mobile services (Swedish hauler managers, *n* = 113; secondary search record, not registered as a primary verified row) failed to detect any zero-price effect, suggesting B2B buyers are less swayed by "free" tags than B2C shoppers.

### 4. Replication limitations and boundary conditions
- **Small stakes in classic lab demos:** 1¢ vs. 0¢ chocolate choices exaggerate affective pull compared to enterprise software involving multi-year integration costs.
- **Hidden costs of "free":** In software and services, free alternatives (open source, Excel, free AI tiers) are *never* zero-total-cost: they carry **setup, maintenance, security, compliance, and cognitive-load costs** (incidental costs in `WTP-29`).
- **Leader asymmetry:** Freemium works systematically better for incumbents/leaders with strong network effects (`WTP-32`) than for niche entrants.
- **No-universal conversion rate:** Free-to-paid conversion varies sharply by product type, monetization gate, trust, and platform (`WTP-33`).

### 5. Observable business indicators
- Massive free-tier signups paired with stagnant activation or <1% paid conversion ("tourists" consuming support/infra cost).
- Prospects repeatedly citing spreadsheets, open-source tools, or free tiers of incumbent platforms as their "main competitor."
- Free trial/seminar registration spikes followed by steep no-show rates when attendance requires real time/commute effort (`WTP-29`).
- Customers downgrading to free tiers while retaining core workflow outputs ("good enough" free parity).

### 6. Alternative rational explanations
- **Rational "good-enough" substitution:** A buyer choosing a free open-source or built-in tool over a paid SaaS may be rationally trading *slightly lower polish* for *zero cash outlay* — especially when the marginal benefit of paid features is below price.
- **Low trust / uncertain product quality:** Buyers choose free first to *sample* quality and verify fit before risking cash (`WTP-33`).
- **Zero-budget authority:** End users with no corporate credit card can only adopt USD 0 tools regardless of perceived ROI (Workstream 2: *Budget ownership*).

### 7. Falsification conditions
- The hypothesis "our free tier is cannibalizing paid demand" is **falsified** if introducing or tightening a paywall (removing the free tier in a clean cohort test) causes total paid revenue + expected LTV to *drop* rather than rise, accounting for lower organic acquisition and weaker network effects.
- The hypothesis "free boosts top-of-funnel conversion" is **falsified** if a nominal, transparent low fee (e.g., USD 10 refundable seat fee or USD 5 workshop ticket) yields *higher* completed attendance/activation than USD 0 (`WTP-29`).

### 8. Practical decision rules
- **Price against the buyer's *incidental-cost-adjusted* free alternative:** Quantify the total cost of the "free" substitute (time, maintenance, error risk, compliance exposure, integrations) — not USD 0.
- **Avoid pure USD 0 when incidental effort/risk is high:** For in-person workshops, complex onboarding, or high-commitment pilots, test a modest transparent fee (or refundable commitment deposit) to avoid the boomerang effect (`WTP-29`).
- **Deploy freemium selectively:** Favor freemium *only* when (a) marginal serving cost for free users is near zero, (b) free users generate real network effects, content, or word-of-mouth for a leading/defensible product (`WTP-32`), and (c) the free-to-paid upgrade trigger aligns with high-trust *incremental* value (`WTP-33`) rather than artificial annoyance.
- **No dark-pattern "free":** Never hide mandatory credit-card auto-conversion traps or buried cancellation flows behind "free" headlines.

### 9. Fictional positive example
**Company:** *CivicData*, a fictional SMB bookkeeping firm offering tax-prep readiness workshops.
- **Problem:** Free 2-hour *in-person* workshops drew 120 RSVPs per event but only 22% showed up (26 attendees), leaving instructors underutilized and catering wasted.
- **Mechanism (`WTP-29`):** Attendees bore high incidental costs (45-min commute + evening family time) and heavily scrutinized whether a "free" event was worth the trip.
- **Intervention:** Switch from USD 0 to a transparent **USD 15 ticket** (clearly credited toward optional bookkeeping services, no obligation).
- **Result:** RSVPs drop to 65, *actual attendance rises to 48 (74% show-up rate)*, and post-workshop qualified consultations double from 4 to 9. Net revenue from tickets alone (65 × USD 15 = USD 975) covers room/catering costs while overcoming the zero-price boomerang.

### 10. Fictional counterexample
**Company:** *ClipForge*, a fictional B2B podcast-editing SaaS facing a free open-source desktop editor.
- **Assumption:** Leadership blames the "irrational zero-price effect" for losing mid-market agency deals to the free open-source app and slashes its price from USD 120/mo to USD 19/mo.
- **Outcome:** Conversion barely improves, and gross profit collapses.
- **Actual cause:** Win/loss interviews show agencies did *not* fall for an irrational "free" glow — they needed **local offline file storage** for NDA client audio, which *ClipForge*'s cloud-only app violated regardless of price. The free tool beat *ClipForge* on a **functional/compliance requirement**, not ZPE.

### 11. Applicability across industries
- **Consumer apps / gaming / SaaS:** Very high — freemium and network effects directly apply (`WTP-31`, `WTP-32`, `WTP-33`).
- **Digital media / news:** Very high — abundant free ad-supported/social substitutes anchor expectations near zero (`WTP-47`).
- **Education / events / healthcare outreach:** High — *incidental time/risk costs* create genuine boomerang risks (`WTP-29`).
- **Enterprise B2B:** Lower affective ZPE, *high* rational substitution pressure from free bundled suites (e.g., platform-bundled productivity tools) and open-source infrastructure.
- **Field ops / services:** Low pure ZPE; high scrutiny of hidden time/downtime costs.
- **Emerging markets:** High adoption of free/ad-supported apps due to tight cash budgets; monetization often relies on micro-transactions, telco bundles, or indirect ads.

### 12. Risks of misuse or double counting
- **Equating "free" with "zero cost":** Ignoring hosting, LLM API inference costs, and support burden for free users (especially fatal in AI products!).
- **Assuming freemium always beats paid-only:** Contradicted by `WTP-31` and follower asymmetry in `WTP-32`.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Overlaps with **status quo bias** (free default option appearing overly attractive relative to paid interventions) and **mental accounting**.
  - *Workstream 2 (Organizational buying):* Free open-source tools bypass **Procurement friction** and **Budget ownership** gates.
  - *Workstream 4 (Decision economics):* Serving free users only makes sense if their marginal cost is below the expected option/network value they generate (**Marginal decision analysis**).

---

## 6. Reference Pricing

### 1. Scientific definition
A **reference price** is the benchmark price against which buyers evaluate an observed price as a perceived *gain* (discount: `P < Ref`) or *loss* (surcharge/hike: `P > Ref`). Research distinguishes two forms (`WTP-36`, `WTP-38`):
- **Internal reference price (IRP):** A memory-based anchor shaped by past prices paid, promotional history, or perceived "fair" price.
- **External reference price (ERP):** A stimulus-based anchor present in the purchase environment (e.g., competitor prices on a comparison page, manufacturer's suggested retail price, or adjacent tiers on a pricing table).

In prospect-theory demand models, buyers often display **asymmetric response**: demand drops more steeply when `P > Ref` ("loss") than it rises for an equal-sized `P < Ref` ("gain") (`WTP-34`, `WTP-35`).

### 2. Primary academic sources with DOI or verified URL
- **Putler, D. S. (1992).** "Incorporating Reference Price Effects into a Theory of Consumer Choice." *Marketing Science*, 11(3), 287–309. DOI: `10.1287/mksc.11.3.287` — `[ABSTRACT-ONLY]` (`WTP-34`)
- **Hardie, B. G. S., Johnson, E. J., & Fader, P. S. (1993).** "Modeling Loss Aversion and Reference Dependence Effects on Brand Choice." *Marketing Science*, 12(4), 378–394. DOI: `10.1287/mksc.12.4.378` — `[METADATA-ONLY]` (`WTP-35`)
- **Kalyanaram, G., & Winer, R. S. (1995).** "Empirical Generalizations from Reference Price Research." *Marketing Science*, 14(3_supplement), G161–G169. DOI: `10.1287/mksc.14.3.G161` — `[METADATA-ONLY]` (`WTP-36`)
- **Bell, D. R., & Lattin, J. M. (2000).** "Looking for Loss Aversion in Scanner Panel Data: The Confounding Effect of Price Response Heterogeneity." *Marketing Science*, 19(2), 185–200. URL: `https://ideas.repec.org/a/inm/ormksc/v19y2000i2p185-200.html` — `[ABSTRACT-ONLY]` (`WTP-37`)
- **Mazumdar, T., Raj, S. P., & Sinha, I. (2005).** "Reference Price Research: Review and Propositions." *Journal of Marketing*, 69(4), 84–102. DOI: `10.1509/jmkg.2005.69.4.84` — `[METADATA-ONLY]` (`WTP-38`)
- **Bruno, H. A., Che, H., & Dutta, S. (2012).** "Role of Reference Price on Price and Quantity: Insights from Business-to-Business Markets." *Journal of Marketing Research*, 49(5), 640–654. DOI: [10.1509/jmr.09.0334](https://doi.org/10.1509/jmr.09.0334) — `[ABSTRACT-ONLY]` (`WTP-39`)
- **Neumann, N., & Böckenholt, U. (2014).** "A Meta-analysis of Loss Aversion in Product Choice." *Journal of Retailing*, 90(2), 182–197. URL: `https://ideas.repec.org/a/eee/jouret/v90y2014i2p182-197.html` — `[ABSTRACT-ONLY]` (`WTP-40`)

### 3. Empirical evidence and contradictory findings
- **Classic asymmetric response:** Putler (1992) (`WTP-34`) formalized reference-price effects inside consumer choice theory and tested it on weekly Southern California retail egg sales, finding consumers were **2.5× more responsive** to price increases *above* the reference price than to comparable decreases below it. Hardie, Johnson, & Fader (1993) (`WTP-35`) and Kalyanaram & Winer (1995) (`WTP-36`) reinforced reference-price and loss-aversion effects across CPG brand choice.
- **Major econometric challenge (Bell & Lattin, 2000):** `WTP-37` re-analyzed scanner panel data for refrigerated orange juice plus **11 additional product categories** and showed that failing to control for **price-response heterogeneity** artificially *biases estimates toward finding loss aversion*! Once heterogeneity was accounted for, estimated loss aversion became **lower and frequently nonsignificant** (and smaller/insignificant in "sticker shock" models).
- **Meta-analytic reconciliation:** Neumann & Böckenholt (2014) (`WTP-40`; 33 studies, 109 observations of loss aversion in random-utility brand choice models) confirmed that loss aversion exists on average in product choice *but varies heavily* by category, reference-point mechanism, and model specification (with secondary literature citing a lower sensitivity benchmark of `λ ≈ 1.49` vs. the classic `2.0`).
- **B2B field validation:** Extending beyond groceries, Bruno, Che, & Dutta (2012) (`WTP-39`) modeled industrial B2B transactions and found: (1) reference-price effects shape *both* quantity purchased and negotiated transaction price, (2) business buyers react asymmetrically to increases vs. decreases, and (3) **salespeople hold their own reference prices** affecting negotiated outcomes—with longer customer–salesperson experience potentially *exacerbating* loss aversion.

### 4. Replication limitations and boundary conditions
- **Reference-point identification:** Analysts cannot directly observe whether a buyer anchors on *last price paid*, *lowest promo price seen*, *average category price*, or a *competitor's list price* (`WTP-38`). Guessing the wrong anchor fabricates spurious asymmetry.
- **Heterogeneity confound:** Unmodeled differences in buyer price sensitivity mimic reference-dependent loss aversion (`WTP-37`).
- **B2C vs. B2B negotiation:** In B2B, both buyer and seller bring institutional reference prices (historical contract value, internal margin targets) — so reference pricing cuts both ways (`WTP-39`).
- **Frequency of purchase:** Internal memory-based anchors decay rapidly for infrequent, one-off purchases (e.g., enterprise ERP once per 7 years), shifting weight toward external anchors.

### 5. Observable business indicators
- Outsized backlash and churn after raising legacy customers' price by 10% even though *new* customers convert smoothly at that exact higher price.
- Sales reps anchoring on last year's discounted deal value instead of current list pricing (`WTP-39`).
- Deep, frequent promotions lowering customers' expected "real price," reducing full-price conversion between promos (`WTP-25`, `WTP-36`).
- Category-framing anchors: buyers comparing a USD 500/mo AI workflow tool to a USD 20/mo generic chatbot subscription (wrong ERP!) rather than a USD 4,000/mo contractor salary.

### 6. Alternative rational explanations
- **Rational expectation of future discounts:** Skipping full price after frequent sales can reflect *forward-looking waiting* for the next sale, not psychological reference aversion.
- **Stockpiling / pantry-loading:** For storable goods, buying more on sale and less right after a hike produces asymmetric-looking demand slopes with zero loss aversion.
- **Informational quality signaling:** Buyers may rationally treat a competitor's high list price or steep discount as a *signal* of hidden quality or distress.
- **Budget-line anchoring (institutional):** Corporate procurement caps renewal uplifts (e.g., CPI or ≤5% YoY) as an internal cost-control policy, mimicking individual reference loss aversion.

### 7. Falsification conditions
- Reference-price asymmetry is **falsified** for a given segment/price change if, after controlling for buyer heterogeneity (`WTP-37`) and stockpiling/waiting, upward and downward price moves of equal magnitude yield symmetric unit-volume slopes (i.e., `|β_loss| ≈ |β_gain|`).
- An assumed *external* reference anchor is **falsified** if changing that displayed comparator (while keeping real product terms honest and constant) fails to shift buyer price judgments or conversion.

### 8. Practical decision rules
- **Anchor on honest economic comparators (category reframing, never deceptive MSRP):** Help buyers compare your offer against the *actual* substitute cost they already incur (e.g., labor hours, downtime, incumbent license + maintenance) rather than leaving them to anchor on an unrelated low-cost category.
- **Protect legacy reference points during repricing:** Use transparent grandfathering, phased step-ups, or new value-tier separation rather than abrupt unannounced increases on existing cohorts.
- **Ban fake "strikethrough" / phantom reference prices:** Fabricated list prices violate consumer-protection laws (e.g., FTC/EU Omnibus Directive rules) and destroy long-term trust once discovered.
- **Audit sales-rep reference prices in B2B:** Because reps internalize past discounts (`WTP-39`), track *realized price vs. list* by rep and require clear value-based justification for discounts rather than letting old promos set permanent floors.

### 9. Fictional positive example
**Company:** *GridWatch*, a fictional industrial sensor-monitoring SaaS preparing to launch a preventive-maintenance tier.
- **Problem:** Positioned as "Dashboard Analytics Software," prospects mentally anchored on general BI dashboards costing **USD 40/user/mo** and balked at **USD 400/site/mo**.
- **Mechanism:** External reference-price mismatch (`WTP-38`) — wrong comparison category.
- **Transparent reframing:** *GridWatch* replaces generic dashboard copy with factual engineering comparisons against customers' existing *preventive-inspection maintenance cost* (avg. USD 1,800/site/mo for manual quarterly checks + unplanned outages). Price stays USD 400/site/mo; nothing is fabricated.
- **Outcome:** Win rate rises from 11% to 26% because procurement evaluates USD 400/site/mo against the actual operational alternative (USD 1,800) rather than an unrelated USD 40 BI seat.

### 10. Fictional counterexample
**Company:** *FreshCrate*, a fictional grocery-delivery app claiming "loss aversion around reference prices" after a 15% price increase on organic eggs dropped sales 35%, while an earlier 15% discount lifted sales only 14%.
- **Actual cause:** Re-analysis controlling for customer segments (`WTP-37`) reveals **heterogeneity confounding**: budget-sensitive families (high elasticity) switched to a nearby supermarket immediately at the higher price, whereas loyal high-income urban subscribers (low elasticity) stayed unaffected. Meanwhile, the earlier 15% promo coincided with freezer stock-outs at rivals. It was *customer-mix heterogeneity* and rival stock-outs, not a uniform 2.5× individual loss-aversion kink.

### 11. Applicability across industries
- **Retail / CPG / e-commerce:** Very high — core domain of scanner-panel studies (`WTP-34`–`WTP-37`), though heterogeneity controls are mandatory.
- **B2B SaaS / Enterprise:** Very high — historical renewal prices and salesperson memory (`WTP-39`) strongly govern negotiated ACV.
- **Consumer apps / AI tools:** Very high — USD 20/mo generic LLM tiers act as a powerful external reference anchor across software categories (see Mechanism 7).
- **Services & agencies:** High — hourly billing anchors buyers to time-inputs rather than business outcomes.
- **Emerging markets:** High — volatile inflation constantly destabilizes memory-based internal reference prices, pushing buyers toward real-time external price checks.

### 12. Risks of misuse or double counting
- **Fabricated / inflated decoy pricing:** Manipulative anchoring backfires legally and reputationally.
- **Double counting with *Loss aversion* (WS1) and *Price sensitivity* (WS3 #4):** Reference-price asymmetry *is* the pricing manifestation of loss aversion around a price anchor; do not stack them as two independent causal multipliers.
- **Ignoring `WTP-37` heterogeneity:** Attributing segment composition shifts to universal buyer psychology.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Directly tied to **loss aversion**, **anchoring**, and **framing effects**.
  - *Workstream 2 (Organizational buying):* **Budget ownership** historical line-items function as institutional reference anchors.
  - *Workstream 4 (Decision economics):* Past prices paid are *historical anchors*, whereas **Sunk versus avoidable costs** dictate they must not distort forward-looking resource allocation.

---

## 7. AI-Driven Commoditization

> **⚠️ Evidence-Maturity Flag (Strict Honesty):** Academic research on **AI-driven commoditization of software, SaaS, and knowledge-service pricing** is **emerging and incomplete**.
> - **Peer-reviewed evidence (`WTP-41`–`WTP-44`)** rigorously documents *task productivity gains*, *skill/quality compression*, *short-term freelance demand/earnings drops*, and *AI-disclosure trust penalties*.
> - **Working papers (`WTP-45`, `WTP-46`)** — *NOT yet peer-reviewed* — provide the closest direct evidence on consumer AI **pricing power/substitutability** (`WTP-45`) alongside a striking **null result** on aggregate labor earnings/hours (`WTP-46`).
> - **Major evidence gap:** We found **no mature peer-reviewed longitudinal meta-analysis** directly quantifying multi-year enterprise B2B SaaS seat-price compression or ARPU collapse caused by generative AI. Claims of "SaaS is dead" or "all software drops to USD 0 marginal cost" remain **industry conjecture, not settled empirical fact**.

### 1. Scientific definition
**AI-driven commoditization** occurs when generative AI and foundation models sharply lower the marginal cost and skill barrier required to produce a previously differentiated cognitive output or software workflow—shifting supply toward close substitutes, compressing quality/price premiums between top and median providers, and eroding sellers' pricing power (`WTP-41`, `WTP-42`, `WTP-45`). In economic terms, it operates through three distinct channels:
1. **Supply/cost compression:** Lowering the expertise needed for baseline artifacts (code, copy, design, support scripts), flattening performance dispersion (`WTP-42`).
2. **Close substitutability & low switching costs:** Consumers/buyers treating competing AI providers as near-interchangeable commodities (`WTP-45`).
3. **Origin/trust signaling distortion:** Disclosing AI involvement can trigger legitimacy-driven trust penalties in human/creative contexts (`WTP-44`), compressing willingness to pay for AI-labeled artifacts.

### 2. Primary academic sources with DOI or verified URL
- **Hui, X., Reshef, O., & Zhou, L. (2024).** "The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market." *Organization Science*, 35(6), 1977–1989. DOI: `10.1287/orsc.2023.18441` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-41`)
- **Brynjolfsson, E., Li, D., & Raymond, L. (2025).** "Generative AI at Work." *The Quarterly Journal of Economics*, 140(2), 889–942. DOI: `10.1093/qje/qjae044` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-42`)
- **Noy, S., & Zhang, W. (2023).** "Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence." *Science*, 381(6654), 187–192. DOI: `10.1126/science.adh2586` — **Peer-reviewed** — `[METADATA-ONLY]` (`WTP-43`)
- **Schilke, O., & Reimann, M. (2025).** "The transparency dilemma: How AI disclosure erodes trust." *Organizational Behavior and Human Decision Processes*, 188, 104405. DOI: `10.1016/j.obhdp.2025.104405` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-44`)
- **Egan, M. L., Russel, D., Shi, C., & Yao, V. (2026).** "Competition in Generative AI: Evidence from Consumer Demand." *NBER Working Paper* No. 35953 (October 2026). DOI: `10.3386/w35953` — **Working paper (not peer-reviewed)** — `[VERIFIED-LIVE]` (`WTP-45`)
- **Humlum, A., & Vestergaard, E. (2025; rev. March 2026).** "Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI" *(earlier title: "Large Language Models, Small Labor Market Effects")*. *NBER Working Paper* No. 33777. DOI: `10.3386/w33777` — **Working paper (not peer-reviewed)** — `[ABSTRACT-ONLY]` (`WTP-46`)

### 3. Empirical evidence and contradictory findings
- **Direct evidence of freelance/artifact commoditization (peer-reviewed):** Hui, Reshef, & Zhou (2024) (`WTP-41`) studied online freelance labor markets after LLM and image-AI releases, finding negative short-term shocks to both job volume and total compensation in exposed categories. Strikingly, **high-quality / top-rated freelancers were disproportionately hurt** — consistent with quality-premium compression rather than only bottom-end displacement.
- **Skill-gap compression (peer-reviewed):** Brynjolfsson, Li, & Raymond (2025) (`WTP-42`; staggered rollout across **5,172 customer-support agents**) found AI assistance boosted issues resolved per hour by **15% on average**, with the **largest gains among less experienced and lower-skilled agents** (speed *and* quality up), while the most experienced agents saw small speed gains and *slight quality declines*. Noy & Zhang (2023) (`WTP-43`) similarly examined experimental productivity effects of generative AI in writing tasks.
- **Direct consumer AI pricing-power evidence (working paper):** Egan et al. (2026) (`WTP-45`; **174 million consumers and 114 billion credit/debit transactions** in the U.S.) found that as of April 2026:
  - Only **~2.9%** of U.S. consumers pay for ≥1 major generative AI service (nearly all on basic plans **≤USD 30/month**).
  - **Multihoming is falling** as capabilities converge (e.g., Anthropic users also paying for OpenAI fell from 44% in June 2024 to 28% in April 2026).
  - **Annual retention is low (20%–45%)** across major providers, and switching spikes around major model releases.
  - Structural estimation indicates consumers are **highly price-sensitive** and treat AI services as **increasingly close substitutes**, constraining providers' pricing power absent substantial differentiation.
- **AI disclosure trust penalty (peer-reviewed):** Schilke & Reimann (2025) (`WTP-44`; 13 experiments) showed disclosing AI involvement produces a robust trust penalty mediated by perceived legitimacy, surviving mandatory-disclosure framings — further eroding perceived differentiation/WTP in trust-sensitive contexts.
- **Contradictory / null macroeconomic result (working paper):** Humlum & Vestergaard (2025; rev. 2026) (`WTP-46`) linked large surveys on workplace chatbot use to official **Danish administrative earnings and hours records**, finding **precisely estimated near-zero aggregate effects on earnings and hours** in 2023–2024 despite self-reported time savings of ~2.8%. This is a critical boundary condition: early AI adoption does *not* automatically collapse wages or prices in regulated, multi-task, organizationally embedded jobs!

### 4. Replication limitations and boundary conditions
- **Early observation window:** Generative AI commercialization began in late 2022/2023; 2–4 years of data cannot reveal long-run equilibrium pricing, vertical integration, or moats.
- **Working-paper status:** `WTP-45` and `WTP-46` have not yet passed journal peer review and remain subject to revision.
- **Artifact vs. accountability boundary:** Commoditization strikes *standalone digital artifacts* (text drafts, basic images, boilerplate code, commodity support) far faster than *accountable workflows* involving liability, proprietary data, regulatory sign-off, or multi-party coordination (`WTP-46`).
- **Missing enterprise B2B SaaS price evidence:** `WTP-45` measures *individual consumer card payments*, not enterprise API spend or multi-year SaaS seat contracts.

### 5. Observable business indicators
- Prospects asking *"Why wouldn't we just prompt ChatGPT/Claude or build this internally in a weekend?"* during mid-funnel evaluations.
- Rapid convergence of competitor feature checklists, forcing sales cycles to compete on discounts, SLAs, or integrations rather than core output.
- High multi-provider churn spikes coinciding with rival model launches (`WTP-45`).
- Customers resisting per-seat price increases because AI lets fewer human operators generate the same output volume (shrinking seat demand).

### 6. Alternative rational explanations
- **Classic cyclical SaaS/budget tightening:** Post-2022 enterprise software scrutiny and seat consolidation look identical to AI commoditization in aggregate churn logs.
- **Macro competition / low entry barriers unrelated to AI:** Mature SaaS categories (CRM, email marketing, basic analytics) commoditized years before LLMs via cloud infra and open source.
- **Unsolved workflow integration (not commoditization):** Buyers may reject an AI wrapper not because it's a commodity, but because **hallucination risk, auditability, or IT security** prevent deployment.

### 7. Falsification conditions
- The hypothesis "AI is commoditizing our category" is **falsified** if: (a) differentiated vendors retain pricing power (rising net revenue retention and stable gross margins >70% without escalating discounting), (b) switching rates remain low even around rival model launches, and (c) buyers pay a persistent premium for verified accuracy, compliance guarantees, or proprietary workflow data rather than cheapest token cost.

### 8. Practical decision rules
- **Audit task-vs.-accountability exposure:** Split every priced feature into (a) *replicable output artifact* (high commoditization risk — do not expect durable premium pricing) vs. (b) *system of record, proprietary data loop, regulatory liability, or multi-team workflow orchestration* (defensible value).
- **Avoid pure "wrapper" pricing anchored above generic AI tools:** If a product offers thin prompting over a commodity model with no proprietary data/workflow lock-in, buyers will anchor on ≤USD 20–USD 30/mo foundation subscriptions (`WTP-45`).
- **Align pricing metric to value, not shrinking seats:** Where AI genuinely lowers headcount per unit of output (`WTP-42`), evaluate outcome-based or usage/tier hybrids rather than pure per-seat pricing that self-cannibalizes revenue.
- **Be transparent and outcome-verified on AI use:** Given disclosure trust penalties (`WTP-44`), disclose AI use honestly and pair it with verifiable human oversight, accuracy benchmarks, or service guarantees rather than hiding AI usage (deceptive omission carries severe legal/reputational risk).

### 9. Fictional positive example
**Company:** *ClauseDraft*, a fictional boutique contract-drafting platform selling standardized NDA/MSA templates and basic clause generation at **USD 99/seat/mo** to small agencies.
- **Observation:** Over 12 months, new-logo conversion drops from 18% to 7%; exit surveys cite "we just use our general USD 20/mo AI assistant now." Annual retention drops from 81% to 52%.
- **Mechanism:** Classic artifact commoditization (`WTP-41`, `WTP-45`) — *ClauseDraft*'s core output (generic template text) became easily substitutable at a lower external reference price (≤USD 30/mo).
- **Strategic pivot:** Unbundle basic template drafting (no longer defensible at USD 99), and test a paid tier priced for *verified jurisdiction compliance + attorney-indemnified sign-off + e-signature audit trail* — moving from a commoditized artifact to accountable risk transfer.

### 10. Fictional counterexample
**Company:** *MedAudit AI*, a fictional hospital-billing coding platform whose board slashes list price 40% out of fear that "free general LLMs will commoditize medical coding software."
- **Outcome:** Margin collapses, while existing hospital clients report they *never* evaluated a general chatbot as a substitute.
- **Actual cause:** Hospitals operate under strict HIPAA, insurer-audit clawback penalties, and EHR integration requirements — matching the scope condition of `WTP-46`, where multi-task, regulated, liability-bearing workflows show *far* less short-term commoditization than standalone freelance artifacts (`WTP-41`). Cutting price needlessly destroyed value capture without improving competitiveness.

### 11. Applicability across industries
- **Freelance creative, copywriting, translation, basic coding:** Very high — peer-reviewed short-term disruption documented (`WTP-41`).
- **Consumer AI tools & horizontal "wrapper" SaaS:** Very high — close substitutability, 20%–45% annual retention (`WTP-45`).
- **Customer support & BPO:** High — skill-compression shifts economics away from junior-seat arbitrage (`WTP-42`).
- **Enterprise regulated verticals (healthcare, finance, aerospace, defense):** Low-to-moderate short-term commoditization due to liability, compliance, and integration weak links (`WTP-46`).
- **Physical labor, field ops, & skilled trades:** Very low near-term software commoditization (robotics lag cognitive LLMs).
- **Emerging markets:** High price pressure where USD 20/mo exceeds local software budgets and free tiers dominate.

### 12. Risks of misuse or double counting
- **Over-extrapolating working papers/freelance data to all B2B:** Treating `WTP-41` or `WTP-45` as proof that *every* software or consulting category faces imminent zero-margin collapse ignores `WTP-46`.
- **Conflating AI commoditization with *AI disclosure penalty* (`WTP-44`) or *Free alternatives* (#5):** A buyer rejecting an AI-generated design because of authenticity norms is *not* the same mechanism as two providers driving prices down to compute cost.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Overlaps with algorithm aversion vs. trust penalties (`WTP-44`).
  - *Workstream 2 (Organizational buying):* **Build versus buy decisions** accelerate when AI lowers internal engineering build costs; **Career and reputational risk** slows adoption in regulated enterprises.
  - *Workstream 4 (Decision economics):* Treat rapid model depreciation as a **Real options / Reversibility** problem — avoid locking into long-term rigid pricing or high fixed compute commitments prematurely.

---

## 8. Subscription Fatigue

> **⚠️ Evidence-Maturity Flag (Strict Honesty):** **Subscription fatigue** is an **emerging, fragmented construct** in academic literature — *not* a mature, unified economic theory like price elasticity or value of time.
> - **Peer-reviewed empirical studies (`WTP-47`–`WTP-51`)** exist, **predominantly in consumer digital media / OTT video / subscription boxes**, using *cross-sectional surveys, self-reported continuance/stickiness scales, or fsQCA* (e.g., *n* = 113 to *n* = 706).
> - **Major evidence gap:** We found **no multi-year randomized field experiment or multi-vendor bank-ledger causal study** directly isolating "psychological subscription fatigue" from ordinary budget constraints, content satiation, or macro inflation in **B2B SaaS**.
> - **Industry survey caveat:** Widely cited OTT cancellation statistics (e.g., Deloitte's *Digital Media Trends*, `WTP-52`) are **non-peer-reviewed industry surveys** and must be treated as descriptive market context, not causal academic proof.

### 1. Scientific definition
**Subscription fatigue** is defined in emerging consumer-research literature as the **psychological strain, cognitive overload, and perceived financial burden** experienced when a buyer acquires and manages a fragmented portfolio of recurring subscription services (`WTP-48`, `WTP-49`, `WTP-51`). Rather than merely objecting to *one* subscription's standalone price, fatigued buyers react to the *cumulative* monitoring effort, redundant overlap, mental coupling of recurring charges, and billing complexity across *many* subscriptions (`WTP-48`, `WTP-49`).

### 2. Primary academic sources with DOI or verified URL
- **Chyi, H. I., & Ng, Y. M. M. (2020).** "Still Unwilling to Pay: An Empirical Analysis of 50 U.S. Newspapers' Digital Subscription Results." *Digital Journalism*. DOI: `10.1080/21670811.2020.1732831` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-47`)
- **Jeong, D., & Lee, S. W. (2025).** "Unsubscribing From Over-the-Top: How Subscription Fatigue and Mental Coupling Affect Multi-Homing Users." *SAGE Open*, 15(4). DOI: `10.1177/21582440251397865` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-48`)
- **Sarraf, S., & Kar, A. K. (2026).** "Subscription fatigue - Are you for real? Studying cross-cultural factors for multihoming using consumption value theory." *Journal of Retailing and Consumer Services*, 89(PB), 104623. DOI: `10.1016/j.jretconser.2025.104623` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-49`)
- **Becerril-Castrillejo, I., Nieto-García, M., & Muñoz-Gallego, P. A. (2026).** "Do satisfaction and satiation both drive immediate and delayed subscription cancellation? Implications for subscription video-on-demand services." *Journal of Retailing and Consumer Services*, 89(PB), 104624. DOI: `10.1016/j.jretconser.2025.104624` — **Peer-reviewed** — `[ABSTRACT-ONLY]` (`WTP-50`)
- **Kim, B., & Park, J. (2026).** "Driving Service Stickiness in the AI Subscription Economy: The Roles of Algorithmic Curation, Technological Fluidity, and Cognitive Efficiency." *Journal of Theoretical and Applied Electronic Commerce Research*, 21(1), 30. DOI: `10.3390/jtaer21010030` — **Peer-reviewed** — `[VERIFIED-LIVE]` (`WTP-51`)
- **Deloitte (2026).** *2026 Digital Media Trends* (industry survey). URL: `https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey.html` — **Industry report (NOT peer-reviewed)** — `[UNVERIFIED-DO-NOT-TRUST]` (`WTP-52`; *landing page verified live; specific stats—41% cancelled ≥1 SVOD in past 6 months and 22% churn-and-return in n=3,575 US consumers—come from a secondary trade summary citing Deloitte, not verified inside the primary Deloitte PDF*).

### 3. Empirical evidence and contradictory findings
- **Chronic limits on recurring willingness to pay:** Chyi & Ng (2020) (`WTP-47`) found that across 50 U.S. newspapers pre-COVID (digital priced at ~23% of print), digital circulation lagged print in *all 39 directly compared papers*, showing recurring digital subscriptions struggled to become reliable primary revenue despite low pricing.
- **Cognitive overload & mental coupling drive discontinuation:** Jeong & Lee (2025) (`WTP-48`; survey of South Korean OTT multi-homers) grounded subscription fatigue in Stimulus–Organism–Response + mental accounting, finding that **high search costs and subscription fees** drove discontinuation via subscription fatigue and **mental coupling** (associating cumulative costs vs. perceived benefits across *multiple* services), mitigated by content diversity and recommendation efficiency.
- **Reframing fatigue as "portfolio fit," not just cost:** Sarraf & Kar (2026) (`WTP-49`; 7,321 IMDb reviews + *n* = 706 survey across India & Australia using fsQCA) *challenged* the simple cost-exhaustion narrative: they identified 8 distinct consumption-value configurations in India and 4 in Australia that sustain **multihoming**, arguing subscription fatigue behaves as a *cultural portfolio-fit problem* rather than a uniform financial wall.
- **Satiation, not dissatisfaction, triggers churn:** Becerril-Castrillejo, Nieto-García, & Muñoz-Gallego (2026) (`WTP-50`; *n* = 465 SVoD consumers) found **satisfaction alone was *not* sufficient to prevent cancellation**; rather, declining **perceived value**, **content satiation**, and **competitor attractiveness** triggered immediate and delayed cancellations.
- **Cognitive efficiency vs. hedonic delight:** Kim & Park (2026) (`WTP-51`; *n* = 113 U.S. paid subscription users, PLS-SEM) found **Cognitive Efficiency** dominated perceived service stickiness (`β = 0.598, p < 0.001`), whereas **Serendipity** was nonsignificant overall (`β = 0.040, p > 0.05`) — suggesting fatigued subscribers prioritize *hassle reduction* over delight! They also flagged a "Frictionless Trap" where excessive technological fluidity reduced serendipity (`β = −0.195, p = 0.053`).
- **Cyclical "churn and return" (non-peer-reviewed industry context):** Secondary citations of Deloitte's 2026 survey (`WTP-52`, marked `[UNVERIFIED-DO-NOT-TRUST]`) describe widespread rotation ("churn and return") rather than permanent exit from streaming overall.

### 4. Replication limitations and boundary conditions
- **Self-reported intent ≠ billing-log churn:** Nearly all peer-reviewed studies (`WTP-48`–`WTP-51`) measure *self-reported* discontinuation intention or perceived stickiness — *explicitly noted as a limitation* in `WTP-51` — exposing estimates to hypothetical bias (#2).
- **Small and skewed samples:** `WTP-51` relies on *n* = 113 U.S. users (61.9% male, 77% bachelor's degree+); `WTP-48` is single-country (South Korea); `WTP-49` covers India and Australia.
- **Consumer-media skew:** Very little peer-reviewed causal work tests *B2B SaaS* "tool-sprawl fatigue" separately from rational CFO vendor consolidation.

### 5. Observable business indicators
- **Cyclical pause/cancel-and-resubscribe ("boomerang churn"):** Customers cancelling after a seasonal need or content binge and returning 2–4 months later (`WTP-50`, `WTP-52`).
- **High-CSAT churn:** Accounts reporting high satisfaction scores right before canceling — classic signature of satiation or portfolio consolidation (`WTP-50`).
- **Redundant-tool audits / procurement pushback:** B2B buyers refusing *any* new recurring SaaS line item regardless of standalone ROI unless it **replaces/consolidates** an existing subscription.
- **Preference for pay-per-use / one-time passes:** Higher conversion on transparent one-time or usage-based options than identically priced monthly recurring plans.

### 6. Alternative rational explanations
- **Optimal sequential consumption (rational rotation):** Canceling a streaming service after finishing one show and re-subscribing next season is *financially rational budget optimization*, not psychological exhaustion.
- **Aggregate budget constraint:** Fixed household entertainment or departmental IT budgets force trade-offs when inflation or new entrants raise total spend — zero "fatigue" construct required.
- **Low standalone value / infrequent usage:** A tool used twice a year rationally loses to a one-time fee or free alternative even if the user only owns *one* subscription total.

### 7. Falsification conditions
- The hypothesis "customers are churning due to subscription fatigue" is **falsified** if: (a) churn correlates almost exclusively with *low individual usage/low standalone ROI* rather than total *portfolio count* or *management friction*, or (b) offering a **one-time / pay-as-you-go pass** at equivalent annualized unit economics fails to improve conversion among "fatigued" non-buyers, or (c) bundled consolidation shows no retention lift over standalone subscriptions.

### 8. Practical decision rules
- **Don't force recurring billing on episodic value:** Offer transparent pay-per-use, seasonal pass, or one-time purchase options where customer need is sporadic rather than continuous.
- **Earn portfolio slot via *hassle reduction* (`WTP-51`) and consolidation:** Demonstrate clearly which redundant tool or manual workflow your product replaces ("replace 2 subscriptions with 1").
- **Prevent *satiation* before renewal (`WTP-50`):** Monitor leading *usage decay* and *competitor-cross-shopping* signals — not just CSAT/NPS surveys.
- **Zero dark patterns / friction-to-cancel:** Never use "roach motel" cancellation mazes, hidden auto-renewals, or penalty clauses to mask fatigue. Easy one-click pause/cancel builds trust and supports high-LTV *honest* return cycles (`WTP-52`).

### 9. Fictional positive example
**Company:** *TaxLens*, a fictional consumer-facing freelancer accounting app charging **USD 18/month** (USD 216/yr) with mandatory monthly recurring billing.
- **Observed pattern:** 62% of new users cancel within 4 months (especially after April filing), even though post-cancel surveys rate usability 4.6/5. Exit comments repeat *"I already have 11 subscriptions and only need this twice a year."*
- **Diagnostic:** Satiation + portfolio-management fatigue + episodic demand (`WTP-48`, `WTP-50`).
- **Intervention:** Keep USD 18/mo for year-round power users, and add a transparent **USD 79 Annual Tax-Season Pass** (no auto-renewal) plus a free read-only archive year-round.
- **Result:** Episodic freelancers convert to USD 79 upfront (vs. avg. 3 months × USD 18 = USD 54 before canceling — **+46% revenue per episodic user**) with near-zero support tickets from surprise renewals.

### 10. Fictional counterexample
**Company:** *PulseSync*, a fictional B2B customer-analytics SaaS experiencing 28% annual logo churn.
- **Executive claim:** *"Buyers have SaaS subscription fatigue — we should switch from recurring to one-time licensing."*
- **Actual cause:** Usage telemetry shows churned accounts logged **zero weekly active sessions after Day 45** because their CRM connector broke silently during a schema update. Customers didn't suffer portfolio fatigue — the product **stopped working** and delivered zero perceived value (`WTP-50`). Switching to one-time licensing would simply destroy recurring revenue while leaving the broken integration unfixed.

### 11. Applicability across industries
- **Digital media / OTT / news:** Very high — core empirical base (`WTP-47`–`WTP-50`, `WTP-52`).
- **Consumer apps / meal kits / wellness:** High — `WTP-51` highlights cognitive-efficiency retention in high-frequency food/routine subscriptions.
- **B2B SaaS / SMB tech:** Moderate — plausible via CFO consolidation & *tool-sprawl* friction, but **empirical causal gap remains** relative to rational IT budget rationalization.
- **Enterprise infrastructure:** Low psychological fatigue; high *procurement/governance* consolidation pressure (Workstream 2).
- **Emerging markets:** High sensitivity to recurring auto-debit trust and variable cash flows; prepaid/top-up models often outperform auto-renewing cards.

### 12. Risks of misuse or double counting
- **Blaming "fatigue" for poor product-market fit or broken onboarding:** Easy excuse that hides weak value delivery (`WTP-50`).
- **Over-relying on industry surveys:** Deloitte/statista headlines (`WTP-52`) measure descriptive reported intent/churn, not isolated psychological fatigue.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Strongly overlaps with **choice overload**, **mental accounting** (explicitly modeled in `WTP-48`!), and **pain of paying / coupling**.
  - *Workstream 2 (Organizational buying):* In B2B, "SaaS fatigue" overlaps heavily with **Budget ownership** consolidation and **Procurement friction**.
  - *Workstream 3 #4/#5:* Budget constraints and free alternatives explain a large share of multi-homing cancellations without invoking a separate fatigue term.

---

## 9. Economic Value of Time Savings

### 1. Scientific definition
The **economic value of time savings (VOT / VTTS)** is the **marginal willingness to pay** (in currency per unit of time, e.g., USD/hour) to reduce the duration of an activity — or the marginal compensation required to endure an extra unit of time. Founded in **Becker's (1965)** household production model (`WTP-53`) — where full price equals monetary price *plus* forgone wage-weighted time — and generalized by **DeSerpa (1971)** (`WTP-54`), VOT splits into two components:
1. **Value of time as a *resource*** (the opportunity cost of the next-best use of that hour, e.g., paid work or leisure).
2. **Value of time as a *commodity*** (the direct utility or *disutility* of the task itself — e.g., tedious waiting vs. comfortable productive travel).

Empirically, VOT is **not equal to 100% of gross wage** across all contexts: it varies nonlinearly with activity disutility, reliability, schedule urgency, and income (`WTP-55`–`WTP-59`).

### 2. Primary academic sources with DOI or verified URL
- **Becker, G. S. (1965).** "A Theory of the Allocation of Time." *The Economic Journal*, 75(299), 493–517. DOI: `10.2307/2228949` — `[METADATA-ONLY]` (`WTP-53`)
- **DeSerpa, A. C. (1971).** "A Theory of the Economics of Time." *The Economic Journal*, 81(324), 828–846. DOI: `10.2307/2230320` — `[METADATA-ONLY]` (`WTP-54`)
- **Abrantes, P. A. L., & Wardman, M. R. (2011).** "Meta-analysis of UK values of travel time: An update." *Transportation Research Part A: Policy and Practice*, 45(1), 1–17. DOI: `10.1016/j.tra.2010.08.003` — `[ABSTRACT-ONLY]` (`WTP-55`)
- **Small, K. A. (2012).** "Valuation of travel time." *Economics of Transportation*, 1(1–2), 2–14. DOI: `10.1016/j.ecotra.2012.09.002` — `[METADATA-ONLY]` (`WTP-56`)
- **Wardman, M., Chintakayala, V. P. K., & de Jong, G. (2016).** "Values of travel time in Europe: Review and meta-analysis." *Transportation Research Part A: Policy and Practice*, 94, 93–111. DOI: `10.1016/j.tra.2016.08.019` — `[ABSTRACT-ONLY]` (`WTP-57`)
- **Whillans, A. V., Dunn, E. W., Smeets, P., Bekkers, R., & Norton, M. I. (2017).** "Buying time promotes happiness." *Proceedings of the National Academy of Sciences*, 114(32), 8523–8527. DOI: `10.1073/pnas.1706541114` — `[ABSTRACT-ONLY]` (`WTP-58`)
- **Goldszmidt, A., List, J. A., Metcalfe, R. D., Muir, I., Smith, V. K., & Wang, J. (2020).** "The Value of Time in the United States: Estimates from Nationwide Natural Field Experiments." *NBER Working Paper* No. 28208. DOI: `10.3386/w28208` — **Working paper** — `[VERIFIED-LIVE]` (`WTP-59`)

### 3. Empirical evidence and contradictory findings
- **Large-scale meta-analyses (transport economics):** Abrantes & Wardman (2011) (`WTP-55`; **226 UK studies, 1960–2008, 1,749 valuations**) and Wardman, Chintakayala, & de Jong (2016) (`WTP-57`; **389 European studies, 1963–2011, 3,109 monetary valuations**) established that VOT varies systematically with GDP/income, distance, trip purpose, mode, and **type of time**. Critically, unpleasant/idle time carries substantial multipliers relative to baseline in-vehicle time: secondary World Bank synthesis of `WTP-57` cites European multipliers of **1.45× (urban) / 1.70× (inter-urban)** for *walk time* and **1.50× (urban) / 1.76× (inter-urban)** for *wait time*.
- **Natural field experiment vs. government benchmarks (contradiction):** Goldszmidt et al. (2020) (`WTP-59`; **>14 million observations** from two nationwide Lyft field experiments randomizing wait times and prices) estimated consumer VOT at **~USD 19/hour** — approximately **75% of the after-tax mean wage (100% of the median wage)**. This is *larger* than traditional U.S. government appraisal defaults (typically ~50% of wage for personal travel), suggesting public and private planners often *undervalue* wait-time reductions!
- **Time-saving purchases & subjective well-being:** Whillans et al. (2017) (`WTP-58`; **n = 6,271** across U.S., Canada, Denmark, and Netherlands + field experiment *n* = 60 spending USD 40 on time-saving vs. material purchases over two weekends) showed spending money to buy out of unpleasant time burdens causally boosts happiness and buffers time pressure — supporting DeSerpa's (`WTP-54`) *disutility/commodity* component beyond raw wage math.
- **Business vs. productive travel time:** Modern transport theory (`WTP-56`, `WTP-57`) cautions against equating 100% of *employer* travel time saved with pure productivity gain if workers can already work productively (e.g., on trains or planes) *or* if saved minutes are absorbed into idle slack rather than billable output.

### 4. Replication limitations and boundary conditions
- **Micro-slices ("dust" of time) vs. usable blocks:** Saving 30 seconds once a day across 60 users nominally sums to "30 min/day," yet rarely unlocks redeployable labor capacity or measurable P&L profit — unlike saving a contiguous 4-hour weekly block or clearing a bottleneck!
- **Non-linear wait & urgency penalties:** Time saved during a *critical deadline* (flight departure, outage recovery, customer-facing delay) is worth multiples of off-peak leisure minutes (`WTP-57`, `WTP-59`).
- **Fixed-salary reality (B2B):** Saving 2 hours/week of a salaried employee's time does *not* automatically cut payroll cash outflow; economic value accrues only if freed capacity converts into (a) *higher revenue/output*, (b) *avoided overtime/contractors*, (c) *avoided hiring*, or (d) *reduced turnover/burnout*.
- **Wage-rate error in developing/flexible labor markets:** Where workers cannot freely trade hours for income at the margin, gross hourly wage overstates *cash* WTP for time savings.

### 5. Observable business indicators
- Customers paying express/surge fees, rush delivery charges, or premium SLA tiers when deadlines tighten (`WTP-59`).
- Strong B2B ROI adoption where software removes *bottleneck queues, overtime hours, or contractor spend*, vs. weak adoption where vendor ROI decks only claim "minutes saved per employee."
- Buyers strongly valuing **predictability/reliability** (avoiding worst-case delays) even more than average duration cuts (`WTP-56`, `WTP-57`).
- Willingness to pay higher multiples to eliminate *high-frustration wait/admin tasks* (data entry, waiting on hold, compliance reconciliation) than mildly unpleasant tasks (`WTP-54`, `WTP-58`).

### 6. Alternative rational explanations
- **Enjoyment / intrinsic control:** Some buyers *prefer* doing a task slowly themselves (cooking, DIY craftsmanship, hands-on executive review) for quality control or enjoyment — negative commodity disutility.
- **Cash-constrained / time-rich buyers:** Students, retirees, or underemployed workers rationally trade extra minutes to save small sums of cash (low marginal shadow value of time).
- **Risk aversion over delegation:** Refusing to buy a time-saving automation tool may reflect fear of *errors, data leaks, or rework* — which would *add* net time instead of saving it.

### 7. Falsification conditions
- A vendor's claim "time savings justify our price" is **falsified** if: (a) freed hours fail to convert into measurable throughput, avoided overtime/contractor bills, avoided headcount, or validated WTP in a paid test, OR (b) hidden setup, review, and error-correction time offsets the claimed savings (**net time saved ≤ 0**).

### 8. Practical decision rules
- **Use a *realizable* time-value formula, never gross-salary × claimed minutes:**

  `Realizable Value = (Net Usable Hours Saved − Setup/Review/Rework Hours) × Realizable Shadow Rate × Capture Fraction`

  where `Capture Fraction` = 1.0 only for *billable/overtime/contractor hours actually avoided* (or proven revenue capacity), and discounted heavily (0.0–0.5) for fragmented salaried minutes.
- **Weight *wait, uncertainty, and drudgery* higher than ordinary time:** Highlight *predictability* and *elimination of hated bottlenecks* (`WTP-57`, `WTP-58`, `WTP-59`).
- **Measure *net* workflow time end-to-end:** Include onboarding, context switching, prompting, verification, and exception handling.
- **Test willingness to pay *for the saved time itself*:** Don't infer WTP purely from wage calculators — validate with a live expedited/managed tier option.

### 9. Fictional positive example
**Company:** *YardFlow*, a fictional dispatch-automation tool for a regional HVAC service contractor (12 technicians, busy peak season).
- **Baseline:** A senior dispatcher spends **10 hours/week of billed overtime** (overtime wage + payroll load = **USD 60/hour**) manually reshuffling paper route sheets, and technicians lose **~30 min/shift** sitting in yard queues during peak demand (causing 3 lost billable service calls/week at USD 110 contribution margin/call).
- **After *YardFlow* (cost: USD 650/mo, incl. amortized setup over 12 mos):**
  - Dispatcher overtime drops from 10 to 2 hrs/week → **8 hrs/wk × 4.33 wks × USD 60 = USD 2,078/mo** *direct cash savings* (Capture Fraction = 1.0).
  - Queue eliminated → conservatively 2 extra peak calls/week captured × 4.33 wks × USD 110 = **USD 953/mo** *realized contribution margin*.
  - Total realizable economic value = **USD 3,031/mo** vs. **USD 650/mo** price → **4.66× net monthly value-to-price ratio**. Clear economic win.

### 10. Fictional counterexample
**Company:** *BriefBot*, a fictional meeting-summary SaaS pitching a 50-person corporate HR/legal team at **USD 25/seat/mo (USD 1,250/mo = USD 15,000/yr)**.
- **Vendor ROI pitch:** *"Saves 12 minutes per employee per day × 250 workdays = 2,500 hours/yr. At USD 60/hr fully loaded salary = **USD 150,000/yr value — 10× ROI!**"*
- **Reality after 6-month trial:**
  - Employees spend ~6 min/meeting reviewing summaries for hallucinated action items (net saved: 6 min, fragmented across 3 meetings).
  - Zero headcount, overtime, or contractor spend is reduced (`Capture Fraction ≈ 0` for cash P&L), and legal compliance flags privacy review overhead (+3 hrs/wk IT/legal time).
- **Actual result:** Finance cancels at renewal. Treating fragmented salaried minutes × gross loaded wage as *cash value* overstated real WTP by an order of magnitude.

### 11. Applicability across industries
- **Field operations, logistics, & trade services:** Very high — contiguous technician/fleet hours and overtime convert cleanly into cash P&L (`WTP-59` urgency/wait parallels).
- **E-commerce & delivery / consumer services:** Very high — direct revealed WTP for faster delivery, reduced queues, and chore outsourcing (`WTP-58`, `WTP-59`).
- **B2B SaaS (back-office/compliance):** Moderate-to-high *only* when eliminating peak bottlenecks, overtime, audit prep contractors, or hiring needs.
- **Enterprise knowledge work:** Frequently *overclaimed* — must audit fragmented minutes vs. usable blocks and review overhead.
- **Public sector & transport infrastructure:** Canonical foundational domain (`WTP-55`–`WTP-57`, `WTP-59`).
- **Emerging markets:** Cash-constrained segments exhibit lower *monetary* VOT relative to high-income economies, though *unpredictable queue/travel variance* still carries heavy real-economy cost.

### 12. Risks of misuse or double counting
- **The "phantom ROI calculator" fallacy:** Multiplying fragmented micro-savings by fully loaded executive salaries and treating the product as guaranteed WTP.
- **Ignoring *rework/supervision* time:** Counting gross automation speed while omitting human QA, exception handling, and maintenance.
- **Cross-workstream overlaps:**
  - *Workstream 1 (Behavioral economics):* Overlaps with **present bias** (immediate wait-time pain felt more sharply than future savings).
  - *Workstream 2 (Organizational buying):* Saved *employee* time benefits end users while software price hits a separate manager's P&L (**Principal-agent problems**, **Budget ownership**).
  - *Workstream 4 (Decision economics):* **Opportunity cost** IS the theoretical foundation of Becker's (`WTP-53`) value of time as a resource — do *not* count both "time saved valued at wage/hour" AND "forgone opportunity cost of the alternative task" in the same business case!

---

## Cross-Workstream Overlap & Double-Counting Guardrails

| WS3 Mechanism | Primary Overlap in WS1 / WS2 / WS4 | Rule to Prevent Double Counting |
|---|---|---|
| 1. Revealed vs. stated preferences | WS1 (social desirability, optimism); WS2 (Budget ownership, Procurement friction); WS4 (EVSI, Reversibility) | Measure the RP–SP gap *once* as an empirical calibration discrepancy; do not deduct both "RP–SP" and "Hypothetical bias" (#2). |
| 2. Hypothetical bias | WS1 (present bias, warm glow); WS2 (Buying committees); WS4 (EVSI) | Apply *one* category-appropriate calibration band (e.g., `WTP-10` vs. `WTP-06`) only to unincentivized hypothetical figures. |
| 3. Reservation prices | WS1 (endowment effect); WS2 (Budget ownership thresholds); WS4 (Opportunity cost) | Distinguish valuation ceiling from governance approval thresholds and from Reference prices (#6). |
| 4. Price sensitivity | WS1 (fairness norms); WS2 (Switching costs); WS4 (Marginal decision analysis) | Never stack reference-price kink (#6) on top of a regression slope that already splits `P > Ref` vs. `P < Ref`. |
| 5. Free alternatives | WS1 (status quo bias); WS2 (Procurement bypass); WS4 (Marginal decision analysis) | Price against *incidental-cost-adjusted* total cost of the free substitute, not USD 0. |
| 6. Reference pricing | WS1 (loss aversion, anchoring); WS2 (historical budget lines); WS4 (Sunk vs. avoidable costs) | Reference-price loss aversion *is* loss aversion applied to price; count once. |
| 7. AI-driven commoditization | WS1 (algorithm/disclosure trust); WS2 (Build vs. buy, Career risk); WS4 (Real options) | Separate *supply-side cost/substitutability compression* from *disclosure-origin trust penalties* (`WTP-44`). |
| 8. Subscription fatigue | WS1 (choice overload, mental accounting); WS2 (Budget consolidation) | Rule out simple low standalone value or broken usage *before* diagnosing portfolio fatigue. |
| 9. Economic value of time savings | WS1 (present bias); WS2 (Principal-agent, Budget ownership); WS4 (Opportunity cost) | Never count both wage-valued time saved *and* opportunity cost of the same displaced hour. |

---

## Structured Citation List (For Evidence Register)

| ID | Authors | Year | Title | Venue | Type | DOI / URL | Verification Status | Access Notes |
|---|---|---|---|---|---|---|---|---|
| WTP-01 | Samuelson, P. A. | 1938 | A Note on the Pure Theory of Consumer's Behaviour | *Economica*, 5(17), 61–71 | Foundational theory paper | https://doi.org/10.2307/2548836 | `[METADATA-ONLY]` | Bibliographic metadata & DOI verified via Semantic Scholar / citation listings; original text behind JSTOR paywall. |
| WTP-02 | Carson, R. T., Flores, N. E., Martin, K. M., & Wright, J. L. | 1996 | Contingent Valuation and Revealed Preference Methodologies: Comparing the Estimates for Quasi-Public Goods | *Land Economics*, 72(1), 80–99 | Empirical comparative synthesis | https://econweb.ucsd.edu/~rcarson/papers/Handbook.pdf | `[METADATA-ONLY]` | Authors, year, title, volume, and pages verified via RePEc/author bibliography; journal DOI not shown in session snippet (omitted). |
| WTP-03 | Hausman, J. | 2012 | Contingent Valuation: From Dubious to Hopeless | *Journal of Economic Perspectives*, 26(4), 43–56 | Peer-reviewed critique/review | https://doi.org/10.1257/jep.26.4.43 | `[ABSTRACT-ONLY]` | Verified on AEA & IDEAS/RePEc abstract listing; 3 core problems confirmed from abstract. |
| WTP-04 | Kling, C. L., Phaneuf, D. J., & Zhao, J. | 2012 | From Exxon to BP: Has Some Number Become Better than No Number? | *Journal of Economic Perspectives*, 26(4), 3–26 | Peer-reviewed review | https://doi.org/10.1257/jep.26.4.3 | `[ABSTRACT-ONLY]` | Verified on AEA & IDEAS/RePEc abstract listing. |
| WTP-05 | Johnston, R. J., Boyle, K. J., Adamowicz, W. (Vic), Bennett, J., Brouwer, R., et al. | 2017 | Contemporary Guidance for Stated Preference Studies | *Journal of the Association of Environmental and Resource Economists*, 4(2), 319–405 | Consensus guidelines / review | https://doi.org/10.1086/691697 | `[ABSTRACT-ONLY]` | Verified via RePEc & university repositories; full coauthor list truncated in snippet (marked `et al.`). |
| WTP-06 | List, J. A., & Gallet, C. A. | 2001 | What Experimental Protocol Influence Disparities Between Actual and Hypothetical Stated Values? | *Environmental and Resource Economics*, 20(3), 241–254 | Meta-analysis (29 studies) | https://doi.org/10.1023/A:1012791822804 | `[ABSTRACT-ONLY]` | Metadata/DOI verified via RePEc & citations; 29 studies & mean calibration factors (2.93/3.13/3.34) cross-checked against Little & Berrens (2004) replication PDF snippet. |
| WTP-07 | Murphy, J. J., Allen, P. G., Stevens, T. H., & Weatherhead, D. | 2005 | A Meta-analysis of Hypothetical Bias in Stated Preference Valuation | *Environmental and Resource Economics*, 30(3), 313–325 | Meta-analysis (28 studies) | https://doi.org/10.1007/s10640-004-3332-z | `[ABSTRACT-ONLY]` | Metadata/DOI verified via EconPapers/RePEc; 28 studies, median CF 1.35 & mean CF 2.60 cross-checked across multiple academic summaries. |
| WTP-08 | Penn, J. M., & Hu, W. | 2018 | Understanding Hypothetical Bias: An Enhanced Meta-Analysis | *American Journal of Agricultural Economics*, 100(4), 1186–1206 | Meta-analysis | https://doi.org/10.1093/ajae/aay021 | `[ABSTRACT-ONLY]` | Verified via Oxford Academic & IDEAS/RePEc abstract. |
| WTP-09 | Penn, J., & Hu, W. | 2019 | Cheap talk efficacy under potential and actual Hypothetical Bias: A meta-analysis | *Journal of Environmental Economics and Management*, 96, 22–35 | Meta-analysis (67 studies) | https://doi.org/10.1016/j.jeem.2019.02.005 | `[ABSTRACT-ONLY]` | Verified via LSU repository & IDEAS/RePEc abstract (~20% reduction). |
| WTP-10 | Schmidt, J., & Bijmolt, T. H. A. | 2020 | Accurately measuring willingness to pay for consumer goods: a meta-analysis of the hypothetical bias | *Journal of the Academy of Marketing Science*, 48(3), 499–518 | Meta-analysis (77 studies, 115 effect sizes) | https://doi.org/10.1007/s11747-019-00666-6 | `[ABSTRACT-ONLY]` | Verified via Univ. of Groningen portal & IDEAS/RePEc abstract (21% avg HB; indirect > direct). |
| WTP-11 | Cummings, R. G., & Taylor, L. O. | 1999 | Unbiased Value Estimates for Environmental Goods: A Cheap Talk Design for the Contingent Valuation Method | *American Economic Review*, 89(3), 649–665 | Experimental paper | https://doi.org/10.1257/aer.89.3.649 | `[METADATA-ONLY]` | Verified on AEA & IDEAS/RePEc (abstract unavailable on RePEc). |
| WTP-12 | List, J. A. | 2001 | Do Explicit Warnings Eliminate the Hypothetical Bias in Elicitation Procedures? Evidence from Field Auctions for Sportscards | *American Economic Review*, 91(5), 1498– | Field experiment | https://doi.org/10.1257/aer.91.5.1498 | `[ABSTRACT-ONLY]` | Verified on AEA snippet including dealer/nondealer bid amounts (end page omitted as not shown in snippet). |
| WTP-13 | Carson, R. T., & Groves, T. | 2007 | Incentive and informational properties of preference questions | *Environmental and Resource Economics*, 37(1), 181–210 | Theoretical framework | https://doi.org/10.1007/s10640-007-9124-5 | `[ABSTRACT-ONLY]` | Verified via EconPapers/RePEc & ProQuest snippets. |
| WTP-14 | Carson, R. T., Groves, T., & List, J. A. | 2014 | Consequentiality: A Theoretical and Experimental Exploration of a Single Binary Choice | *Journal of the Association of Environmental and Resource Economists* | Theory + field experiment | https://doi.org/10.1086/676450 | `[ABSTRACT-ONLY]` | Verified via IDEAS/RePEc abstract (volume/pages omitted as not printed in snippet). |
| WTP-15 | Penn, J. M., & Hu, W. | 2021 | The Extent of Hypothetical Bias in Willingness to Accept | *American Journal of Agricultural Economics*, 103(1), 126–141 | Meta-analysis (21 studies, 86 records) + field exp | https://doi.org/10.1111/ajae.12121 | `[ABSTRACT-ONLY]` | Verified via LSU repository abstract & ResearchGate snippet. |
| WTP-16 | Liu, P., & Tian, X. | 2021 | Downward Hypothetical Bias in the Willingness to Accept Measure for Private Goods: Evidence from a Field Experiment | *American Journal of Agricultural Economics*, 103(5), 1679–1699 | Field experiment (BDM) | https://doi.org/10.1111/ajae.12205 | `[ABSTRACT-ONLY]` | Verified via IDEAS/RePEc abstract (~12% downward HB in WTA). |
| WTP-17 | Becker, G. M., DeGroot, M. H., & Marschak, J. | 1964 | Measuring Utility by a Single-Response Sequential Method | *Behavioral Science*, 9(3), 226–232 | Foundational methodology | https://doi.org/10.1002/bs.3830090304 | `[METADATA-ONLY]` | Verified via PubMed (`PMID: 5888778`) & DOI listings. |
| WTP-18 | Wertenbroch, K., & Skiera, B. | 2002 | Measuring Consumers' Willingness to Pay at the Point of Purchase | *Journal of Marketing Research*, 39(2), 228–241 | Empirical field paper | https://doi.org/10.1509/jmkr.39.2.228.19086 | `[METADATA-ONLY]` | Verified via Semantic Scholar & ResearchGate metadata. |
| WTP-19 | Jedidi, K., & Zhang, Z. J. | 2002 | Augmenting Conjoint Analysis to Estimate Consumer Reservation Price | *Management Science*, 48(10), 1350–1368 | Methodological + empirical paper | https://doi.org/10.1287/mnsc.48.10.1350.272 | `[ABSTRACT-ONLY]` | Verified via INFORMS & IDEAS/RePEc abstract. |
| WTP-20 | Wang, T., Venkatesh, R., & Chatterjee, R. | 2007 | Reservation Price as a Range: An Incentive-Compatible Measurement Approach | *Journal of Marketing Research*, 44(2), 200–213 | Methodological + empirical paper | https://doi.org/10.1509/jmkr.44.2.200 | `[ABSTRACT-ONLY]` | Verified via Semantic Scholar & ResearchGate snippets (ICERANGE; floor/indifference/ceiling). |
| WTP-21 | Miller, K. M., Hofstetter, R., Krohmer, H., & Zhang, Z. J. | 2011 | How Should Consumers' Willingness to Pay Be Measured? An Empirical Comparison of State-of-the-Art Approaches | *Journal of Marketing Research*, 48(1), 172–184 | Empirical comparison | https://doi.org/10.1509/jmkr.48.1.172 | `[ABSTRACT-ONLY]` | Verified via ResearchGate abstract & University of Bern metadata. |
| WTP-22 | He, S., Anderson, E. T., & Rucker, D. D. | 2024 | Measuring Willingness to Pay: A Comparative Method of Valuation | *Journal of Marketing*, 88(3), 50–68 *(online 2023)* | Theory + multi-study empirical (9+4 studies) | https://doi.org/10.1177/00222429231195564 | `[ABSTRACT-ONLY]` | Verified via Semantic Scholar & ResearchGate/colabs abstract. |
| WTP-23 | Tellis, G. J. | 1988 | The Price Elasticity of Selective Demand: A Meta-Analysis of Econometric Models of Sales | *Journal of Marketing Research*, 25(4), 331–341 | Meta-analysis (367 elasticities) | https://doi.org/10.1177/002224378802500401 | `[ABSTRACT-ONLY]` | Verified via CiNii/SAGE URL, MSI, and secondary meta-analysis cross-checks (mean −1.76). |
| WTP-24 | Bijmolt, T. H. A., van Heerde, H. J., & Pieters, R. G. M. | 2005 | New Empirical Generalizations on the Determinants of Price Elasticity | *Journal of Marketing Research*, 42(2), 141–156 | Meta-analysis (1,851 elasticities, 81 studies) | https://doi.org/10.1509/jmkr.42.2.141.62296 | `[ABSTRACT-ONLY]` | Verified via Semantic Scholar & ResearchGate abstract (mean −2.62; endogeneity effect; heterogeneity null). |
| WTP-25 | Mela, C. F., Gupta, S., & Lehmann, D. R. | 1997 | The Long-Term Impact of Promotion and Advertising on Consumer Brand Choice | *Journal of Marketing Research*, 34(2), 248–261 | Econometric panel study (8¼ yrs) | https://doi.org/10.1177/002224379703400205 | `[ABSTRACT-ONLY]` | Verified via Duke Scholars repository abstract. |
| WTP-26 | Kahneman, D., Knetsch, J. L., & Thaler, R. H. | 1986 | Fairness as a Constraint on Profit Seeking: Entitlements in the Market | *American Economic Review*, 76(4), 728–741 | Survey experimental paper | https://www.jstor.org/stable/1806070 | `[ABSTRACT-ONLY]` | Verified via EconPapers/RePEc abstract & MIT PDF snippet (67% vs 25% fairness vignette). |
| WTP-27 | Huettermann, M., Haefliger, F., & Stallone, V. | 2021 | Video Production and Distribution Platform in Swiss Sports Teams: An Analysis of Acceptance and Willingness to Pay | *Frontiers in Sports and Active Living*, 3, 722043 | Empirical survey (Van Westendorp PSM) | https://doi.org/10.3389/fspor.2021.722043 | `[ABSTRACT-ONLY]` | Verified via Frontiers & PMC (`PMC8500696`) snippets noting weak interpretation reliability of PSM. |
| WTP-28 | Shampanier, K., Mazar, N., & Ariely, D. | 2007 | Zero as a Special Price: The True Value of Free Products | *Marketing Science*, 26(6), 742–757 | Experimental paper | https://doi.org/10.1287/mksc.1060.0254 | `[ABSTRACT-ONLY]` | Verified via INFORMS URL & IDEAS/RePEc; Hershey/Lindt numbers cross-checked via Decision Lab secondary summary. |
| WTP-29 | Fan, X., Cai, F. C., & Bodenhausen, G. V. | 2022 | The boomerang effect of zero pricing: when and why a zero price is less effective than a low price for enhancing consumer demand | *Journal of the Academy of Marketing Science*, 50(3), 521–537 | Field data (3,502 classes) + lab experiments (5 studies) | https://doi.org/10.1007/s11747-022-00842-1 | `[VERIFIED-LIVE]` | Open-access full text inspected live on PMC (`PMC8852885`). |
| WTP-30 | Zhang, X., Lane, T., & Grisolía, J. M. | 2026 | The role of social norms in zero price effects | *Experimental Economics*, 28(5), 1101–1122 | Norm-elicitation (*n*=577) + natural field exp | https://doi.org/10.1017/eec.2026.10045 | `[ABSTRACT-ONLY]` | Verified via Cambridge Core snippet & ResearchGate/Newcastle listings. |
| WTP-31 | Rietveld, J. | 2018 | Creating and capturing value from freemium business models: A demand-side perspective | *Strategic Entrepreneurship Journal*, 12(2), 171–193 | Theory + empirical video-game studies | https://doi.org/10.1002/sej.1279 | `[ABSTRACT-ONLY]` | Verified via ResearchGate, scite.ai & citation listings. |
| WTP-32 | Boudreau, K. J., Jeppesen, L. B., & Miric, M. | 2022 | Competing on freemium: Digital competition with network effects | *Strategic Management Journal*, 43(7), 1374–1401 | Natural experiment (App Store) | https://doi.org/10.1002/smj.3366 | `[ABSTRACT-ONLY]` | Verified via CBS Research Portal & IDEAS/RePEc abstract. |
| WTP-33 | Tyrväinen, O., & Karjaluoto, H. | 2024 | Willingness to pay for freemium services: Addressing the differences between monetization strategies | *International Journal of Information Management*, 77, 102787 | Meta-analysis (55 studies) + 15 interviews | https://doi.org/10.1016/j.ijinfomgt.2024.102787 | `[ABSTRACT-ONLY]` | Verified via JYU institutional repository abstract. |
| WTP-34 | Putler, D. S. | 1992 | Incorporating Reference Price Effects into a Theory of Consumer Choice | *Marketing Science*, 11(3), 287–309 | Theory + empirical scanner sales | https://doi.org/10.1287/mksc.11.3.287 | `[ABSTRACT-ONLY]` | Verified via INFORMS & IDEAS/RePEc abstract (2.5× asymmetric egg-price response). |
| WTP-35 | Hardie, B. G. S., Johnson, E. J., & Fader, P. S. | 1993 | Modeling Loss Aversion and Reference Dependence Effects on Brand Choice | *Marketing Science*, 12(4), 378–394 | Econometric choice model | https://doi.org/10.1287/mksc.12.4.378 | `[METADATA-ONLY]` | Verified via INFORMS TOC, IDEAS/RePEc, & Semantic Scholar. |
| WTP-36 | Kalyanaram, G., & Winer, R. S. | 1995 | Empirical Generalizations from Reference Price Research | *Marketing Science*, 14(3_supplement), G161–G169 | Review / empirical generalizations | https://doi.org/10.1287/mksc.14.3.G161 | `[METADATA-ONLY]` | Verified via INFORMS PubsOnline & IDEAS/RePEc. |
| WTP-37 | Bell, D. R., & Lattin, J. M. | 2000 | Looking for Loss Aversion in Scanner Panel Data: The Confounding Effect of Price Response Heterogeneity | *Marketing Science*, 19(2), 185–200 | Econometric reanalysis (12 categories) | https://ideas.repec.org/a/inm/ormksc/v19y2000i2p185-200.html | `[ABSTRACT-ONLY]` | Verified via IDEAS/RePEc abstract (journal DOI omitted as not printed in snippet). |
| WTP-38 | Mazumdar, T., Raj, S. P., & Sinha, I. | 2005 | Reference Price Research: Review and Propositions | *Journal of Marketing*, 69(4), 84–102 | Literature review | https://doi.org/10.1509/jmkg.2005.69.4.84 | `[METADATA-ONLY]` | Verified via Semantic Scholar & cross-citations. |
| WTP-39 | Bruno, H. A., Che, H., & Dutta, S. | 2012 | Role of Reference Price on Price and Quantity: Insights from Business-to-Business Markets | *Journal of Marketing Research*, 49(5), 640–654 | Empirical B2B econometric study | https://doi.org/10.1509/jmr.09.0334 | `[ABSTRACT-ONLY]` | Official JMR DOI verified live via Crossref audit (replaces HTTP 403 ResearchGate URL). |
| WTP-40 | Neumann, N., & Böckenholt, U. | 2014 | A Meta-analysis of Loss Aversion in Product Choice | *Journal of Retailing*, 90(2), 182–197 | Meta-analysis (33 studies, 109 obs) | https://ideas.repec.org/a/eee/jouret/v90y2014i2p182-197.html | `[ABSTRACT-ONLY]` | Verified via IDEAS/RePEc abstract (λ = 1.49 cited in PMC5679721; DOI omitted as not printed in snippet). |
| WTP-41 | Hui, X., Reshef, O., & Zhou, L. | 2024 | The Short-Term Effects of Generative Artificial Intelligence on Employment: Evidence from an Online Labor Market | *Organization Science*, 35(6), 1977–1989 | Peer-reviewed archival empirical | https://doi.org/10.1287/orsc.2023.18441 | `[ABSTRACT-ONLY]` | Verified via Brookings citation list, WashU portal, & CESifo WP snippet. |
| WTP-42 | Brynjolfsson, E., Li, D., & Raymond, L. | 2025 | Generative AI at Work | *The Quarterly Journal of Economics*, 140(2), 889–942 | Peer-reviewed quasi-experimental field (*n*=5,172) | https://doi.org/10.1093/qje/qjae044 | `[ABSTRACT-ONLY]` | Verified via Oxford Academic & IDEAS/RePEc abstract (+15% issues/hr avg; larger gains for less experienced agents). |
| WTP-43 | Noy, S., & Zhang, W. | 2023 | Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence | *Science*, 381(6654), 187–192 | Peer-reviewed experiment | https://doi.org/10.1126/science.adh2586 | `[METADATA-ONLY]` | Verified via PubMed (`PMID: 37440646`) & author PDF metadata. |
| WTP-44 | Schilke, O., & Reimann, M. | 2025 | The transparency dilemma: How AI disclosure erodes trust | *Organizational Behavior and Human Decision Processes*, 188, 104405 | Peer-reviewed multi-study (13 experiments) | https://doi.org/10.1016/j.obhdp.2025.104405 | `[ABSTRACT-ONLY]` | Verified via Univ. of Arizona portal, OSF, & author PDF snippets. |
| WTP-45 | Egan, M. L., Russel, D., Shi, C., & Yao, V. | 2026 | Competition in Generative AI: Evidence from Consumer Demand | *NBER Working Paper* No. 35953 (Oct 2026) | Working paper (not peer-reviewed; 174M consumers / 114B tx) | https://doi.org/10.3386/w35953 | `[VERIFIED-LIVE]` | Official NBER landing page inspected live via browse; working-paper figures (2.9% paid, ≤USD 30, 20%–45% retention) directly verified. |
| WTP-46 | Humlum, A., & Vestergaard, E. | 2025 *(rev. Mar 2026)* | Still Waters, Rapid Currents: Early Labor Market Transformation under Generative AI | *NBER Working Paper* No. 33777 | Working paper (not peer-reviewed; Denmark admin data) | https://doi.org/10.3386/w33777 | `[ABSTRACT-ONLY]` | Verified via NBER listing & summary snippet (~2.8% time savings, near-zero earnings/hours effect). |
| WTP-47 | Chyi, H. I., & Ng, Y. M. M. | 2020 | Still Unwilling to Pay: An Empirical Analysis of 50 U.S. Newspapers' Digital Subscription Results | *Digital Journalism* | Peer-reviewed empirical archival | https://doi.org/10.1080/21670811.2020.1732831 | `[ABSTRACT-ONLY]` | Verified via Taylor & Francis URL & SSOAR/Media & Communication 2024 summary snippet. |
| WTP-48 | Jeong, D., & Lee, S. W. | 2025 | Unsubscribing From Over-the-Top: How Subscription Fatigue and Mental Coupling Affect Multi-Homing Users | *SAGE Open*, 15(4) | Peer-reviewed survey (South Korea OTT) | https://doi.org/10.1177/21582440251397865 | `[ABSTRACT-ONLY]` | Verified via ORCID & IDEAS/RePEc abstract. |
| WTP-49 | Sarraf, S., & Kar, A. K. | 2026 | Subscription fatigue - Are you for real? Studying cross-cultural factors for multihoming using consumption value theory | *Journal of Retailing and Consumer Services*, 89(PB), 104623 | Peer-reviewed mixed-method (7,321 reviews + *n*=706) | https://doi.org/10.1016/j.jretconser.2025.104623 | `[ABSTRACT-ONLY]` | Verified via ORCID & IDEAS/RePEc abstract. |
| WTP-50 | Becerril-Castrillejo, I., Nieto-García, M., & Muñoz-Gallego, P. A. | 2026 | Do satisfaction and satiation both drive immediate and delayed subscription cancellation? Implications for subscription video-on-demand services | *Journal of Retailing and Consumer Services*, 89(PB), 104624 | Peer-reviewed survey (*n*=465 SVoD) | https://doi.org/10.1016/j.jretconser.2025.104624 | `[ABSTRACT-ONLY]` | Verified via Univ. of Portsmouth & Univ. of Burgos repository abstracts. |
| WTP-51 | Kim, B., & Park, J. | 2026 | Driving Service Stickiness in the AI Subscription Economy: The Roles of Algorithmic Curation, Technological Fluidity, and Cognitive Efficiency | *Journal of Theoretical and Applied Electronic Commerce Research*, 21(1), 30 | Peer-reviewed PLS-SEM survey (*n*=113 U.S.) | https://doi.org/10.3390/jtaer21010030 | `[VERIFIED-LIVE]` | Open-access MDPI article inspected live via browse; note self-reported stickiness & small *n*=113 limitations. |
| WTP-52 | Deloitte | 2026 | *2026 Digital Media Trends* | Deloitte Insights | Industry survey report (NOT peer-reviewed) | https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey.html | `[UNVERIFIED-DO-NOT-TRUST]` | Landing page confirmed in search; specific churn numbers (41% cancelled, 22% churn-and-return) seen only in a secondary trade summary (Fora Soft), NOT verified inside Deloitte PDF. |
| WTP-53 | Becker, G. S. | 1965 | A Theory of the Allocation of Time | *The Economic Journal*, 75(299), 493–517 | Foundational theory paper | https://doi.org/10.2307/2228949 | `[METADATA-ONLY]` | Verified via Oxford Academic & citation listings. |
| WTP-54 | DeSerpa, A. C. | 1971 | A Theory of the Economics of Time | *The Economic Journal*, 81(324), 828–846 | Foundational theory paper | https://doi.org/10.2307/2230320 | `[METADATA-ONLY]` | Verified via Oxford Academic TOC & EconStor citations. |
| WTP-55 | Abrantes, P. A. L., & Wardman, M. R. | 2011 | Meta-analysis of UK values of travel time: An update | *Transportation Research Part A: Policy and Practice*, 45(1), 1–17 | Meta-analysis (226 studies, 1,749 valuations) | https://doi.org/10.1016/j.tra.2010.08.003 | `[ABSTRACT-ONLY]` | Verified via ResearchGate abstract & IDEAS/RePEc citations. |
| WTP-56 | Small, K. A. | 2012 | Valuation of travel time | *Economics of Transportation*, 1(1–2), 2–14 | Review paper | https://doi.org/10.1016/j.ecotra.2012.09.002 | `[METADATA-ONLY]` | Verified via Scilit, EconStor & IDEAS/RePEc metadata. |
| WTP-57 | Wardman, M., Chintakayala, V. P. K., & de Jong, G. | 2016 | Values of travel time in Europe: Review and meta-analysis | *Transportation Research Part A: Policy and Practice*, 94, 93–111 | Meta-analysis (389 studies, 3,109 valuations) | https://doi.org/10.1016/j.tra.2016.08.019 | `[ABSTRACT-ONLY]` | Verified via IDEAS/RePEc abstract; walk/wait multipliers (1.45/1.70, 1.50/1.76) cited from World Bank meta-analysis PDF snippet. |
| WTP-58 | Whillans, A. V., Dunn, E. W., Smeets, P., Bekkers, R., & Norton, M. I. | 2017 | Buying time promotes happiness | *PNAS*, 114(32), 8523–8527 | Multi-country survey (*n*=6,271) + field exp (*n*=60) | https://doi.org/10.1073/pnas.1706541114 | `[ABSTRACT-ONLY]` | Verified via PNAS, PubMed (`PMID: 28739889`), HBS & PMC (`PMC5559044`) snippets. |
| WTP-59 | Goldszmidt, A., List, J. A., Metcalfe, R. D., Muir, I., Smith, V. K., & Wang, J. | 2020 | The Value of Time in the United States: Estimates from Nationwide Natural Field Experiments | *NBER Working Paper* No. 28208 | Working paper / natural field exp (>14M obs) | https://doi.org/10.3386/w28208 | `[VERIFIED-LIVE]` | Official NBER landing page inspected live via browse (~USD 19/hr; 75% after-tax mean / 100% median wage). |

---

*Verification Summary (audited programmatically against the table above):* **59 total unique sources** (`WTP-01`–`WTP-59`): **4** `[VERIFIED-LIVE]` (`WTP-29`, `WTP-45`, `WTP-51`, `WTP-59`), **42** `[ABSTRACT-ONLY]`, **12** `[METADATA-ONLY]`, and **1** `[UNVERIFIED-DO-NOT-TRUST]` (`WTP-52`, industry report). Every `WTP-XX` ID cited in the body appears in the table, and every table ID is cited in the body.
