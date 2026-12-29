# Workstream 1: Behavioral Economics — Evidence Synthesis (Business Foresight v1.3)

**Scope:** Nine core behavioral economics mechanisms relevant to business decision-making, pricing, adoption, retention, and capital allocation.  
**Evidence Standard:** Every author, year, title, venue, DOI/URL, and quoted empirical figure was checked via live web search (`google_search`) and selective publisher/RePEc page browsing (`google:browse`). Where a statistic was not verified directly in primary/abstract text, it is omitted rather than guessed. All examples and counterexamples are entirely fictional and non-private. No manipulative marketing tactics or dark patterns are recommended.

### Verification Status Legend
- **`[VERIFIED-LIVE]`**: Publisher or RePEc record opened directly via `google:browse`; metadata, abstract, and reported figures verified against the live page (note: full paywalled PDFs were not read end-to-end unless noted as Open Access).
- **`[ABSTRACT-ONLY]`**: Metadata, DOI/URL, and abstract/key findings verified via live `google_search` snippets from publisher, PMC, PubMed, NBER, or RePEc records; page not browsed directly.
- **`[METADATA-ONLY]`**: Bibliographic metadata and DOI/URL verified via live `google_search` snippets, without directly viewing the primary abstract.
- **`[UNVERIFIED-DO-NOT-TRUST]`**: Reserved for unverified citations; **0** included in this register (unverified references and guessed statistics were excluded).

### Cross-Workstream Map (Anti-Double-Counting)
- **WS1 (this document — Behavioral Economics):** Loss aversion, Status quo bias, Endowment effect, IKEA effect, Mental accounting, Present bias, Choice overload, Sunk cost fallacy, Ambiguity aversion.
- **WS2 (Organizational Buying Behavior):** Principal-agent problems, Budget ownership, Organizational incentives, Switching costs, Procurement friction, Career and reputational risk, Buying committees, Internal political resistance, Build vs. buy decisions.
- **WS3 (Willingness to Pay):** Revealed vs. stated preferences, Hypothetical bias, Reservation prices, Price sensitivity, Free alternatives, Reference pricing, AI-driven commoditization, Subscription fatigue, Economic value of time savings.
- **WS4 (Decision Economics):** Opportunity cost, Sunk vs. avoidable costs, Marginal decision analysis, Expected value of information (EVOI), Real options, Reversibility, Regret minimization, Resource-constrained entrepreneurship.

---

## 1. Loss Aversion

### 1.1 Scientific definition
Loss aversion is the proposition in prospect theory and reference-dependent preference models that, relative to a neutral reference point, negative changes (losses) receive greater subjective decision weight than equivalent positive changes (gains) of the same magnitude (`BE-01`, `BE-02`). Formally, in cumulative prospect theory (`BE-03`), a piecewise value function $v(x)$ exhibits a kink at $x = 0$ with slope ratio parameter $\lambda > 1$ for losses relative to gains (e.g., $v(-x) = -\lambda v(x)$ for $x > 0$ under linear utility). Expectations-based reference-dependent theory (`BE-04`) extends the reference point from the static status quo to recently held rational expectations about outcomes.

### 1.2 Primary academic sources
- **`BE-01` `[ABSTRACT-ONLY]`** Kahneman, D., & Tversky, A. (1979). *Prospect Theory: An Analysis of Decision under Risk*. Econometrica, 47(2), 263–291. DOI: [10.2307/1914185](https://doi.org/10.2307/1914185) — Foundational theory introducing reference dependence and asymmetric value function.
- **`BE-02` `[ABSTRACT-ONLY]`** Tversky, A., & Kahneman, D. (1991). *Loss Aversion in Riskless Choice: A Reference-Dependent Model*. Quarterly Journal of Economics, 106(4), 1039–1061. DOI: [10.2307/2937956](https://doi.org/10.2307/2937956) — Extension to riskless consumer choice and indifference-curve kinks.
- **`BE-03` `[METADATA-ONLY]`** Tversky, A., & Kahneman, D. (1992). *Advances in Prospect Theory: Cumulative Representation of Uncertainty*. Journal of Risk and Uncertainty, 5(4), 297–323. DOI: [10.1007/BF00122574](https://doi.org/10.1007/BF00122574) — Cumulative prospect theory; widely cited benchmark estimate $\lambda = 2.25$ (reported in `BE-06`).
- **`BE-04` `[ABSTRACT-ONLY]`** Kőszegi, B., & Rabin, M. (2006). *A Model of Reference-Dependent Preferences*. Quarterly Journal of Economics, 121(4), 1133–1165. DOI: [10.1162/qjec.121.4.1133](https://doi.org/10.1162/qjec.121.4.1133) — Endogenous expectation-based reference points.
- **`BE-05` `[VERIFIED-LIVE]`** Brown, A. L., Imai, T., Vieider, F. M., & Camerer, C. F. (2024). *Meta-analysis of Empirical Estimates of Loss Aversion*. Journal of Economic Literature, 62(2), 485–516. DOI: [10.1257/jel.20221698](https://doi.org/10.1257/jel.20221698) — Largest interdisciplinary meta-analysis of $\lambda$ (607 estimates, 150 articles, 1992–2017).
- **`BE-06` `[VERIFIED-LIVE]`** Walasek, L., Mullett, T. L., & Stewart, N. (2024). *A meta-analysis of loss aversion in risky contexts*. Journal of Economic Psychology, 103, 102740. DOI: [10.1016/j.joep.2024.102740](https://doi.org/10.1016/j.joep.2024.102740) — Random-effects meta-analysis of individual risky-choice fitting.
- **`BE-07` `[VERIFIED-LIVE]`** Yechiam, E., & Zeif, D. (2025). *Loss aversion is not robust: A re-meta-analysis*. Journal of Economic Psychology, 107, 102801. DOI: [10.1016/j.joep.2025.102801](https://doi.org/10.1016/j.joep.2025.102801) — Re-analysis of `BE-05` conditioning on symmetry and presentation order.
- **`BE-08` `[ABSTRACT-ONLY]`** Gal, D., & Rucker, D. D. (2018). *The Loss of Loss Aversion: Will It Loom Larger Than Its Gain?*. Journal of Consumer Psychology, 28(3), 497–516. DOI: [10.1002/jcpy.1047](https://doi.org/10.1002/jcpy.1047) — Major skeptical review.
- **`BE-09` `[ABSTRACT-ONLY]`** Mrkva, K., Johnson, E. J., Gächter, S., & Herrmann, A. (2020). *Moderating Loss Aversion: Loss Aversion Has Moderators, But Reports of its Death are Greatly Exaggerated*. Journal of Consumer Psychology, 30(3), 407–428. DOI: [10.1002/jcpy.1156](https://doi.org/10.1002/jcpy.1156) — Large multi-sample moderation study ($N = 17,720$).
- **`BE-10` `[ABSTRACT-ONLY]`** Zeif, D., & Yechiam, E. (2022). *Loss aversion (simply) does not materialize for smaller losses*. Judgment and Decision Making, 17(5), 1015–1042. DOI: [10.1017/S193029750000930X](https://doi.org/10.1017/S193029750000930X) — Experimental test of stake size and list symmetry ($n = 2,001$ in Studies 2–6).
- **`BE-11` `[ABSTRACT-ONLY]`** Ruggeri, K., et al. (2020). *Replicating patterns of prospect theory for decision under risk*. Nature Human Behaviour, 4(6), 622–633. DOI: [10.1038/s41562-020-0886-x](https://doi.org/10.1038/s41562-020-0886-x) — 19-country replication of Kahneman & Tversky (1979) ($n = 4,098$).

### 1.3 Empirical evidence and contradictory findings
The evidence is sharply divided between aggregate support and methodological sensitivity:
- **Broad support:** `BE-05` pooled 607 empirical estimates from 150 articles (1992–2017) across economics, psychology, and neuroscience and reported a mean $\lambda = 1.955$ (95% credible interval `[1.820, 2.102]`), finding that few recorded study-design characteristics substantially correlated with differences in mean estimates. Broader prospect theory patterns also replicated robustly in `BE-11` across 19 countries and 13 languages ($n = 4,098$): 94% of tested items and 12 of 13 theoretical contrasts replicated, albeit with attenuated effect sizes.
- **Individual-level moderators:** Across five samples ($N = 17,720$, four US stratified samples plus European car buyers), `BE-09` found significant loss aversion across all levels of knowledge and experience, though domain/attribute knowledge reduced $\lambda$ and age increased it. On the study's risky-choice task, average $\lambda$ was only slightly above 1 (95% CI `[1.07, 1.17]`).
- **Substantially smaller or null estimates:** Focusing specifically on cumulative prospect theory fitted to individual choices between mixed risky gambles, `BE-06` found poor data quality across much of the literature and a random-effects estimate of only $\lambda = 1.31$ (95% CI `[1.10, 1.53]`), far below the textbook $\lambda = 2.25$ from `BE-03`.
- **Null under symmetric, unordered designs:** Re-analyzing `BE-05`'s dataset across 84 papers (163 estimates, $n = 149,218$), `BE-07` found that strong loss aversion appeared when losses were smaller than gains (asymmetric ranges) and presented in ordered lists; in studies using symmetric gain/loss ranges and unordered items, $\lambda \approx 1.07$ and was **not significantly above 1.0**.
- **Stake-size dependence:** `BE-10` replicated `BE-09` using the original paradigm, but across five studies ($n = 2,001$) with symmetric, randomly ordered gains and losses, found **no loss aversion for small amounts** (up to $20, even when incentivized), weak loss aversion at average losses of $40 (mean $\lambda = 1.16$), and clearer loss aversion at $100 (mean $\lambda = 1.54$). `BE-08` argued broadly that the literature does not support losses universally outweighing equivalent gains across contexts.

### 1.4 Replication limitations and boundary conditions
- **Do not apply a universal "2× constant":** Empirical $\lambda$ spans ~1.07 (symmetric/unordered small stakes) to ~1.96 (aggregate published literature).
- **Stake-size boundary:** Small stakes (e.g., low-dollar A/B tests, minor fee adjustments) frequently produce loss-gain neutrality (`BE-10`).
- **Reference-point ambiguity:** Predictions reverse or vanish if the actor uses a target/expectation other than the current state (`BE-04`), or treats the situation as a choice rather than accept/reject (`BE-10`).
- **Elicitation and publication-bias artifacts:** Asymmetric choice lists, increasing-loss ordering, and poor individual-level estimation inflate reported $\lambda$ (`BE-06`, `BE-07`).

### 1.5 Observable business indicators
- Asymmetric churn/demand elasticity: customers react noticeably more strongly to a price increase of amount $\Delta P$ than to an equivalent discount of $\Delta P$ on the same tier (controlling for contract lock-in).
- Retention of downside-heavy legacy terms or refusal to downgrade/upgrade when a switch entails giving up a valued legacy feature of modest dollar value, even when expected net monetary value is positive.
- Strong preference for guarantees, SLAs, or downside-protection clauses even when expected payout value is far below the forgone benefit or fee premium.

### 1.6 Alternative rational explanations
- **Concave utility over wealth / liquidity constraints:** Risk aversion over large stakes relative to cash reserves or survival thresholds (e.g., ruin risk for an SMB) produces asymmetric sensitivity without psychological loss aversion.
- **Asymmetric costs of downside vs. upside:** In operations, a service outage or data loss often incurs regulatory penalties, customer churn, or reputational damage that genuinely exceed the value of an equivalent speed or efficiency gain.
- **Information/lemons concern:** Rejecting a gamble with a stated downside may reflect skepticism about the seller's unstated odds or quality rather than preference asymmetry.
- **Attention effects ("loss attention"):** Losses may attract more attention and effort without necessarily carrying greater subjective utility weight (see discussion in `BE-10`).

### 1.7 Falsification conditions
The loss-aversion explanation is **falsified** for a given decision if:
1. A symmetric, randomized comparison between equivalent gains and losses (at realistic stakes) shows statistically indistinguishable choice rates ($\lambda \approx 1.0$).
2. The asymmetry disappears once expected cash-flow downside penalties, liquidity constraints, or switching/migration costs are held constant or explicitly insured.
3. Domain experts show identical resistance under unbiased, active-choice framing vs. accept/reject framing.

### 1.8 Practical decision rules
- **Never plug $\lambda = 2.0$ or $2.25$ directly into revenue forecasts.** Model a sensitivity range ($\lambda \in [1.0, 2.0]$) and verify empirically on your customer base.
- **Separate genuine downside risk from perceived loss:** Quantify actual worst-case financial/operational exposure before assuming hesitation is irrational loss aversion.
- **Use transparent, symmetric comparisons:** When presenting product changes, show both concrete features gained and features removed/changed side by side—never fabricate fake loss warnings or artificial deadline threats.
- **De-risk migrations honestly:** Offer reversible pilots, clear SLA benchmarks, or data-portability commitments to address real downside risk rather than relying on fear framing.

### 1.9 Fictional positive example
**Scenario (fictional):** *Northwind Ledger*, a B2B accounting SaaS with 2,400 SMB subscribers paying \$50/month, considers retiring a rarely used PDF-export theme while simultaneously adding automated bank-feed reconciliation worth an objectively measured \$20/month in saved bookkeeping time. Customer interviews and a clean 50/50 split survey show existing customers demand an average \$18/month discount to accept losing the legacy theme, even though new prospective buyers (who never had the theme) value the reconciliation feature at +\$14/month and value the legacy theme at \$0/month. Because all technical migration costs are zero and the two groups differ only in their reference endowment, the asymmetry is consistent with reference-dependent loss aversion around an existing feature.

### 1.10 Fictional counterexample
**Scenario (fictional):** A regional cold-chain distributor refuses to switch from a \$12,000/month monitoring vendor to a newer vendor offering \$10,000/month with promised 15% faster alerts, stating they "cannot risk losing our current reliability." An analyst initially labels this loss aversion. Inspection of contracts reveals that a single undetected refrigeration failure spoils \$80,000 in inventory (uninsured below the deductible), and the newer vendor lacks a contractual uptime SLA or 12-month field track record. The asymmetric weighting of downside vs. upside is fully rational expected-loss and ruin-risk management—not psychological loss aversion.

### 1.11 Applicability across industries
- **SaaS / B2B:** Moderate–high for pricing changes, grandfathering removals, and high-stakes operational migrations; weak for trivial UI tweaks or small add-on discounts.
- **Consumer:** Moderate for major purchases, warranties, and recurring service cancellations; weak/absent for small-stake (\$5–\$20) symmetric offers (`BE-10`).
- **Services:** High when changes affect established client deliverables, service levels, or perceived entitlements.
- **Hardware / Regulated (healthcare, finance, energy):** Often **confounded** with genuine asymmetric regulatory/safety liability and ruin risk; rarely safe to assume pure behavioral bias without legal/actuarial decomposition.

### 1.12 Risks of misuse or double counting
- **With WS1 (Status quo bias, Endowment effect, Sunk cost fallacy):** Loss aversion is frequently proposed as an *underlying mechanism* for both status quo bias and the endowment effect. Never sum separate "penalties" for loss aversion, status quo bias, and endowment effect on the same decision.
- **With WS2 (Career and reputational risk, Switching costs):** Managers avoiding downside career penalties under asymmetric incentives appear loss-averse at the firm level even with risk-neutral personal utility.
- **With WS3 (Reference pricing):** Price-increase vs. price-decrease asymmetry is routinely modeled identically in reference-pricing literature—count it once.
- **With WS4 (Regret minimization, Opportunity cost):** Real downside risk and asymmetric loss payoffs belong in expected-value/ruin calculations, not double-counted as a behavioral bias.

---

## 2. Status Quo Bias

### 2.1 Scientific definition
Status quo bias (SQB) is the disproportionate preference for maintaining the current or previously selected state of affairs—or a pre-selected default—over objectively equivalent or superior alternatives (`BE-12`, `BE-16`). It manifests both when actors stick with a prior choice (active retention) and when they passively accept a pre-selected default option (opt-in vs. opt-out asymmetry).

### 2.2 Primary academic sources
- **`BE-12` `[METADATA-ONLY]`** Samuelson, W., & Zeckhauser, R. (1988). *Status Quo Bias in Decision Making*. Journal of Risk and Uncertainty, 1(1), 7–59. DOI: [10.1007/BF00055564](https://doi.org/10.1007/BF00055564) — Foundational controlled experiments and field evidence (benefit plans, investments).
- **`BE-13` `[ABSTRACT-ONLY]`** Xiao, Q., Lam, C. S., Piara, M., & Feldman, G. (2021). *Revisiting status quo bias: Replication of Samuelson and Zeckhauser (1988)*. Meta-Psychology, 5. DOI: [10.15626/MP.2020.2470](https://doi.org/10.15626/MP.2020.2470) — Close replication of four scenarios from `BE-12`.
- **`BE-14` `[ABSTRACT-ONLY]`** Madrian, B. C., & Shea, D. F. (2001). *The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior*. Quarterly Journal of Economics, 116(4), 1149–1187. DOI: [10.1162/003355301753265543](https://doi.org/10.1162/003355301753265543) — Landmark field study on automatic enrollment defaults.
- **`BE-15` `[METADATA-ONLY]`** Johnson, E. J., & Goldstein, D. (2003). *Do Defaults Save Lives?*. Science, 302(5649), 1338–1339. DOI: [10.1126/science.1091721](https://doi.org/10.1126/science.1091721) — Classic cross-country organ-donation default comparison.
- **`BE-16` `[VERIFIED-LIVE]`** Jachimowicz, J. M., Duncan, S., Weber, E. U., & Johnson, E. J. (2019). *When and why defaults influence decisions: a meta-analysis of default effects*. Behavioural Public Policy, 3(2), 159–186. DOI: [10.1017/bpp.2018.43](https://doi.org/10.1017/bpp.2018.43) — Open-access meta-analysis of 58 default datasets (55 studies, 35 articles, $n = 73,675$).
- **`BE-17` `[ABSTRACT-ONLY]`** Maier, M., Bartoš, F., Stanley, T. D., Shanks, D. R., Harris, A. J. L., & Wagenmakers, E.-J. (2022). *No evidence for nudging after adjusting for publication bias*. PNAS, 119(31), e2200300119. DOI: [10.1073/pnas.2200300119](https://doi.org/10.1073/pnas.2200300119) — Publication-bias re-analysis of the broader nudge literature.
- **`BE-18` `[METADATA-ONLY]`** Chandrashekar, S. P., Adelina, N., Zeng, S., Chiu, Y. Y. E., Leung, G. Y. S., Henne, P., Cheng, B. L., & Feldman, G. (2023). *Defaults versus framing: Revisiting Default Effect and Framing Effect with replications and extensions of Johnson and Goldstein (2003) and Johnson, Bellman, and Lohse (2002)*. Meta-Psychology, 7. DOI: [10.15626/mp.2022.3108](https://doi.org/10.15626/mp.2022.3108) — Modern replication/extension testing default vs. framing mechanisms.

### 2.3 Empirical evidence and contradictory findings
- **Classic and replication evidence for SQB:** `BE-12` documented strong preference for options labeled as the status quo across hypothetical and field choices. `BE-13` closely replicated four of those scenarios and found **strong empirical support in 3 of 4** (budget allocation, investment portfolios, college jobs), but **failed to find substantial support** in the wagon-color choice scenario.
- **Field evidence on defaults:** In `BE-14`, switching new hires to automatic 401(k) enrollment raised participation substantially—corroborated across secondary policy reviews (e.g., Urban Institute, Boston College CRR) as rising from 49% to 86% among newly hired employees—with many participants sticking to the default contribution rate and default fund allocation.
- **Meta-analytic magnitude AND extreme heterogeneity:** `BE-16` pooled 58 datasets ($n = 73,675$) comparing opt-out vs. opt-in defaults and found a medium-to-large average effect: Cohen's $d = 0.68$ (95% CI `[0.53, 0.83]`, $p < 0.001$; three-level model $d^+ = 0.63$, 95% CI `[0.47, 0.80]`). Across the 38 binary datasets, Cramér's $V^+ = 0.29$ (`[0.21, 0.37]`), corresponding to an absolute average difference of **+27.24 percentage points**. **Crucially, heterogeneity was extreme** ($I^2 = 98.21\%$ base model; $98.01\%$ three-level): **46** observations were positive and significant, **10 were non-significant**, and **2 were significantly negative**. Trim-and-fill estimated 8 missing studies on the *larger-effect* side ($d^+ = 0.80$, Egger's $t(56) = -0.39, p = 0.69$), though high heterogeneity reduces Egger's reliability.
- **Domain and channel variation (`BE-16`):** Defaults were significantly stronger in **consumer domains** ($b = 0.73$, SE = 0.23, $p = 0.003$) and marginally weaker in **environmental domains** ($b = -0.47$, SE = 0.27, $p = 0.08$). Defaults worked best when activating **endorsement** (perceived expert recommendation), **endowment** (status quo), and **ease** (lower switching effort).
- **Publication-bias skepticism on broader nudging:** In `BE-17`, adjusting a major nudge meta-analysis for publication bias using robust Bayesian model averaging reduced the overall combined nudge effect to $d = 0.04$ (95% credible interval `[0.00, 0.14]`, $\text{BF}_{01} = 0.95$), showing severe publication bias across subdomains and underscoring that non-default nudges—and selective subsets of default studies—must not be extrapolated uncritically.

### 2.4 Replication limitations and boundary conditions
- **Weak/absent when preferences are strong or choices are trivial/salient:** As in `BE-13`'s null wagon-color replication or low-trust contexts where a default signals self-serving intent rather than trusted advice (noted in `BE-16`).
- **Backfire risk:** Defaults can produce negative effects (2 of 58 datasets in `BE-16`) when decision-makers distrust the choice architect or perceive a conflict of interest.
- **Extreme heterogeneity ($I^2 > 98\%$):** An average of +27.24 pp cannot be treated as a forecast for any specific product, plan, or customer segment.

### 2.5 Observable business indicators
- Newly hired or newly onboarded cohorts adopt materially different settings/tiers from legacy cohorts purely due to changed onboarding defaults, even when switching requires minimal steps.
- Low voluntary migration rates to strictly cheaper or higher-performing plans offered by the *same* vendor, with identical contract terms and negligible downtime.
- High retention of pre-selected configurations (e.g., notification settings, backup schedules, allocation tiers) over multi-year horizons despite changing operational needs.

### 2.6 Alternative rational explanations
- **Rational switching, search, and attention costs:** Evaluating alternatives takes real time and cognitive bandwidth; sticking with a "good enough" incumbent can maximize net utility.
- **Implied endorsement / social proof:** When a user lacks expertise, treating an employer's or platform's default as informative advice is Bayes-rational (`BE-14`, `BE-16`).
- **Legacy compatibility and integration risk:** Staying on an older ERP, vendor, or workflow avoids retraining, regression bugs, and downtime.
- **Contractual/procurement barriers:** Auto-renewals locked behind purchase-order cycles or multi-stakeholder sign-offs reflect institutional friction, not cognitive bias.

### 2.7 Falsification conditions
Status quo bias is **falsified** if:
1. Under a randomized assignment with zero switching costs and symmetric, transparent information, the proportion choosing Option A does not differ significantly depending on whether Option A or Option B is labeled/set as the current default.
2. Users switch readily as soon as real search/setup costs (e.g., data migration engineering, downtime risk) are removed or compensated.
3. Differences between cohorts vanish once trust/endorsement cues are neutralized (e.g., explicit "no default recommended — active choice required").

### 2.8 Practical decision rules
- **Use benign, transparent defaults:** Pre-select the option that best serves the typical customer's objective interest (e.g., security-on, sensible backup frequency), and clearly disclose alternatives. Never use sneaky opt-out billing or hard-to-cancel defaults (dark patterns).
- **Measure switching cost vs. pure inertia:** Before blaming "status quo bias" for stalled adoption, audit the exact time, IT effort, and approval steps required to switch.
- **Use active choice when preferences diverge sharply:** When no single default fits most customers safely, ask for an explicit selection rather than guessing and relying on inertia.
- **Re-test locally:** Because $I^2 > 98\%$ (`BE-16`), always pilot default changes with a small ethical holdout rather than importing a textbook lift.

### 2.9 Fictional positive example
**Scenario (fictional):** *HarborDesk*, a mid-market ticketing platform, ships two equally priced routing configurations: "Round-Robin" and "Skills-Based." Both take one click to toggle with zero downtime or retraining, and platform documentation states neither is recommended over the other. In a clean A/B onboarding experiment across 600 comparable teams, teams defaulted to Round-Robin keep Round-Robin at 81% after 90 days, while teams defaulted to Skills-Based keep Skills-Based at 77% after 90 days, even though median ticket-resolution time is identical across both modes. Because switching costs are trivial and the preference reverses cleanly with the default label, this reflects status quo / default bias.

### 2.10 Fictional counterexample
**Scenario (fictional):** *CedarMed Billing* notices that 92% of clinic clients remain on Version 2.0 of its billing connector rather than upgrading to the free, faster Version 3.0. Leadership assumes status quo bias. An operational audit reveals that upgrading requires clinics to recertify EDI mappings with three insurers (approx. 14 staff hours) and freeze claims submission for 24 hours during month-end. When CedarMed later automates EDI recertification and allows side-by-side testing, 68% of clinics upgrade within 60 days. The original inertia was rational switching cost and operational risk, not bias.

### 2.11 Applicability across industries
- **SaaS / B2B:** Very high for onboarding configuration, security/privacy settings, and renewal inertia (confounded with switching costs).
- **Consumer:** High in financial services, telecom, utilities, and subscriptions; weaker for strongly held personal preferences (food, aesthetics).
- **Services:** Moderate–high in recurring retainers and advisory packages where active re-scoping is rare.
- **Hardware / Regulated:** Frequently dominated by compliance recertification, validation costs, and institutional risk aversion rather than pure SQB.

### 2.12 Risks of misuse or double counting
- **With WS1 (Loss aversion, Endowment effect):** Defaults operate simultaneously through *endorsement*, *ease*, and *endowment/loss aversion* (`BE-16`). Counting SQB separately from loss aversion or endowment effect overstates total behavioral friction.
- **With WS2 (Switching costs, Procurement friction, Internal political resistance):** What looks like "organizational status quo bias" is often literally switching costs, PO approval latency, or veto power inside a buying committee.
- **With WS3 (Subscription fatigue):** Auto-renewal stickiness should be separated into inertia/friction vs. genuine ongoing utility; avoid conflating passive non-cancellation with high WTP.
- **With WS4 (Reversibility, Opportunity cost):** Staying put is often rational when switching is irreversible or evaluating alternatives carries high opportunity cost.

---

## 3. Endowment Effect

### 3.1 Scientific definition
The endowment effect is the empirical disparity in which individuals place a higher valuation on a good they own or are endowed with (minimum **willingness to accept**, WTA, to give it up) than on an identical good they do not own (maximum **willingness to pay**, WTP, to acquire it), violating standard Hicksian invariance when income effects and transaction costs are negligible (`BE-19`, `BE-24`).

### 3.2 Primary academic sources
- **`BE-19` `[ABSTRACT-ONLY]`** Kahneman, D., Knetsch, J. L., & Thaler, R. H. (1990). *Experimental Tests of the Endowment Effect and the Coase Theorem*. Journal of Political Economy, 98(6), 1325–1348. DOI: [10.1086/261737](https://doi.org/10.1086/261737) — Classic coffee-mug and induced-value token market experiments.
- **`BE-20` `[ABSTRACT-ONLY]`** Plott, C. R., & Zeiler, K. (2005). *The Willingness to Pay–Willingness to Accept Gap, the "Endowment Effect," Subject Misconceptions, and Experimental Procedures for Eliciting Valuations*. American Economic Review, 95(3), 530–545. DOI: [10.1257/0002828054201387](https://doi.org/10.1257/0002828054201387) — Landmark procedural critique showing elimination of mug WTA–WTP gap.
- **`BE-21` `[METADATA-ONLY]`** Isoni, A., Loomes, G., & Sugden, R. (2011). *The Willingness to Pay—Willingness to Accept Gap, the "Endowment Effect," Subject Misconceptions, and Experimental Procedures for Eliciting Valuations: Comment*. American Economic Review, 101(2). DOI: [10.1257/aer.101.2.991](https://doi.org/10.1257/aer.101.2.991) — Comment showing gaps persist for lotteries under Plott & Zeiler procedures.
- **`BE-22` `[ABSTRACT-ONLY]`** List, J. A. (2003). *Does Market Experience Eliminate Market Anomalies?*. Quarterly Journal of Economics, 118(1), 41–71. DOI: [10.1162/00335530360535144](https://doi.org/10.1162/00335530360535144) — Field experiments in sports-card/memorabilia markets.
- **`BE-23` `[ABSTRACT-ONLY]`** Tunçel, T., & Hammitt, J. K. (2014). *A new meta-analysis on the WTP/WTA disparity*. Journal of Environmental Economics and Management, 68(1), 175–187. DOI: [10.1016/j.jeem.2014.06.001](https://doi.org/10.1016/j.jeem.2014.06.001) — Meta-analysis of log(WTA/WTP) across goods and designs.
- **`BE-24` `[ABSTRACT-ONLY]`** Marzilli Ericson, K. M., & Fuster, A. (2014). *The Endowment Effect*. Annual Review of Economics, 6(1), 555–579. DOI: [10.1146/annurev-economics-080213-041320](https://doi.org/10.1146/annurev-economics-080213-041320) — Authoritative economics review synthesizing loss aversion and expectation-based theories.
- **`BE-25` `[METADATA-ONLY]`** Morewedge, C. K., & Giblin, C. E. (2015). *Explanations of the endowment effect: an integrative review*. Trends in Cognitive Sciences, 19(6), 339–348. DOI: [10.1016/j.tics.2015.04.004](https://doi.org/10.1016/j.tics.2015.04.004) — Cognitive-science review evaluating ownership, attention, and memory accounts vs. loss aversion.

### 3.3 Empirical evidence and contradictory findings
- **Classic demonstration:** `BE-19` showed that randomly endowing half of participants with consumption goods (e.g., coffee mugs) yielded substantially less trading volume than the Coase theorem predicts, while markets for induced-value cash tokens cleared at predicted volumes—ruling out simple transaction costs inside the lab.
- **Meta-analytic pattern:** `BE-23` confirmed that the WTA/WTP disparity is **not solely** an artifact of hypothetical or weak survey methods, **but** is systematically **smaller** for: (a) ordinary private goods compared to public/non-market goods, (b) subjects with real-market or repeated-trial experience, (c) incentive-compatible elicitation mechanisms, and (d) more recent studies (partly beyond coded design improvements).
- **Procedural null challenge:** `BE-20` argued that subject misconceptions drive reported gaps; using modified Becker-DeGroot-Marschak (BDM) procedures, anonymity, paid practice rounds, and extensive training, they observed **no statistically significant WTA–WTP gap** for mugs or lotteries.
- **Mixed replications of the null:** Subsequent work challenged the universality of `BE-20`: `BE-21` found that gaps persisted for lotteries even under Plott & Zeiler's own procedures (noted in `BE-24` literature review and secondary replication summaries).
- **Market-experience erosion:** In naturally occurring trading-card and memorabilia markets, `BE-22` found that intense trading experience largely eliminated the endowment effect, and experimental tests pointed to a **treatment effect of experience** (not merely selection).
- **Competing psychological mechanism:** `BE-25` argued that psychological ownership, self-association, and asymmetric attribute attention (sellers focusing on positive features, buyers on price/flaws) can generate WTA > WTP gaps even **without** invoking loss aversion.

### 3.4 Replication limitations and boundary conditions
- **Shrinks or vanishes with trading experience and exchange-goods:** Items held explicitly for resale (dealers, arbitrageurs, procurement desks) rarely exhibit an endowment effect (`BE-22`, `BE-24`).
- **Sensitive to close substitutes:** Goods lacking close market substitutes (unique IP, health, bespoke environmental outcomes) show far larger WTA/WTP gaps than ordinary commodities (`BE-23`).
- **Sensitive to elicitation training:** Poorly explained buy/sell auctions exaggerate gaps (`BE-20`, `BE-23`).

### 3.5 Observable business indicators
- Founders, product teams, or asset owners demand valuations for internal assets, legacy products, or patents far above third-party buyer offers—even after seeing objective comparables.
- Customers who complete a genuine hands-on trial with an ordinary, easily substitutable product show higher retention/conversion when discontinuing feels like losing an already-integrated workflow compared to cold buyers.
- M&A or divestiture deadlocks where sellers price a non-strategic business unit above its DCF value while refusing to repurchase equivalent assets at the same price.

### 3.6 Alternative rational explanations
- **Income/wealth effects and limited substitutability:** Under standard neoclassical theory (Hanemann's substitution effect, noted in `BE-23`), when a good is unique and lacks close substitutes, WTA can legitimately exceed WTP substantially.
- **Asymmetric information / lemon avoidance:** Owners know an asset's maintenance history and true quality better than outside buyers, rationally discounting bids or holding out to avoid adverse selection.
- **Transaction, search, and replacement costs:** Replacing a configured physical or software asset incurs real procurement, setup, and downtime costs that make selling price legitimately exceed buying price.
- **Strategic bargaining:** Sellers state high WTA and buyers state low WTP to capture surplus in negotiation (not a preference anomaly).

### 3.7 Falsification conditions
The endowment effect is **falsified** if:
1. Experienced market participants buying and selling the identical, substitutable good show WTA ≈ WTP under incentive-compatible, trained elicitation.
2. Observed gaps disappear once replacement/setup costs and asymmetric-information discounts are subtracted.
3. Assigning a good purely for resale/exchange (no personal use or psychological ownership) yields the same gap as consumption ownership—if it does, the driver is strategic bargaining or market friction, not endowment.

### 3.8 Practical decision rules
- **Always separate buyer WTP from seller WTA in business cases.** Do not assume a customer's willingness to pay to *acquire* a new feature equals what they would demand to *give it up* (`BE-23`, `BE-24`).
- **Use blind third-party valuations for divestitures/internal assets:** Ask decision-makers "If we did not own this unit/tool today and held its cash equivalent, would we buy it at this price?"
- **Offer honest trials, not manipulative traps:** Free trials legitimately resolve uncertainty and let customers verify fit; pair them with transparent billing and one-click cancellation so conversion reflects real value rather than friction.
- **Account for market experience:** Expect negligible endowment effects in professional B2B commodity procurement or secondary dealer markets (`BE-22`).

### 3.9 Fictional positive example
**Scenario (fictional):** *Loomline Furnishings* offers an ergonomic home-office chair (\$600 retail, easily resold, abundant close substitutes) to two randomized groups of first-time remote-worker buyers. One group receives a no-obligation 14-day home loan and is asked their minimum compensation to return it immediately on day 14 (WTA); the other group tests the identical chair for 20 minutes in a showroom and states their maximum purchase price (WTP). Even after removing return shipping hassle and training both groups on an incentive-compatible BDM price rule, median day-14 WTA (\$510) substantially exceeds median showroom WTP (\$340)—consistent with a brief-ownership endowment effect on a non-dealer consumer sample (note: partially confounded with reduced fit uncertainty from 14 days of use, which must be controlled in a follow-up test).

### 3.10 Fictional counterexample
**Scenario (fictional):** A SaaS company tries to sell 200 spare enterprise software licenses on a secondary transfer market at \$400 each, while comparable brokers offer only \$260. An internal advisor diagnoses "endowment effect." Review shows the company is already an active, experienced license broker executing 40+ transfers per year, and the \$140 gap reflects vendor transfer fees (\$65), license-audit compliance indemnity (\$50), and broker spread (\$25). After net fees, WTA (\$260) equals WTP (\$260). No endowment effect exists.

### 3.11 Applicability across industries
- **SaaS / B2B:** Low in experienced commodity procurement; moderate for end-user tools after deep workflow integration (hard to disentangle from switching costs and customization).
- **Consumer:** Moderate–high for durable, identity-linked, or unique goods among novices; low for routine, substitutable items.
- **Services:** Moderate when clients hold legacy personalized access, dedicated account teams, or historical entitlements.
- **Hardware / Regulated:** High in real estate, unique patents/spectrum, and specialized equipment—though heavily driven by **limited substitutability** and information asymmetry rather than pure psychology.

### 3.12 Risks of misuse or double counting
- **With WS1 (Loss aversion, IKEA effect, Status quo bias):** Classic literature treats endowment effect as a manifestation of loss aversion (`BE-19`, `BE-24`), though `BE-25` distinguishes ownership/attention mechanisms. Do not stack endowment effect + loss aversion + IKEA effect as three independent multipliers on valuation.
- **With WS2 (Switching costs):** In B2B trials, higher conversion after onboarding often reflects real data migration/setup costs rather than psychological endowment.
- **With WS3 (Reservation prices, Hypothetical bias, Revealed vs. stated preferences):** Un-trained WTA/WTP surveys conflate endowment effects with strategic misstatement and hypothetical bias (`BE-20`, `BE-23`).

---

## 4. IKEA Effect

### 4.1 Scientific definition
The IKEA effect is the increase in valuation (willingness to pay and/or liking) that individuals assign to products they personally assembled, built, or co-created compared to objectively identical pre-assembled or third-party-made equivalents (`BE-26`, `BE-32`). It is conceptually linked to effort justification, feelings of competence (`BE-27`), psychological ownership (`BE-28`), and self-concept association (`BE-29`).

### 4.2 Primary academic sources
- **`BE-26` `[ABSTRACT-ONLY]`** Norton, M. I., Mochon, D., & Ariely, D. (2012). *The IKEA effect: When labor leads to love*. Journal of Consumer Psychology, 22(3), 453–460. DOI: [10.1016/j.jcps.2011.08.002](https://doi.org/10.1016/j.jcps.2011.08.002) — Four lab studies (IKEA boxes, origami, Legos) naming the effect and testing completion boundary.
- **`BE-27` `[METADATA-ONLY]`** Mochon, D., Norton, M. I., & Ariely, D. (2012). *Bolstering and restoring feelings of competence via the IKEA effect*. International Journal of Research in Marketing, 29(4), 363–369. DOI: [10.1016/j.ijresmar.2012.05.001](https://doi.org/10.1016/j.ijresmar.2012.05.001) — Competence-signaling mechanism.
- **`BE-28` `[METADATA-ONLY]`** Sarstedt, M., Neubert, D., & Barth, K. (2017). *The IKEA effect. A conceptual replication*. Journal of Marketing Behavior, 2(4), 307–312. DOI: [10.1561/107.00000039](https://doi.org/10.1561/107.00000039) — Conceptual replication highlighting psychological ownership mediation.
- **`BE-29` `[ABSTRACT-ONLY]`** Marsh, L. E., Kanngiesser, P., & Hood, B. (2018). *When and how does labour lead to love? The ontogeny and mechanisms of the IKEA effect*. Cognition, 170, 245–253. DOI: [10.1016/j.cognition.2017.10.012](https://doi.org/10.1016/j.cognition.2017.10.012) — Developmental study showing emergence at age 5; questions effort-amount moderation.
- **`BE-30` `[METADATA-ONLY]`** Raghoebar, S., van Kleef, E., & de Vet, E. (2017). *Self-crafting vegetable snacks: Testing the IKEA-effect in children*. British Food Journal, 119(6), 1301–1312. DOI: [10.1108/bfj-09-2016-0443](https://doi.org/10.1108/bfj-09-2016-0443) — Null finding for self-crafted vegetable liking/intake in children.
- **`BE-31` `[ABSTRACT-ONLY]`** Brunner, F., Gamm, F., & Mill, W. (2023). *MyPortfolio: The IKEA effect in financial investment decisions*. Journal of Banking & Finance, 154, 106529. DOI: [10.1016/j.jbankfin.2022.106529](https://doi.org/10.1016/j.jbankfin.2022.106529) — Preregistered null on valuation and trading in financial portfolios.
- **`BE-32` `[ABSTRACT-ONLY]`** Pelled, A. (2025). *Labor Leads to Love, Right? A Meta-Analysis of the IKEA Effect*. Psychology & Marketing (DOI prefix `mar`). DOI: [10.1002/mar.70064](https://doi.org/10.1002/mar.70064) — Meta-analysis of $k = 55$ studies ($N = 5,454$).

### 4.3 Empirical evidence and contradictory findings
- **Meta-analytic baseline:** `BE-32` synthesized $k = 55$ empirical studies ($N = 5,454$) and reported a significant moderate average effect of self-assembly labor on valuation: $d = 0.57$ ($p < 0.005$), alongside increases in liking, self-concept, and perceived ownership. Effects were reported as robust across customization and tangibility moderators.
- **Foundational completion boundary:** `BE-26` showed that participants valued amateurish self-assembled creations near experts' creations *only when tasks were successfully completed*; when creations were destroyed or left incomplete, the IKEA effect dissipated.
- **Replications and mechanism debates:** `BE-28` conceptually replicated higher WTP and psychological ownership (though in a customer-empowerment context, incompletion did not significantly eliminate the effect, whereas destruction strongly reduced it). Conversely, `BE-29` found in children that the bias emerges around age 5 (with self-concept development) and was **not** moderated by amount of effort invested nor explained by ownership alone.
- **Null findings and domain failures:** In a preregistered experiment on self-built financial portfolios, `BE-31` found **no IKEA effect on either portfolio valuation or trading decisions**, demonstrating that lab consumer-goods results do not transfer automatically to abstract financial assets. `BE-30` similarly found no IKEA effect on liking or eating vegetable snacks among children. As of late 2026, large-scale preregistered multi-site direct replications of the original `BE-26` lab tasks remain scarce.

### 4.4 Replication limitations and boundary conditions
- **Task completion is critical:** Frustrating, overly complex, or failed self-onboarding/DIY destroys the effect and reduces satisfaction (`BE-26`, `BE-28`).
- **Limited transfer to abstract/financial products:** Null preregistered results in finance (`BE-31`) warn against assuming configuration labor boosts WTP for digital/financial products.
- **Creator-vs-buyer blind spot:** Creators overvalue their own work, *not* necessarily what third-party buyers will pay (`BE-26`).
- **Publication/small-sample risk:** Early literature relied heavily on small student/lab samples; field RCTs in B2B software remain sparse.

### 4.5 Observable business indicators
- Internal engineering/product teams consistently rate in-house tools, templates, or custom features higher in value and polish than external evaluators or paying buyers do ("not-invented-here" bias).
- Users who successfully complete guided workspace configuration exhibit stronger attachment or higher self-reported valuation than users handed an identical pre-built workspace—*provided* completion rates are high.
- High abandonment or negative NPS when DIY setup is pushed past users' skill or time threshold.

### 4.6 Alternative rational explanations
- **True preference fit / customization utility:** Self-configured products actually fit the user's specific workflow or tastes better than generic off-the-shelf versions.
- **Reduced asymmetric information:** Builders understand the exact components, assumptions, and quality of what they built, reducing quality uncertainty relative to a black-box vendor offering.
- **Learning / capability acquisition:** Completing a build transfers reusable internal skill or lowers future maintenance costs.
- **Lower cash price trade-off:** Choosing DIY (like flat-pack furniture) often reflects genuine preference to save money in exchange for labor, not overvaluation of the finished object.

### 4.7 Falsification conditions
The IKEA effect is **falsified** if:
1. Blind external reviewers and the creators themselves assign indistinguishable valuations to self-built vs. identically configured pre-built items.
2. Valuation increases disappear once functional customization/preference fit is held strictly constant (non-customizable identical output).
3. Users completing an assembly task report *lower* valuation or satisfaction than passive recipients because the labor is perceived as an uncompensated chore.

### 4.8 Practical decision rules
- **Never impose artificial busywork to "manufacture attachment."** Self-configuration must be fast, genuinely useful, and reliably completable (`BE-26`).
- **Require external benchmarking for build-vs-buy decisions:** Have non-authors evaluate internally built tools against external alternatives using blind scorecards to counteract creator overvaluation.
- **Separate completion friction from engagement:** Monitor setup completion rate carefully; incomplete self-service destroys value rather than creating it.
- **Validate in-domain before relying on the effect:** Do not extrapolate `BE-32`'s $d = 0.57$ from physical crafts directly to B2B SaaS or financial products (`BE-31`).

### 4.9 Fictional positive example
**Scenario (fictional):** *CraftGrid*, a consumer shelving brand, tests two identical non-customizable modular wall-organizer kits priced at \$80. Group A receives a pre-assembled box; Group B completes a 12-minute, 100%-completable guided assembly. Both groups end up with functionally identical organizers inspected by a blinded quality tester. In a subsequent blinded valuation elicitation for a second identical organizer, Group B's median liking and stated WTP exceed Group A's significantly, while independent observers see zero quality difference between the two builds—matching the classic completion-dependent IKEA effect.

### 4.10 Fictional counterexample
**Scenario (fictional):** A mid-size logistics firm insists on using its in-house spreadsheet-and-script routing tool rather than switching to a \$2,000/month SaaS competitor. Management suspects IKEA effect ("the ops lead built it"). A technical audit shows the in-house tool handles three idiosyncratic regional customs rules that the SaaS vendor does not support and would require \$45,000 in custom API work to replicate. The preference is rational preference-fit and customization utility, not irrational attachment to labor.

### 4.11 Applicability across industries
- **SaaS / B2B:** Strongest as a **warning about internal teams** (overvaluing in-house builds during build-vs-buy decisions); mixed/unproven as a customer-facing pricing lever (`BE-31`).
- **Consumer:** Moderate for physical DIY, kits, crafts, and meal-prep kits where tasks are enjoyable and completable (`BE-32`); weaker for unappealing chores or young children (`BE-30`).
- **Services:** Relevant in co-designed workshops or strategy engagements where stakeholder buy-in depends on authorship, provided goals are clear.
- **Hardware / Regulated:** Mostly dangerous as an internal R&D bias; external safety/compliance certification constrains amateur DIY value.

### 4.12 Risks of misuse or double counting
- **With WS1 (Endowment effect, Sunk cost fallacy):** Self-building simultaneously creates psychological ownership (endowment), past effort (sunk cost), and creator pride (IKEA effect). Never add them together as separate valuation premiums.
- **With WS2 (Build vs. buy decisions, Internal political resistance):** What looks like IKEA effect in enterprises often overlaps with engineering career incentives, headcount protection, and ownership politics.
- **With WS3 (Economic value of time savings):** Pushing DIY labor onto customers destroys value if customers value their saved time higher than any psychological enjoyment of assembly.

---

## 5. Mental Accounting

### 5.1 Scientific definition
Mental accounting is the set of cognitive operations used by individuals and households to code, categorize, evaluate, and track financial activities across non-fungible "mental accounts" (e.g., windfall vs. salary, food vs. entertainment, exceptional vs. ordinary expenses), systematically violating the standard economic principle of **fungibility of money** (`BE-33`, `BE-35`, `BE-38`). It also encompasses *transaction utility* (evaluating a deal against a reference price separately from acquisition utility; `BE-33`) and the *pain of paying* / payment-consumption coupling (`BE-34`).

### 5.2 Primary academic sources
- **`BE-33` `[ABSTRACT-ONLY]`** Thaler, R. H. (1985). *Mental Accounting and Consumer Choice*. Marketing Science, 4(3), 199–214. DOI: [10.1287/mksc.4.3.199](https://doi.org/10.1287/mksc.4.3.199) — Foundational model introducing transaction utility, hedonic framing, and household budgeting.
- **`BE-34` `[ABSTRACT-ONLY]`** Prelec, D., & Loewenstein, G. (1998). *The Red and the Black: Mental Accounting of Savings and Debt*. Marketing Science, 17(1), 4–28. DOI: [10.1287/mksc.17.1.4](https://doi.org/10.1287/mksc.17.1.4) — Double-entry mental accounting, prepayment, and the "pain of paying."
- **`BE-35` `[METADATA-ONLY]`** Thaler, R. H. (1999). *Mental accounting matters*. Journal of Behavioral Decision Making, 12(3), 183–206. URL: [PDF archive copy](http://houdekpetr.cz/!data/public_html/papers/economics_psychology/Thaler-1999.pdf) — Canonical synthesis review (Wiley SICI DOI truncated in search snippets; omitted to avoid guessing).
- **`BE-36` `[ABSTRACT-ONLY]`** Sussman, A. B., & Alter, A. L. (2012). *The Exception Is the Rule: Underestimating and Overspending on Exceptional Expenses*. Journal of Consumer Research, 39(4), 800–814. DOI: [10.1086/665833](https://doi.org/10.1086/665833) — Seven studies on exceptional vs. ordinary purchase budgets.
- **`BE-37` `[METADATA-ONLY]`** Hastings, J. S., & Shapiro, J. M. (2013). *Fungibility and Consumer Choice: Evidence from Commodity Price Shocks*. Quarterly Journal of Economics, 128(4), 1449–1498. DOI: [10.1093/qje/qjt018](https://doi.org/10.1093/qje/qjt018) (2012 NBER WP 18248 titled *Mental Accounting and Consumer Choice: Evidence from Commodity Price Shocks*, DOI: [10.3386/w18248](https://doi.org/10.3386/w18248)) — Field panel evidence from gasoline grade switching under price shocks. *(DOI corrected during live Crossref audit; initial draft mistakenly listed `qjt020`, which belongs to Mian, Rao, & Sufi 2013.)*
- **`BE-38` `[VERIFIED-LIVE]`** Hastings, J., & Shapiro, J. M. (2018). *How Are SNAP Benefits Spent? Evidence from a Retail Panel*. American Economic Review, 108(12), 3493–3540. DOI: [10.1257/aer.20170866](https://doi.org/10.1257/aer.20170866) — Flagship retail panel causal test rejecting fungibility.
- **`BE-39` `[ABSTRACT-ONLY]`** Priolo, G., et al. (2026). *The Robustness of Mental Accounting Across 21 Countries*. Journal of Consumer Research, Article ucag022. DOI: [10.1093/jcr/ucag022](https://doi.org/10.1093/jcr/ucag022) — Large-scale cross-country replication ($N = 5,589$, 21 countries).

### 5.3 Empirical evidence and contradictory findings
- **Strong field rejection of fungibility:** Using detailed retail panel records and three causal designs, `BE-38` showed that the marginal propensity to consume SNAP-eligible food (MPCF) out of SNAP benefits is **0.5 to 0.6**, whereas the MPCF out of cash income is much smaller—**even for inframarginal households** whose benefits are strictly less than their regular food spending (where benefits are economically equivalent to cash). Similarly, `BE-37` documented non-fungible budgeting using household gasoline-grade switching during commodity price shocks.
- **High cross-country replicability (with nuance):** Testing seven canonical mental-accounting scenarios across 5,589 participants in 21 countries, `BE-39` found a **100% replication rate** across scenarios in hierarchical Bayesian meta-analysis and **90.5% (133/147)** of unpooled country-level estimates statistically significant—exceeding typical social-science replication rates.
- **Cross-country moderation and attenuation:** Crucially, `BE-39` also found that effect sizes were **attenuated** relative to classic single-country studies and were **weaker in lower-income countries** than in higher-income countries. Furthermore, multidimensional scaling revealed mental accounting is *not* a single monolithic bias: it varies along three distinct dimensions (individual vs. interactive social context, deciding for self vs. other, and setting vs. evaluating prices).
- **Malleability of accounts:** `BE-36` showed across seven studies that people are fairly strict with ordinary recurring budgets but underestimate and overspend on purchases framed as "exceptional."

### 5.4 Replication limitations and boundary conditions
- **Tighter budgets reduce mental slack:** Lower-income countries show weaker classic mental-accounting effects (`BE-39`), likely because tighter liquidity constrains discretionary compartmentalization.
- **Context-dependent structure:** Labeling effects vary across social vs. solo decisions and self vs. other decisions (`BE-39`).
- **Prepayment decoupling varies:** Flat-rate prepayment reduces the "pain of paying" (`BE-34`), but consumers still re-evaluate salience when bills arrive annually or when utilization drops sharply.

### 5.5 Observable business indicators
- Identical dollar-value savings or expenses trigger vastly different buyer responses depending on category (e.g., willingness to travel/negotiate for \$50 off a \$200 item, but not \$50 off a \$5,000 item) or income source (tax refund/bonus/grant vs. operating cash).
- Customers spend far more freely from labeled credits, gift balances, or "innovation/pilot" envelopes than from equivalent general-purpose cash.
- Flat-fee or bundled billing yields different usage patterns than economically equivalent pay-per-use pricing (e.g., lower guilt on unused sessions under prepayment, as discussed in `BE-34` and `BE-35`).

### 5.6 Alternative rational explanations
- **Institutional / legal budget ring-fencing:** In corporations and governments, CapEx vs. OpEx, grant restrictions, department silos, and tax treatment (depreciation vs. expensing) make dollars **genuinely non-fungible**—this is organizational/accounting constraint, *not* cognitive mental accounting.
- **Self-control and delegation heuristic:** Setting category envelopes reduces monitoring cost and helps individuals or households prevent overspending (a boundedly rational commitment device).
- **Liquidity and cash-flow timing:** Credit cards, BNPL, or annual prepayments alter real financing costs and liquidity buffers alongside mental framing.
- **Relative noise / Weber-Fechner perception:** Comparing a \$50 saving against \$5,000 can rationally reflect higher search/opportunity cost associated with larger purchases when effort is proportional to cognitive complexity.

### 5.7 Falsification conditions
Mental accounting is **falsified** if:
1. Marginal propensity to spend on category X is statistically identical out of an inframarginal restricted credit/voucher vs. an equivalent unrestricted cash transfer.
2. Customers evaluate an identical \$X discount/surcharge identically across payment labels, framing as "exceptional vs. recurring," and base-price levels once financing/tax/accounting rules are held constant.

### 5.8 Practical decision rules
- **Verify legal/accounting fungibility first:** In B2B, check actual GAAP/tax treatment (CapEx/OpEx) and formal budget ownership (WS2) before calling a spending silo "mental accounting."
- **Align pricing transparency with customer value:** Choose flat-rate vs. usage-based pricing based on predictable budgeting and fair risk-sharing—not to obscure total cost or exploit reduced pain of paying.
- **Avoid deceptive fee partitioning:** Present all-in pricing cleanly; do not split mandatory fees into separate buckets to artificially look cheaper.
- **Beware "exceptional expense" bias in internal budgets:** Aggregate one-off project approvals ("exceptions") into a single annual portfolio budget to prevent silent overspending (`BE-36`).

### 5.9 Fictional positive example
**Scenario (fictional):** *BrightSkill*, an online continuing-education provider, runs an observational natural experiment comparing two cohorts of freelance designers earning similar net income. One cohort receives a \$150 unrestricted cash referral bonus; the other receives a \$150 "Professional Learning Credit" that is inframarginal (every participant already spends ≥\$300/year out of pocket on courses, making the credit economically equivalent to cash). Despite identical net wealth and unrestricted transferability of freed-up cash, the Learning Credit cohort spends \$82 more on courses over the next 90 days than the cash-bonus cohort—mirroring the non-fungibility observed in `BE-38`.

### 5.10 Fictional counterexample
**Scenario (fictional):** A mid-market hospital refuses to spend \$40,000 from its IT software budget to buy a cloud analytics tool that saves \$90,000/year in supply-chain waste, even though its facilities department has \$150,000 in unspent capital reserves. An analyst attributes this to mental accounting. Review shows state hospital-bond covenants legally restrict the \$150,000 reserve strictly to physical capital equipment (CapEx), and mid-year cross-department OpEx transfers require board approval next fiscal year. The non-fungibility is real, legal, and institutional—not cognitive mental accounting.

### 5.11 Applicability across industries
- **SaaS / B2B:** Very high risk of **confounding** with real corporate budget silos (WS2); mental accounting applies primarily to SMB owners' personal/business accounts or discretionary credits.
- **Consumer:** Very high—vouchers, store credits, windfalls, BNPL/card separation, and "treat/exceptional" categories (`BE-36`, `BE-38`, `BE-39`).
- **Services:** High in prepaid packages vs. per-session billing (e.g., coaching, wellness, maintenance bundles).
- **Hardware / Regulated:** Mostly dominated by real CapEx/OpEx rules, grant restrictions, and tax accounting rather than psychological mental accounts.

### 5.12 Risks of misuse or double counting
- **With WS2 (Budget ownership, Organizational incentives):** Corporate budget silos are primarily **institutional/WS2**, not psychological mental accounting. Label them carefully.
- **With WS1 (Sunk cost fallacy):** Prepayment decoupling ("already paid for it") links mental accounting directly to utilization-type sunk-cost behavior (`BE-34`, `BE-52`).
- **With WS3 (Reference pricing, Subscription fatigue):** Transaction utility (`BE-33`) overlaps directly with reference pricing; do not count both as separate demand lifts.

---

## 6. Present Bias

### 6.1 Scientific definition
Present bias is a form of dynamically inconsistent time preference in which decision-makers place disproportionate weight on *immediate* utility/costs relative to all future periods, beyond standard exponential discounting (`BE-40`, `BE-41`). In the quasi-hyperbolic ($\beta$–$\delta$) discounting model (`BE-40`), utility over streams $t = 0, 1, 2, \dots$ is evaluated as $U_0 = u_0 + \beta \sum_{t=1}^{\infty} \delta^t u_t$, where $\delta \in (0, 1]$ is the long-run exponential discount factor and $\beta < 1$ captures present bias (time inconsistency). `BE-41` distinguishes **naive** agents (who fail to anticipate their future $\beta < 1$ and repeatedly procrastinate immediate-cost tasks) from **sophisticated** agents (who anticipate it and may seek commitment devices).

### 6.2 Primary academic sources
- **`BE-40` `[METADATA-ONLY]`** Laibson, D. (1997). *Golden Eggs and Hyperbolic Discounting*. Quarterly Journal of Economics, 112(2), 443–478. DOI: [10.1162/003355397555253](https://doi.org/10.1162/003355397555253) — Foundational $\beta$–$\delta$ model and illiquid commitment assets.
- **`BE-41` `[VERIFIED-LIVE]`** O'Donoghue, T., & Rabin, M. (1999). *Doing It Now or Later*. American Economic Review, 89(1), 103–124. DOI: [10.1257/aer.89.1.103](https://doi.org/10.1257/aer.89.1.103) — Naive vs. sophisticated present bias; procrastination vs. preproperation.
- **`BE-42` `[METADATA-ONLY]`** DellaVigna, S., & Malmendier, U. (2006). *Paying Not to Go to the Gym*. American Economic Review, 96(3), 694–719. DOI: [10.1257/aer.96.3.694](https://doi.org/10.1257/aer.96.3.694) — Landmark field study of contract choice, attendance, and delayed cancellation.
- **`BE-43` `[ABSTRACT-ONLY]`** Ashraf, N., Karlan, D., & Yin, W. (2006). *Tying Odysseus to the Mast: Evidence From a Commitment Savings Product in the Philippines*. Quarterly Journal of Economics, 121(2), 635–672. DOI: [10.1162/qjec.2006.121.2.635](https://doi.org/10.1162/qjec.2006.121.2.635) — Field RCT ($N = 1,777$ surveyed, $710$ offered) on commitment savings demand.
- **`BE-44` `[ABSTRACT-ONLY]`** Augenblick, N., Niederle, M., & Sprenger, C. (2015). *Working Over Time: Dynamic Inconsistency in Real Effort Tasks*. Quarterly Journal of Economics, 130(3), 1067–1115. DOI: [10.1093/qje/qjv020](https://doi.org/10.1093/qje/qjv020) — Effort vs. money comparison showing present bias is concentrated in real effort/consumption.
- **`BE-45` `[ABSTRACT-ONLY]`** Imai, T., Rutter, T. A., & Camerer, C. F. (2021). *Meta-Analysis of Present-Bias Estimation using Convex Time Budgets*. The Economic Journal, 131(636), 1788–1814. URL: [IDEAS/RePEc record](https://ideas.repec.org/a/oup/econjl/v131y2021i636p1788-1814..html) — Meta-analysis of 220 CTB estimates across 28 articles.
- **`BE-46` `[VERIFIED-LIVE]`** Cheung, S. L., Tymula, A., & Wang, X. (2026). *A Meta-Analysis of Quasi-Hyperbolic Discounting*. Management Science, 72(12), 10258–10271. DOI: [10.1287/mnsc.2023.04003](https://doi.org/10.1287/mnsc.2023.04003) — Latest 86-study meta-analysis separating monetary, real-effort, and consumption rewards.

### 6.3 Empirical evidence and contradictory findings
- **Major domain split — money vs. effort/consumption:**
  - `BE-44` paired real-effort tasks with monetary discounting in the same design and found **very limited time inconsistency in monetary choices**, but **considerably stronger present bias in real effort**, which also predicted demand for a binding commitment device.
  - `BE-45` examined 220 estimates from 28 Convex Time Budget (CTB) articles and found average present bias with **substantial heterogeneity** and **modest selective reporting** favoring present bias; reward type (monetary vs. non-monetary) was the primary source of heterogeneity, though attenuated after correcting for selective reporting.
  - `BE-46` (86 studies) quantified this decisively:
    - **Monetary rewards:** unadjusted $\beta = 0.919$ (`[0.891, 0.948]`, reported on publisher page snippet); **after correcting for selective reporting**, conservative estimate $\beta = 0.938$ (95% CI `[0.905, 0.972]`) — *modest*, near 1.0!
    - **Non-monetary rewards:** $\beta = 0.750$ (95% CI `[0.643, 0.857]`), with **no evidence of selective reporting**.
    - **Real effort specifically:** implied $\beta = 0.815$ (`[0.725, 0.904]`, publisher snippet), intermediate between money and real consumption.
    - Exponential discount factor $\delta$ showed no significant difference between money ($0.745$) and non-monetary rewards ($0.786$).
- **Field commitment evidence:** In `BE-43`, 28.4% (202 of 710) of offered bank clients opened a restricted commitment savings account, and women displaying lower future relative to current discount rates were significantly more likely to adopt it; average savings balances rose by **81 percentage points** over 12 months relative to control.
- **Note on heterogeneity:** Recent experimental work continues to document substantial individual heterogeneity, including roughly comparable shares of present-biased and *future-biased* choices over money in some samples.

### 6.4 Replication limitations and boundary conditions
- **Do NOT model cash flows with $\beta = 0.70$:** Present bias over *pure money* is very small ($\beta \approx 0.94$ corrected, `BE-46`) because money can be smoothed via borrowing/lending/arbitrage. Stronger $\beta \approx 0.75\text{–}0.82$ applies to **immediate effort, friction, and visceral consumption**.
- **Transaction-cost confounds:** Any delay in issuing "immediate" monetary rewards shifts $\beta$ toward 1.0 (`BE-45`), and perceived trustworthiness of future delivery can mimic impatience.
- **Over-extrapolation of gym-type field studies (`BE-42`):** Subscription retention gaps mix present bias, overconfidence about future attendance, and switching/cancellation friction.

### 6.5 Observable business indicators
- Sharp gap between *intended/planned* action (e.g., signing up for a migration, workout, onboarding module, or course) and *same-day execution* when immediate effort is required.
- Repeated postponement of small, high-NPV maintenance tasks (security patching, technical-debt cleanup, cancellation of unused tools) whose costs fall today and benefits accrue next quarter.
- Genuine customer demand for voluntary commitment features (scheduled reminders, locked savings goals, structured onboarding cohorts, prepaid accountability programs).

### 6.6 Alternative rational explanations
- **High cost of capital / liquidity constraints:** Small businesses or cash-constrained households facing 20%–40% effective borrowing costs rationally prefer immediate cash over delayed cash (captured by low $\delta$, *not* time-inconsistent $\beta < 1$).
- **Time-varying uncertainty & option value:** Deferring an action can rationally preserve flexibility until uncertainty resolves (WS4: Real options).
- **Credibility/trust discount:** Rejecting a promised future payoff because the counterparty might default or change terms.
- **Genuine peak workload / immediate opportunity cost:** Postponing a non-urgent project during a crunch week reflects high shadow price of time today, not myopia.

### 6.7 Falsification conditions
Present bias is **falsified** if:
1. Preference reversals do **not** occur when both outcomes are shifted forward equally in time (i.e., choosing A over B for *today vs. +1 month* matches choosing A over B for *+12 months vs. +13 months* — pure exponential discounting).
2. Demand for voluntary, costly commitment disappears once information/uncertainty and liquidity constraints are removed.
3. Delayed execution vanishes when payment/effort timing is kept identical and only financing cost changes.

### 6.8 Practical decision rules
- **Separate $\beta$ (time inconsistency) from $\delta$ (cost of capital/patience):** Never diagnose impatience as "irrational present bias" without testing preference reversal across shifted time horizons.
- **Apply present bias mainly to *effort* and *consumption*, not pure cash NPV (`BE-46`):** Focus product design on lowering *day-one setup effort* (quick-start templates, guided setup) rather than manipulating price timing.
- **Offer opt-in commitment tools ethically:** Provide transparent goal trackers, voluntary scheduled deadlines, or cohort accountability; never exploit naive procrastination through hidden auto-renewal traps or punitive cancellation friction.

### 6.9 Fictional positive example
**Scenario (fictional):** *ClearPath Security*, a B2B compliance SaaS, asks 300 customer admins to choose *today* whether they will complete a 45-minute audit-export setup (which saves 4 hours/quarter going forward) **this week** or **in 4 weeks**. When asked 4 weeks in advance, 74% commit to doing the setup immediately upon receiving the prompt. However, when the scheduled day arrives, only 29% execute it that day; the remaining 45% voluntarily reschedule it for "4 weeks from now" even though their weekly workload metrics are unchanged. Because the exact same cost-benefit trade-off reverses purely as the effort shifts from future to present, this reflects classic naive present bias over effort (`BE-41`, `BE-44`).

### 6.10 Fictional counterexample
**Scenario (fictional):** An independent bakery refuses an equipment supplier's offer to pay \$50,000 today to save \$18,000/year in energy bills over 5 years (nominal payback ~2.8 years), insisting on a \$1,200/month lease costing much more over time. An analyst calls this present bias. Cash-flow review shows the bakery has only \$22,000 in working capital, faces an overdraft rate of 26% APR, and must cover payroll through a seasonal trough. Rejecting the upfront outlay is rational liquidity constraint and high shadow cost of capital—not $\beta < 1$ time inconsistency.

### 6.11 Applicability across industries
- **SaaS / B2B:** High for **effort-intensive onboarding, migration, security hygiene, and technical debt**; low for CFO-evaluated pure monetary NPV decisions.
- **Consumer:** Very high in fitness, health, education, savings, and consumer credit/consumption (`BE-42`, `BE-43`, `BE-46`).
- **Services:** High when client outcomes require client effort (advisory homework, therapy, consulting implementation).
- **Hardware / Regulated:** Moderate for deferred preventive maintenance; low in regulated capital budgeting (dominated by discount rates/$\delta$ and compliance deadlines).

### 6.12 Risks of misuse or double counting
- **With WS1 (Status quo bias):** Procrastinating the effort to cancel/switch feeds directly into observed status quo retention (`BE-42`). Do not treat them as additive independent errors.
- **With WS2 (Organizational incentives):** Managers focused on quarterly bonuses act "present-biased" because their *compensation horizon* ends in 90 days (principal-agent horizon problem, not cognitive $\beta$).
- **With WS4 (Real options, Opportunity cost):** Waiting to gather information or preserving liquidity has real option value; never conflate rational delay with procrastination.

---

## 7. Choice Overload

### 7.1 Scientific definition
Choice overload (or "overchoice" / "paradox of choice") is the hypothesis that beyond a threshold, increasing the number of options in a choice set can exceed a decision-maker's cognitive resources and cause adverse outcomes—such as choice deferral (reduced purchase rate), lower post-decision satisfaction, reduced confidence, or increased regret (`BE-47`, `BE-49`).

### 7.2 Primary academic sources
- **`BE-47` `[METADATA-ONLY]`** Iyengar, S. S., & Lepper, M. R. (2000). *When choice is demotivating: Can one desire too much of a good thing?*. Journal of Personality and Social Psychology, 79(6), 995–1006. DOI: [10.1037/0022-3514.79.6.995](https://doi.org/10.1037/0022-3514.79.6.995) — Famous supermarket jam display and lab studies.
- **`BE-48` `[ABSTRACT-ONLY]`** Scheibehenne, B., Greifeneder, R., & Todd, P. M. (2010). *Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload*. Journal of Consumer Research, 37(3), 409–425. DOI: [10.1086/651235](https://doi.org/10.1086/651235) — First major meta-analysis (50 experiments, 63 conditions, $N = 5,036$).
- **`BE-49` `[ABSTRACT-ONLY]`** Chernev, A., Böckenholt, U., & Goodman, J. (2015). *Choice overload: A conceptual review and meta-analysis*. Journal of Consumer Psychology, 25(2), 333–358. DOI: [10.1016/j.jcps.2014.08.002](https://doi.org/10.1016/j.jcps.2014.08.002) — Second major meta-analysis (99 observations, $N = 7,202$) proposing four moderators.

### 7.3 Empirical evidence and contradictory findings
Choice overload is one of the most contested phenomena in behavioral economics—the headline "6 options always beat 24" is **not supported**:
- **Near-zero main effect:** `BE-48` pooled 63 conditions from 50 published and unpublished experiments ($N = 5,036$) and found a mean effect size of **$d = 0.02$** ("virtually zero"), with large unexplained variance across studies, evidence that *more* options helped when participants had clear prior preferences ($z = -2.49$, $p < 0.05$ cited via re-analysis snippet), and signs of publication bias favoring overload (`BE-48`). Notably, unpublished replication attempts reported within `BE-48` (e.g., an upscale German supermarket jam repeat, $n = 504$, $d = 0.02$; lab chocolates/jelly-bean repeats) failed to reproduce overload.
- **Conditional moderator account:** `BE-49` analyzed 99 observations ($N = 7,202$) and concluded that choice overload is **not a simple main effect**, but appears reliably when **four factors** are elevated:
  1. **Choice-set complexity** (unorganized options, no dominant option, low alignability);
  2. **Decision-task difficulty** (time constraints, accountability, many attributes);
  3. **Preference uncertainty** (novice buyers lacking clear prior preferences);
  4. **Decision goal** (minimizing effort / deciding quickly vs. exploring/learning).
- **Dependent-measure discrepancy:** Subsequent re-analysis (McShane & Böckenholt, 2018, cited in secondary reviews of `BE-48` and `BE-49`) cautioned against treating deferral, satisfaction, regret, and switching as interchangeable outcomes—effects vary substantially across measure-by-moderator pairs, with many combinations untested. (Note: primary McShane & Böckenholt DOI not retrieved live, so omitted from the Evidence Register table.)

### 7.4 Replication limitations and boundary conditions
- **No magic option cap:** Neither `BE-48` nor `BE-49` justifies a universal rule like "always offer exactly 3 pricing tiers" or "cap menus at 6 items."
- **Expertise flips the sign:** Experienced buyers and users with clear prior preferences often *prefer* and benefit from larger assortments (`BE-48`).
- **Structure beats raw count:** Categorization, filtering, alignable comparison tables, and clear recommendation cues reduce overload *without* removing options (`BE-49`).
- **Choice deprivation risk:** Over-pruning assortments can drive buyers away if their needed configuration is missing.

### 7.5 Observable business indicators
- High traffic/engagement on a pricing or catalog page coupled with elevated abandonment/deferral specifically among **first-time or low-expertise visitors**, while expert segments convert normally.
- Increased support/pre-sales tickets asking basic "which plan/option is right for me?" questions despite complete documentation.
- Unusually high post-purchase regret, returns, or rapid downgrades concentrated in unorganized, multi-attribute SKUs with no clear default/fit guide.

### 7.6 Alternative rational explanations
- **Rational search cost:** With 30 nearly identical plans described across 20 attributes, stopping evaluation is economically rational when the expected marginal value of reading option #12 is less than the buyer's time cost.
- **Poor product-market fit:** Low conversion from a large catalog may simply mean *none* of the options solves the core job-to-be-done at an acceptable price—shrinking the catalog won't fix value.
- **Window-shopping / selection effect:** Large displays naturally attract more casual browsers (lower purchase *intent* per stop) than small displays; higher traffic can depress conversion rate arithmetically without any individual buyer feeling overwhelmed.
- **Unresolved ambiguity:** Buyers defer because attribute outcomes are opaque or non-comparable, not because there are "too many" items.

### 7.7 Falsification conditions
Choice overload is **falsified** if:
1. Adding better organization, search filters, or alignable comparison tables (holding option *count* constant) completely eliminates deferral without cutting assortments.
2. Controlling for browser arrival intent / traffic selection removes the conversion-rate drop between large and small displays.
3. Reducing option count fails to lift conversion (or lowers total revenue/orders because needed segments leave) even among novice, time-constrained buyers.

### 7.8 Practical decision rules
- **Fix *choosing difficulty* before cutting options (`BE-49`):** Add clear categories, alignable attribute tables, objective fit filters, and transparent recommendations before deleting SKUs or plans.
- **Never apply a fixed "magic number" (e.g., 3 tiers, 6 SKUs):** Test structure and tier count experimentally on actual conversion **and** post-purchase retention/satisfaction—do not assume they move identically.
- **Segment by expertise:** Give novices a curated guided flow while keeping full configurability accessible to expert buyers (`BE-48`).
- **Track revenue/profit per visitor, not just conversion rate:** Cutting options can raise conversion percentage slightly while destroying total profit if high-value niche customers churn.

### 7.9 Fictional positive example
**Scenario (fictional):** *MetricPine*, a B2B analytics vendor, offers 14 overlapping pricing add-on bundles displayed as an ungrouped matrix of 18 non-alignable technical features. First-time SMB visitors (uncertain preferences, trying to choose quickly) have a 0.9% trial-start rate and generate heavy pre-sales chat asking "which one do I need?". When MetricPine reorganizes the exact same 14 capabilities into 3 clearly labeled persona-based bundles plus an optional "compare all custom add-ons" drawer for enterprise experts, SMB trial-starts rise to 1.7% and post-90-day plan-switch tickets drop by half, while enterprise deal size remains unchanged.

### 7.10 Fictional counterexample
**Scenario (fictional):** *PartsBin*, an industrial fastener distributor selling 8,000 SKUs to professional procurement engineers, hears about the jam study and considers cutting its catalog to 1,200 "core" SKUs to stop choice overload. Analysis reveals engineers arrive with exact ISO thread specs (clear prior preferences, high expertise) and use parametric search; their conversion rate on 8,000 SKUs is actually *higher* than on pilot subsets because cutting SKUs causes engineers to bounce to competitors for one-stop orders. Choice overload is absent here.

### 7.11 Applicability across industries
- **SaaS / B2B:** Moderate–high on self-serve pricing pages targeting novice SMB buyers; low in expert RFP procurement with defined technical specs.
- **Consumer:** Conditional—strongest in complex, unfamiliar categories (insurance, retirement plans, telecom, mortgages); weak/absent in familiar repeat goods.
- **Services:** Moderate for multi-tier retainers with vague scope boundaries.
- **Hardware / Regulated:** Low for professional B2B component catalogs with parametric specs; high for retail consumers comparing complex specs (laptops, solar systems, medical plans).

### 7.12 Risks of misuse or double counting
- **With WS1 (Ambiguity aversion, Status quo bias):** Deferral caused by opaque/unclear probabilities or feature outcomes looks like choice overload but is actually ambiguity or lack of a trustworthy default.
- **With WS2 (Procurement friction, Buying committees):** Slow enterprise choices with multiple options often reflect multi-stakeholder alignment cost, not individual cognitive overload.
- **With WS3 (Price sensitivity, Free alternatives, Subscription fatigue):** Abandoning a crowded pricing page may reflect sticker shock or preference for a free competitor, not option count.

---

## 8. Sunk Cost Fallacy

### 8.1 Scientific definition
The sunk cost fallacy (or sunk-cost effect; related in organizations to *escalation of commitment*) is the tendency to continue, utilize, or invest additional resources into an endeavor based on prior **irrecoverable** investments of money, time, or effort, rather than solely on forward-looking incremental costs and benefits (`BE-50`, `BE-52`). `BE-52` distinguishes **utilization decisions** (using something already paid for) from **progress decisions** (investing *new* resources to finish or expand an ongoing project).

### 8.2 Primary academic sources
- **`BE-50` `[ABSTRACT-ONLY]`** Arkes, H. R., & Blumer, C. (1985). *The psychology of sunk cost*. Organizational Behavior and Human Decision Processes, 35(1), 124–140. DOI: [10.1016/0749-5978(85)90049-4](https://doi.org/10.1016/0749-5978(85)90049-4) — Foundational theater-ticket field experiment and radar-plane vignette studies.
- **`BE-51` `[ABSTRACT-ONLY]`** Sleesman, D. J., Conlon, D. E., McNamara, G., & Miles, J. E. (2012). *Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment*. Academy of Management Journal, 55(3), 541–562. DOI: [10.5465/amj.2010.0696](https://doi.org/10.5465/amj.2010.0696) — Meta-analysis of organizational escalation across theoretical perspectives.
- **`BE-52` `[ABSTRACT-ONLY]`** Roth, S., Robbert, T., & Straus, L. (2015). *On the sunk-cost effect in economic decision-making: A meta-analytic review*. Business Research, 8(1), 99–138. DOI: [10.1007/s40685-014-0014-8](https://doi.org/10.1007/s40685-014-0014-8) — Meta-analysis of 98 monetary sunk-cost effect sizes distinguishing utilization vs. progress decisions.
- **`BE-53` `[ABSTRACT-ONLY]`** Petrov, N. B., Chan, Y. K. M., Lau, C. N., et al. (2023). *Sunk Cost Effects for Time Versus Money: Replication and Extensions Registered Report of Soman (2001)*. International Review of Social Psychology, 36, 17. DOI: [10.5334/irsp.883](https://doi.org/10.5334/irsp.883) — High-powered Registered Report ($N = 821$) testing time vs. money sunk costs.

### 8.3 Empirical evidence and contradictory findings
- **Meta-analytic confirmation with decision-type moderation:** `BE-52` synthesized **98 effect sizes** of monetary sunk costs and found clear overall evidence that the sunk-cost effect emerges, **but** both its magnitude and moderators depended on whether the choice was a **utilization decision** vs. a **progress decision**. In utilization decisions, the sunk-cost effect **attenuated over time** (payment depreciation); additionally, older adults were *less* likely to fall prey to the sunk-cost effect than younger adults.
- **Multi-determined organizational escalation:** `BE-51` showed that real-world organizational escalation of commitment is **not** explained by a single cognitive sunk-cost bias—psychological, social, structural, and project-level determinants operate jointly (self-justification, personal responsibility, social/reputational pressure, and structural inertia).
- **Time vs. money Registered Report (mixed replication):** Prior work (Soman, 2001) claimed sunk-cost effects were weaker for *time* than for *money*. In a high-powered Registered Report ($N = 821$), `BE-53` replicated the money-over-time difference in Study 1 (replication $\phi_c = 0.38$ `[0.31, 0.45]` vs. original $\phi_c = 0.61$ `[0.43, 0.78]`), **but failed to replicate it in Study 2**, finding substantial sunk-cost effects for **both time** ($\phi_c = 0.32$ `[0.23, 0.42]`, vs. original $0.02$) **and money** ($\phi_c = 0.23$ `[0.14, 0.33]`, vs. original $0.32$). Moreover, Study 5 found **no support** that educating people to account for time like money strengthened the sunk-time effect.

### 8.4 Replication limitations and boundary conditions
- **Small-stake/vignette dominance:** Many lab demonstrations use hypothetical scenarios (e.g., ski trips, theater tickets) where future payoffs are thin and accountability dynamics differ from real firms (`BE-50`, `BE-53`).
- **Attenuation over time:** Utilization sunk-cost effects fade as time elapses after payment (`BE-52`).
- **Age & framing differences:** Older adults show smaller sunk-cost bias in `BE-52`, and personal responsibility for the initial decision strongly amplifies escalation (`BE-51`).
- **Hard to separate from genuine completion value:** In field projects, partial completion often genuinely lowers remaining marginal cost to finish—so observational persistence alone never proves fallacy.

### 8.5 Observable business indicators
- Review decks justify continued funding primarily by citing historical spend ("we've already invested \$1.4M and 18 months") rather than forward-looking incremental NPV from today.
- Original project champions consistently project higher completion probabilities than independent reviewers evaluating the same forward-looking facts.
- Legacy platforms/initiatives persist without predefined kill criteria despite missing consecutive milestones, especially when cancellation triggers visible write-downs or personal embarrassment.

### 8.6 Alternative rational explanations
- **Lower remaining marginal cost to finish:** Once 80% of an asset is genuinely built and reusable, the remaining 20% incremental spend can have a *higher* ROI than starting a replacement from 0%—that is **rational completion**, not fallacy.
- **Recoverable salvage/contractual value:** Assets often labeled "sunk" are actually partly recoverable (resellable IP, transferable leases, termination penalties that make exiting costlier than continuing).
- **Information/learning signal:** Past investment may reflect real private information that the decision-maker forgot to document cleanly, or ongoing R&D may buy real-option learning value.
- **External credibility / reputation capital:** In multi-round relationships (investors, regulators, enterprise clients), honoring a public commitment can preserve future trust value.

### 8.7 Falsification conditions
The sunk cost fallacy is **falsified** if:
1. A clean **zero-based forward-looking comparison** (ignoring all past unrecoverable spend, including only incremental costs, incremental benefits, and true switching/termination penalties) shows that continuing beats stopping or pivoting.
2. An independent reviewer with *zero* personal responsibility for the initial investment, shown the exact same remaining-cost/benefit table, chooses the same continuation path.

### 8.8 Practical decision rules
- **Enforce the forward-looking clean-slate test:** Strip all historical unrecoverable spend from decision memos. Evaluate only: *(Incremental Expected Benefit from Today) − (Incremental Avoidable Cost from Today) − (Opportunity Cost of Best Alternative)*.
- **Separate champions from stage-gate reviewers:** Because personal responsibility drives escalation (`BE-51`), assign independent reviewers (or rotate ownership) at major phase-gate reviews.
- **Pre-commit kill criteria at kickoff:** Define measurable go/no-go thresholds *before* capital or reputation is invested.
- **Count *both* sunk time and sunk money as sunk:** Do not assume engineering/founder hours are immune to sunk-cost bias (`BE-53`).

### 8.9 Fictional positive example
**Scenario (fictional):** *SolaceHealth Software* has spent \$1.2M and 10 months (all non-recoverable) building a custom scheduling module. Before launch, a commodity vendor releases a superior API integration costing \$8,000/month with a \$60,000 one-time switch cost. Finishing the internal module requires an *additional* \$450,000 to build plus \$15,000/month to maintain. An independent forward-looking analysis clearly favors switching (\$60k + \$8k/mo vs. \$450k + \$15k/mo). Yet the VP who championed the build insists on spending the \$450,000 "so we don't waste the \$1.2M already spent." Because all \$1.2M is irrecoverable and the remaining cash flows are strictly dominated, this is a textbook sunk cost fallacy.

### 8.10 Fictional counterexample
**Scenario (fictional):** *GridWorks Robotics* has already spent \$2.0M developing a warehouse sensor. Critics shout "sunk cost fallacy!" when the team requests another \$250,000 to finish certification. Examination shows: (a) starting over or licensing an alternative costs \$1.1M plus a 9-month delay losing \$400,000 in signed customer deposits, and (b) the finished sensor is expected to generate \$1.8M in net margin over 3 years. Evaluating strictly from today onward (ignoring the \$2.0M), \$250,000 buys \$1.8M in net margin and beats the \$1.1M alternative. Continuing is **rational**, not a fallacy.

### 8.11 Applicability across industries
- **SaaS / B2B:** Very high in long-running software rewrites, failing go-to-market bets, and enterprise IT implementations.
- **Consumer:** Moderate in prepaid annual memberships/tickets (utilization decisions, attenuating over time; `BE-52`).
- **Services:** Moderate in underperforming retainer accounts or bespoke client engagements where teams over-service to "save" the relationship.
- **Hardware / Regulated:** Extremely high in multi-year capex, aerospace, pharma R&D, and infrastructure—where genuine completion economics and political/reputational escalation (`BE-51`) are tightly intertwined.

### 8.12 Risks of misuse or double counting
- **With WS4 (Sunk vs. avoidable costs, Marginal decision analysis):** Sunk cost fallacy is the behavioral violation of WS4's normative rule (*ignore sunk costs; decide on marginal avoidable costs*). Treat them as two sides of the same coin, never two additive factors.
- **With WS1 (Loss aversion, IKEA effect):** Refusing to realize a loss (loss aversion) and pride in self-built work (IKEA effect) both reinforce continuation.
- **With WS2 (Career and reputational risk, Principal-agent problems):** In large firms, continuing a losing project is often *individually rational* for a manager trying to avoid admitting failure before their next promotion/vesting date (`BE-51`).

---

## 9. Ambiguity Aversion

### 9.1 Scientific definition
Ambiguity aversion (often illustrated by the Ellsberg paradox; `BE-54`) is the preference for prospects with **known, quantifiable probabilities** (*risk*) over prospects with **unknown, vague, or imprecise probabilities** (*ambiguity*), violating Savage's subjective expected utility axioms (`BE-54`, `BE-61`). Theoretical frameworks model this via multiple-prior worst-case evaluation (Maxmin Expected Utility, MEU; `BE-55`) or smooth second-order uncertainty aversion (`BE-56`). Modern empirical research separates **level aversion** (disliking unknown odds in general) from **ambiguity-generated insensitivity** (*a-insensitivity*: compressing vague likelihoods toward 50/50, causing ambiguity-seeking for low-likelihood events; `BE-58`, `BE-60`).

### 9.2 Primary academic sources
- **`BE-54` `[METADATA-ONLY]`** Ellsberg, D. (1961). *Risk, Ambiguity, and the Savage Axioms*. Quarterly Journal of Economics, 75(4), 643–669. DOI: [10.2307/1884324](https://doi.org/10.2307/1884324) — Foundational two-urn and three-color paradoxes.
- **`BE-55` `[METADATA-ONLY]`** Gilboa, I., & Schmeidler, D. (1989). *Maxmin Expected Utility with Non-Unique Prior*. Journal of Mathematical Economics, 18, 141–153. DOI: [10.1016/0304-4068(89)90018-9](https://doi.org/10.1016/0304-4068(89)90018-9) — Axiomatic MEU model of ambiguity aversion.
- **`BE-56` `[METADATA-ONLY]`** Klibanoff, P., Marinacci, M., & Mukerji, S. (2005). *A Smooth Model of Decision Making under Ambiguity*. Econometrica, 73(6), 1849–1892. DOI: [10.1111/j.1468-0262.2005.00640.x](https://doi.org/10.1111/j.1468-0262.2005.00640.x) — Smooth ambiguity model separating beliefs from attitudes.
- **`BE-57` `[METADATA-ONLY]`** Heath, C., & Tversky, A. (1991). *Preference and belief: Ambiguity and competence in choice under uncertainty*. Journal of Risk and Uncertainty, 4(1), 5–28. DOI: [10.1007/BF00057884](https://doi.org/10.1007/BF00057884) — Competence hypothesis reversing ambiguity aversion when decision-makers feel knowledgeable.
- **`BE-58` `[METADATA-ONLY]`** Trautmann, S. T., & van de Kuilen, G. (2015). *Ambiguity Attitudes*. In G. Keren & G. Wu (Eds.), *The Wiley Blackwell Handbook of Judgment and Decision Making* (pp. 89–116). Wiley. DOI: [10.1002/9781118468333.ch3](https://doi.org/10.1002/9781118468333.ch3) — Major empirical handbook review.
- **`BE-59` `[ABSTRACT-ONLY]`** Dimmock, S. G., Kouwenberg, R., Mitchell, O. S., & Peijnenburg, K. (2016). *Ambiguity aversion and household portfolio choice puzzles: Empirical evidence*. Journal of Financial Economics, 119(3), 559–577. DOI: [10.1016/j.jfineco.2016.01.003](https://doi.org/10.1016/j.jfineco.2016.01.003) — Representative US household survey linking Ellsberg preferences to real portfolio choices.
- **`BE-60` `[VERIFIED-LIVE]`** Kocher, M. G., Lahno, A. M., & Trautmann, S. T. (2018). *Ambiguity aversion is not universal*. European Economic Review, 101, 268–283. DOI: [10.1016/j.euroecorev.2017.09.016](https://doi.org/10.1016/j.euroecorev.2017.09.016) — Unified experiment rejecting universal ambiguity aversion across gains, losses, and likelihoods.
- **`BE-61` `[ABSTRACT-ONLY]`** Bühren, C., Meier, F., & Pleßner, M. (2023). *Ambiguity aversion: bibliometric analysis and literature review of the last 60 years*. Management Review Quarterly, 73(2), 495–525. DOI: [10.1007/s11301-021-00250-9](https://doi.org/10.1007/s11301-021-00250-9) — PRISMA bibliometric analysis and literature review of 524 publications.

### 9.3 Empirical evidence and contradictory findings
- **Classic evidence is NOT universal:** `BE-60` tested ambiguity attitudes systematically across likelihood ranges, gains, losses, and mixed outcomes in a unified design. While it **replicated** ambiguity aversion for **moderate-likelihood gains**, for **losses** and **lower likelihoods** it observed **predominantly ambiguity neutrality or ambiguity seeking**—directly rejecting universal ambiguity aversion.
- **Competence reversal:** `BE-57` showed that when people feel competent/knowledgeable about a real-world domain (e.g., sports or local markets), they can prefer betting on their own ambiguous judgment over an equally likely transparent chance device.
- **Field evidence in finance:** Using Ellsberg-urn questions in a representative US household survey, `BE-59` found ambiguity aversion significantly associated with real-world portfolio puzzles: lower stock market participation, lower equity allocation, lower foreign stock ownership (home bias), higher own-company stock ownership, under-diversification, and greater likelihood of selling stocks during the financial crisis.
- **Theory-heavy field gap:** `BE-61` analyzed 524 publications over 60 years and noted that the literature has historically been dominated by theoretical models and model applications, with empirical/field data-driven research expanding only since the 2000s and substantial ongoing debate over real-world generalizability. (Note: recent research also highlights that asymmetric information—where someone else *knows* the urn composition—explains part of Ellsberg behavior; because we did not verify full details of that 2024 paper live, it is omitted from the register table.)

### 9.4 Replication limitations and boundary conditions
- **Domain/likelihood flip:** Do **not** assume ambiguity aversion in **low-probability gains** (e.g., startup/moonshot bets) or **losses** (e.g., cyber/tail events), where neutrality or seeking often emerges (`BE-60`).
- **Competence and familiarity shift attitudes:** Domain experts can be ambiguity-seeking in their niche while strongly ambiguity-averse outside it (`BE-57`, `BE-59`).
- **Natural vs. artificial events:** Lab Ellsberg urns involve *concealed* odds (possible adversarial manipulation), whereas business markets involve natural uncertainty; transfer requires caution (`BE-61`).
- **Measurement confound with risk/loss aversion:** Willingness-to-pay pricing gaps confound ambiguity aversion with risk aversion and loss aversion (`BE-58` summaries).

### 9.5 Observable business indicators
- Buyers pay a clear price premium (or accept lower expected ROI) for an incumbent vendor with audited, explicit performance metrics over an innovative vendor with vague or untested outcome ranges.
- Decision-makers demand exhaustive feasibility studies well beyond positive expected value of information (EVOI) solely to narrow subjective uncertainty bands, or prefer familiar "local" suppliers over potentially better foreign/unfamiliar ones (`BE-59`).
- Conversely, *ambiguity seeking* appears in high-risk, low-probability-gain initiatives where executives feel personally competent (`BE-57`, `BE-60`).

### 9.6 Alternative rational explanations
- **Adverse selection / asymmetric information:** If a vendor refuses to disclose historical failure rates or SLA data, distrusting the ambiguous offer is **fully rational**—the vendor may be hiding a bad distribution.
- **Model-misspecification robustness:** Under deep uncertainty, guarding against worst-case parameter error (akin to robust control or minimax criteria) can be normatively sensible when tail losses are catastrophic.
- **Value of waiting / EVOI:** Delaying commitment to run a cheap pilot and learn the true probability distribution is optimal whenever expected value of sample information exceeds pilot cost (WS4).

### 9.7 Falsification conditions
Ambiguity aversion is **falsified** if:
1. Once outcomes are stated transparently with symmetric information (no concealed vendor knowledge) and a credible pilot/warranty caps downside, buyers become indifferent between well-known and newer distributions with equal expected value.
2. Observed reluctance vanishes when decision-makers operate inside their area of competence (`BE-57`).
3. The reluctance occurs strictly in the moderate-probability-gain frame and disappears or flips when probabilities are clearly quantified or verified.

### 9.8 Practical decision rules
- **Replace vague verbal claims with calibrated numerical ranges:** Presenting transparent base rates, confidence intervals, and honest failure modes reduces *unnecessary* perceived ambiguity without exaggerating certainty.
- **Separate *unknown odds* from *bad odds*:** Explicitly diagnose whether hesitation stems from missing probability data (fixable via a small pilot / WS4 EVOI) or genuinely unfavorable expected value.
- **Do not assume ambiguity aversion on losses or tail bets (`BE-60`):** Evaluate both excessive caution *and* overconfident ambiguity-seeking in long-shot R&D bets.
- **Eliminate information asymmetry honestly:** Publish verifiable case data, audited benchmarks, and transparent SLA terms rather than hiding behind marketing adjectives.

### 9.9 Fictional positive example
**Scenario (fictional):** *Verbena Logistics* chooses between two freight-routing algorithms for an expansion with identical expected annual fuel savings (\$100,000) and identical downside cap (contractually capped at \$0 loss via a performance guarantee). Algorithm A has a documented 100-trial distribution showing a known 60% chance of hitting \$167,000 savings and 40% chance of \$0 (EV = \$100,200). Algorithm B is powered by a transparent university benchmark whose exact probability split is unmeasured (estimated somewhere between 30% and 90% with symmetric prior mean 60%). Even with zero downside risk, no asymmetric vendor concealment, and identical fees, Verbena's selection panel rejects Algorithm B outright for Algorithm A strictly because "we don't know the exact odds." This reflects classic ambiguity aversion in moderate-likelihood gains (`BE-54`, `BE-60`).

### 9.10 Fictional counterexample
**Scenario (fictional):** A pharmaceutical manufacturer rejects a newer contract-testing lab offering 15% lower prices than its incumbent lab, because the new lab refuses to share its historical false-negative rate or FDA inspection history. An analyst diagnoses ambiguity aversion. In fact, withholding quality metrics creates classic **asymmetric information / adverse selection**—a rational principal must assume a supplier hiding its distribution is likely below average. The rejection is rational due diligence, not Ellsberg ambiguity aversion.

### 9.11 Applicability across industries
- **SaaS / B2B:** High for adopting novel/unproven AI or analytics tools with opaque accuracy distributions; strongest when buyers evaluate outside their core competence.
- **Consumer:** Moderate–high in insurance, investing (`BE-59`), and unfamiliar health/financial choices.
- **Services:** High when selecting new advisory/agency partners without verifiable historical outcomes.
- **Hardware / Regulated:** Very high in pharma, aviation, medical devices, and underwriting—though heavily justified by *rational* tail-risk and regulatory robustness rather than irrational bias alone.

### 9.12 Risks of misuse or double counting
- **With WS1 (Loss aversion, Status quo bias):** Ambiguity around a *new* option directly amplifies preference for the *known* incumbent—do not double-count incumbent stickiness as both ambiguity aversion and status quo bias.
- **With WS2 (Career and reputational risk, Procurement friction):** Choosing the "known" vendor ("nobody gets fired for buying the incumbent") is often career-risk insurance under asymmetric blame, not personal ambiguity aversion.
- **With WS4 (Expected value of information, Real options, Regret minimization):** Treating an ambiguous bet cautiously can match rational minimax regret or optimal waiting for information; always test whether a low-cost pilot resolves the ambiguity cleanly.

---

## Structured Citation List (For Evidence Register)

| ID | Authors | Year | Title | Venue | Type | DOI / Verified URL | Verification Status | Access Notes |
|---|---|---|---|---|---|---|---|---|
| BE-01 | Kahneman, D., & Tversky, A. | 1979 | Prospect Theory: An Analysis of Decision under Risk | Econometrica, 47(2), 263–291 | Theory / Lab Exp | https://doi.org/10.2307/1914185 | [ABSTRACT-ONLY] | Abstract & metadata verified via search snippets (MIT PDF, EconPapers); full PDF not browsed |
| BE-02 | Tversky, A., & Kahneman, D. | 1991 | Loss Aversion in Riskless Choice: A Reference-Dependent Model | Quarterly Journal of Economics, 106(4), 1039–1061 | Theory | https://doi.org/10.2307/2937956 | [ABSTRACT-ONLY] | Abstract & metadata verified via search snippets (Oxford Academic, EconPapers) |
| BE-03 | Tversky, A., & Kahneman, D. | 1992 | Advances in Prospect Theory: Cumulative Representation of Uncertainty | Journal of Risk and Uncertainty, 5(4), 297–323 | Lab Exp / Theory | https://doi.org/10.1007/BF00122574 | [METADATA-ONLY] | Metadata/DOI verified via search snippets; $\lambda=2.25$ corroborated in BE-06 |
| BE-04 | Kőszegi, B., & Rabin, M. | 2006 | A Model of Reference-Dependent Preferences | Quarterly Journal of Economics, 121(4), 1133–1165 | Theory | https://doi.org/10.1162/qjec.121.4.1133 | [ABSTRACT-ONLY] | Abstract & metadata verified via search snippets (ResearchGate, IDEAS) |
| BE-05 | Brown, A. L., Imai, T., Vieider, F. M., & Camerer, C. F. | 2024 | Meta-analysis of Empirical Estimates of Loss Aversion | Journal of Economic Literature, 62(2), 485–516 | Meta-analysis | https://doi.org/10.1257/jel.20221698 | [VERIFIED-LIVE] | AEA page browsed live; 607 estimates, 150 articles, mean $\lambda=1.955$ [1.820, 2.102] |
| BE-06 | Walasek, L., Mullett, T. L., & Stewart, N. | 2024 | A meta-analysis of loss aversion in risky contexts | Journal of Economic Psychology, 103, 102740 | Meta-analysis | https://doi.org/10.1016/j.joep.2024.102740 | [VERIFIED-LIVE] | IDEAS/RePEc page browsed live; random-effects $\lambda=1.31$ [1.10, 1.53] |
| BE-07 | Yechiam, E., & Zeif, D. | 2025 | Loss aversion is not robust: A re-meta-analysis | Journal of Economic Psychology, 107, 102801 | Meta-analysis | https://doi.org/10.1016/j.joep.2025.102801 | [VERIFIED-LIVE] | IDEAS/RePEc page browsed live; 84 papers, 163 estimates, $n=149,218$; symmetric unordered $\lambda\approx1.07$ |
| BE-08 | Gal, D., & Rucker, D. D. | 2018 | The Loss of Loss Aversion: Will It Loom Larger Than Its Gain? | Journal of Consumer Psychology, 28(3), 497–516 | Review | https://doi.org/10.1002/jcpy.1047 | [ABSTRACT-ONLY] | Abstract & metadata verified via ResearchGate snippet |
| BE-09 | Mrkva, K., Johnson, E. J., Gächter, S., & Herrmann, A. | 2020 | Moderating Loss Aversion: Loss Aversion Has Moderators, But Reports of its Death are Greatly Exaggerated | Journal of Consumer Psychology, 30(3), 407–428 | Field / Survey Exp | https://doi.org/10.1002/jcpy.1156 | [ABSTRACT-ONLY] | Abstract & stats ($N=17,720$) verified via ResearchGate snippet |
| BE-10 | Zeif, D., & Yechiam, E. | 2022 | Loss aversion (simply) does not materialize for smaller losses | Judgment and Decision Making, 17(5), 1015–1042 | Lab / Online Exp | https://doi.org/10.1017/S193029750000930X | [ABSTRACT-ONLY] | Abstract & discussion excerpts verified via Cambridge Core snippet ($n=2,001$ Studies 2–6) |
| BE-11 | Ruggeri, K., et al. | 2020 | Replicating patterns of prospect theory for decision under risk | Nature Human Behaviour, 4(6), 622–633 | Replication (multi-site) | https://doi.org/10.1038/s41562-020-0886-x | [ABSTRACT-ONLY] | Abstract verified via EconPapers/ResearchGate snippets ($n=4,098$, 19 countries) |
| BE-12 | Samuelson, W., & Zeckhauser, R. | 1988 | Status Quo Bias in Decision Making | Journal of Risk and Uncertainty, 1(1), 7–59 | Lab Exp / Field Data | https://doi.org/10.1007/BF00055564 | [METADATA-ONLY] | Metadata/DOI verified via search snippets (GESIS, Harvard, ResearchGate) |
| BE-13 | Xiao, Q., Lam, C. S., Piara, M., & Feldman, G. | 2021 | Revisiting status quo bias: Replication of Samuelson and Zeckhauser (1988) | Meta-Psychology, 5 | Replication | https://doi.org/10.15626/MP.2020.2470 | [ABSTRACT-ONLY] | Abstract & findings (3/4 scenarios replicated) verified via Meta-Psychology/ResearchGate snippets |
| BE-14 | Madrian, B. C., & Shea, D. F. | 2001 | The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior | Quarterly Journal of Economics, 116(4), 1149–1187 | Field Study | https://doi.org/10.1162/003355301753265543 | [ABSTRACT-ONLY] | Abstract verified via BYU/Oxford snippets; 49% to 86% figure corroborated across Urban Institute & CRR PDF snippets |
| BE-15 | Johnson, E. J., & Goldstein, D. | 2003 | Do Defaults Save Lives? | Science, 302(5649), 1338–1339 | Policy Forum / Natural Exp | https://doi.org/10.1126/science.1091721 | [METADATA-ONLY] | PubMed/DOI metadata verified via search snippets; qualitatively described in BE-16 |
| BE-16 | Jachimowicz, J. M., Duncan, S., Weber, E. U., & Johnson, E. J. | 2019 | When and why defaults influence decisions: a meta-analysis of default effects | Behavioural Public Policy, 3(2), 159–186 | Meta-analysis | https://doi.org/10.1017/bpp.2018.43 | [VERIFIED-LIVE] | Cambridge Core OA page browsed live (58 datasets, $n=73,675$, $d=0.68$ [0.53, 0.83], $I^2=98.21\%$) |
| BE-17 | Maier, M., Bartoš, F., Stanley, T. D., Shanks, D. R., Harris, A. J. L., & Wagenmakers, E.-J. | 2022 | No evidence for nudging after adjusting for publication bias | PNAS, 119(31), e2200300119 | Meta-analysis (re-analysis) | https://doi.org/10.1073/pnas.2200300119 | [ABSTRACT-ONLY] | Metadata verified via PubMed/PNAS snippets; combined $d=0.04$ [0.00, 0.14] from PNAS PDF snippet |
| BE-18 | Chandrashekar, S. P., Adelina, N., Zeng, S., Chiu, Y. Y. E., Leung, G. Y. S., Henne, P., Cheng, B. L., & Feldman, G. | 2023 | Defaults versus framing: Revisiting Default Effect and Framing Effect with replications and extensions of Johnson and Goldstein (2003) and Johnson, Bellman, and Lohse (2002) | Meta-Psychology, 7 | Replication | https://doi.org/10.15626/mp.2022.3108 | [METADATA-ONLY] | Metadata/DOI verified via BELab reference snippet |
| BE-19 | Kahneman, D., Knetsch, J. L., & Thaler, R. H. | 1990 | Experimental Tests of the Endowment Effect and the Coase Theorem | Journal of Political Economy, 98(6), 1325–1348 | Lab Exp | https://doi.org/10.1086/261737 | [ABSTRACT-ONLY] | Abstract & metadata verified via EconPapers/IDEAS snippets |
| BE-20 | Plott, C. R., & Zeiler, K. | 2005 | The Willingness to Pay–Willingness to Accept Gap, the "Endowment Effect," Subject Misconceptions, and Experimental Procedures for Eliciting Valuations | American Economic Review, 95(3), 530–545 | Lab Exp | https://doi.org/10.1257/0002828054201387 | [ABSTRACT-ONLY] | Abstract & metadata verified via AEA/BU Law snippets |
| BE-21 | Isoni, A., Loomes, G., & Sugden, R. | 2011 | The Willingness to Pay—Willingness to Accept Gap, the "Endowment Effect," Subject Misconceptions, and Experimental Procedures for Eliciting Valuations: Comment | American Economic Review, 101(2) | Lab Exp / Comment | https://doi.org/10.1257/aer.101.2.991 | [METADATA-ONLY] | Metadata/DOI verified via AEA snippet; end page omitted (not shown in snippets) |
| BE-22 | List, J. A. | 2003 | Does Market Experience Eliminate Market Anomalies? | Quarterly Journal of Economics, 118(1), 41–71 | Field Exp | https://doi.org/10.1162/00335530360535144 | [ABSTRACT-ONLY] | Abstract & metadata verified via ResearchGate/Oxford Academic snippets |
| BE-23 | Tunçel, T., & Hammitt, J. K. | 2014 | A new meta-analysis on the WTP/WTA disparity | Journal of Environmental Economics and Management, 68(1), 175–187 | Meta-analysis | https://doi.org/10.1016/j.jeem.2014.06.001 | [ABSTRACT-ONLY] | Abstract & metadata verified via IDEAS/Toulouse/ResearchGate snippets |
| BE-24 | Marzilli Ericson, K. M., & Fuster, A. | 2014 | The Endowment Effect | Annual Review of Economics, 6(1), 555–579 | Review | https://doi.org/10.1146/annurev-economics-080213-041320 | [ABSTRACT-ONLY] | Abstract & metadata verified via Annual Reviews snippet |
| BE-25 | Morewedge, C. K., & Giblin, C. E. | 2015 | Explanations of the endowment effect: an integrative review | Trends in Cognitive Sciences, 19(6), 339–348 | Review | https://doi.org/10.1016/j.tics.2015.04.004 | [METADATA-ONLY] | PubMed/DOI/pages verified via search snippets |
| BE-26 | Norton, M. I., Mochon, D., & Ariely, D. | 2012 | The IKEA effect: When labor leads to love | Journal of Consumer Psychology, 22(3), 453–460 | Lab Exp | https://doi.org/10.1016/j.jcps.2011.08.002 | [ABSTRACT-ONLY] | Abstract & metadata verified via HBS Faculty page snippet |
| BE-27 | Mochon, D., Norton, M. I., & Ariely, D. | 2012 | Bolstering and restoring feelings of competence via the IKEA effect | International Journal of Research in Marketing, 29(4), 363–369 | Lab Exp | https://doi.org/10.1016/j.ijresmar.2012.05.001 | [METADATA-ONLY] | Citation/DOI verified via search snippets |
| BE-28 | Sarstedt, M., Neubert, D., & Barth, K. | 2017 | The IKEA effect. A conceptual replication | Journal of Marketing Behavior, 2(4), 307–312 | Replication | https://doi.org/10.1561/107.00000039 | [METADATA-ONLY] | Citation/DOI verified via BELab; findings summarized via Wikipedia/PMC8958763 snippets |
| BE-29 | Marsh, L. E., Kanngiesser, P., & Hood, B. | 2018 | When and how does labour lead to love? The ontogeny and mechanisms of the IKEA effect | Cognition, 170, 245–253 | Lab Exp (developmental) | https://doi.org/10.1016/j.cognition.2017.10.012 | [ABSTRACT-ONLY] | Abstract & metadata verified via PubMed snippet |
| BE-30 | Raghoebar, S., van Kleef, E., & de Vet, E. | 2017 | Self-crafting vegetable snacks: Testing the IKEA-effect in children | British Food Journal, 119(6), 1301–1312 | Field / Lab Exp (null) | https://doi.org/10.1108/bfj-09-2016-0443 | [METADATA-ONLY] | Citation/DOI verified via BELab snippet |
| BE-31 | Brunner, F., Gamm, F., & Mill, W. | 2023 | MyPortfolio: The IKEA effect in financial investment decisions | Journal of Banking & Finance, 154, 106529 | Lab / Online Exp (prereg. null) | https://doi.org/10.1016/j.jbankfin.2022.106529 | [ABSTRACT-ONLY] | Metadata/DOI verified via IDEAS/BELab; null findings verified via editorial review PDF snippet |
| BE-32 | Pelled, A. | 2025 | Labor Leads to Love, Right? A Meta-Analysis of the IKEA Effect | Psychology & Marketing (vol/issue/pages omitted) | Meta-analysis | https://doi.org/10.1002/mar.70064 | [ABSTRACT-ONLY] | Abstract & stats ($k=55$, $N=5,454$, $d=0.57$, $p<0.005$) verified via ResearchGate/SciSpace snippets |
| BE-33 | Thaler, R. H. | 1985 | Mental Accounting and Consumer Choice | Marketing Science, 4(3), 199–214 | Theory | https://doi.org/10.1287/mksc.4.3.199 | [ABSTRACT-ONLY] | Abstract & metadata verified via INFORMS/IDEAS snippets |
| BE-34 | Prelec, D., & Loewenstein, G. | 1998 | The Red and the Black: Mental Accounting of Savings and Debt | Marketing Science, 17(1), 4–28 | Theory / Survey Exp | https://doi.org/10.1287/mksc.17.1.4 | [ABSTRACT-ONLY] | Abstract & metadata verified via INFORMS/IDEAS snippets |
| BE-35 | Thaler, R. H. | 1999 | Mental accounting matters | Journal of Behavioral Decision Making, 12(3), 183–206 | Review | http://houdekpetr.cz/!data/public_html/papers/economics_psychology/Thaler-1999.pdf | [METADATA-ONLY] | Full Wiley SICI DOI truncated in snippets, omitted rather than guessed; archived PDF URL verified |
| BE-36 | Sussman, A. B., & Alter, A. L. | 2012 | The Exception Is the Rule: Underestimating and Overspending on Exceptional Expenses | Journal of Consumer Research, 39(4), 800–814 | Lab / Field Exp | https://doi.org/10.1086/665833 | [ABSTRACT-ONLY] | Metadata/DOI & partial abstract verified via Oxford Academic/IDEAS/Scholion snippets |
| BE-37 | Hastings, J. S., & Shapiro, J. M. | 2013 | Fungibility and Consumer Choice: Evidence from Commodity Price Shocks | Quarterly Journal of Economics, 128(4), 1449–1498 | Field Study (panel) | https://doi.org/10.1093/qje/qjt018 | [METADATA-ONLY] | Crossref-verified QJE 2013 DOI (corrected from `qjt020`, which is Mian et al. 2013); 2012 NBER WP 18248 DOI `10.3386/w18248` uses title *Mental Accounting and Consumer Choice* |
| BE-38 | Hastings, J., & Shapiro, J. M. | 2018 | How Are SNAP Benefits Spent? Evidence from a Retail Panel | American Economic Review, 108(12), 3493–3540 | Field Study (retail panel) | https://doi.org/10.1257/aer.20170866 | [VERIFIED-LIVE] | AEA page browsed live; MPCF out of SNAP 0.5–0.6 vs. cash; rejects fungibility |
| BE-39 | Priolo, G., et al. | 2026 | The Robustness of Mental Accounting Across 21 Countries | Journal of Consumer Research, Article ucag022 | Replication (multi-country) | https://doi.org/10.1093/jcr/ucag022 | [ABSTRACT-ONLY] | Abstract verified via VU/City/Tilburg snippets ($N=5,589$, 21 countries, 133/147 unpooled significant) |
| BE-40 | Laibson, D. | 1997 | Golden Eggs and Hyperbolic Discounting | Quarterly Journal of Economics, 112(2), 443–478 | Theory | https://doi.org/10.1162/003355397555253 | [METADATA-ONLY] | Metadata/DOI verified via Oxford Academic/EconPapers snippets |
| BE-41 | O'Donoghue, T., & Rabin, M. | 1999 | Doing It Now or Later | American Economic Review, 89(1), 103–124 | Theory | https://doi.org/10.1257/aer.89.1.103 | [VERIFIED-LIVE] | AEA page browsed live; abstract & metadata confirmed |
| BE-42 | DellaVigna, S., & Malmendier, U. | 2006 | Paying Not to Go to the Gym | American Economic Review, 96(3), 694–719 | Field Study | https://doi.org/10.1257/aer.96.3.694 | [METADATA-ONLY] | Metadata/DOI verified via AEA/IDEAS/ZORA snippets; exact unverified blog numbers omitted |
| BE-43 | Ashraf, N., Karlan, D., & Yin, W. | 2006 | Tying Odysseus to the Mast: Evidence From a Commitment Savings Product in the Philippines | Quarterly Journal of Economics, 121(2), 635–672 | Field Exp (RCT) | https://doi.org/10.1162/qjec.2006.121.2.635 | [ABSTRACT-ONLY] | Abstract verified via Yale ISPS/EconPapers snippets (202/710 opened; +81 pp savings at 12 mo) |
| BE-44 | Augenblick, N., Niederle, M., & Sprenger, C. | 2015 | Working Over Time: Dynamic Inconsistency in Real Effort Tasks | Quarterly Journal of Economics, 130(3), 1067–1115 | Lab Exp | https://doi.org/10.1093/qje/qjv020 | [ABSTRACT-ONLY] | Abstract verified via NBER/Stanford PDF snippets |
| BE-45 | Imai, T., Rutter, T. A., & Camerer, C. F. | 2021 | Meta-Analysis of Present-Bias Estimation using Convex Time Budgets | The Economic Journal, 131(636), 1788–1814 | Meta-analysis | https://ideas.repec.org/a/oup/econjl/v131y2021i636p1788-1814..html | [ABSTRACT-ONLY] | Abstract verified via IDEAS/RePEc snippet (220 estimates, 28 articles); DOI omitted (not shown verbatim) |
| BE-46 | Cheung, S. L., Tymula, A., & Wang, X. | 2026 | A Meta-Analysis of Quasi-Hyperbolic Discounting | Management Science, 72(12), 10258–10271 | Meta-analysis | https://doi.org/10.1287/mnsc.2023.04003 | [VERIFIED-LIVE] | IDEAS/RePEc page browsed live (86 studies; money $\beta=0.938$, nonmonetary $\beta=0.750$) |
| BE-47 | Iyengar, S. S., & Lepper, M. R. | 2000 | When choice is demotivating: Can one desire too much of a good thing? | Journal of Personality and Social Psychology, 79(6), 995–1006 | Field & Lab Exp | https://doi.org/10.1037/0022-3514.79.6.995 | [METADATA-ONLY] | PubMed/DOI verified via search snippets |
| BE-48 | Scheibehenne, B., Greifeneder, R., & Todd, P. M. | 2010 | Can There Ever Be Too Many Options? A Meta-Analytic Review of Choice Overload | Journal of Consumer Research, 37(3), 409–425 | Meta-analysis | https://doi.org/10.1086/651235 | [ABSTRACT-ONLY] | Metadata verified via Oxford/IDEAS; 50 experiments, 63 conditions, $N=5,036$, $d=0.02$ via PDF/re-analysis snippets |
| BE-49 | Chernev, A., Böckenholt, U., & Goodman, J. | 2015 | Choice overload: A conceptual review and meta-analysis | Journal of Consumer Psychology, 25(2), 333–358 | Meta-analysis / Review | https://doi.org/10.1016/j.jcps.2014.08.002 | [ABSTRACT-ONLY] | Metadata & 4 moderators verified via author PDF snippet; 99 observations, $N=7,202$ corroborated across reviews |
| BE-50 | Arkes, H. R., & Blumer, C. | 1985 | The psychology of sunk cost | Organizational Behavior and Human Decision Processes, 35(1), 124–140 | Lab & Field Exp | https://doi.org/10.1016/0749-5978(85)90049-4 | [ABSTRACT-ONLY] | Metadata/DOI & key excerpts verified via ResearchGate/Scribd PDF snippets |
| BE-51 | Sleesman, D. J., Conlon, D. E., McNamara, G., & Miles, J. E. | 2012 | Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment | Academy of Management Journal, 55(3), 541–562 | Meta-analysis | https://doi.org/10.5465/amj.2010.0696 | [ABSTRACT-ONLY] | Abstract & DOI verified via AOM/ORCID snippets |
| BE-52 | Roth, S., Robbert, T., & Straus, L. | 2015 | On the sunk-cost effect in economic decision-making: A meta-analytic review | Business Research, 8(1), 99–138 | Meta-analysis | https://doi.org/10.1007/s40685-014-0014-8 | [ABSTRACT-ONLY] | Abstract verified via EconStor/NDLI snippets (98 effect sizes; utilization vs. progress) |
| BE-53 | Petrov, N. B., Chan, Y. K. M., Lau, C. N., et al. | 2023 | Sunk Cost Effects for Time Versus Money: Replication and Extensions Registered Report of Soman (2001) | International Review of Social Psychology, 36, 17 | Replication (Registered Report) | https://doi.org/10.5334/irsp.883 | [ABSTRACT-ONLY] | Abstract & stats ($N=821$) verified via PMC12372683/PubMed 40951812 snippets |
| BE-54 | Ellsberg, D. | 1961 | Risk, Ambiguity, and the Savage Axioms | Quarterly Journal of Economics, 75(4), 643–669 | Theory | https://doi.org/10.2307/1884324 | [METADATA-ONLY] | Metadata/DOI verified via Oxford Academic/EconPapers snippets |
| BE-55 | Gilboa, I., & Schmeidler, D. | 1989 | Maxmin Expected Utility with Non-Unique Prior | Journal of Mathematical Economics, 18, 141–153 | Theory | https://doi.org/10.1016/0304-4068(89)90018-9 | [METADATA-ONLY] | Citation/DOI verified via search snippets; issue omitted (not shown verbatim) |
| BE-56 | Klibanoff, P., Marinacci, M., & Mukerji, S. | 2005 | A Smooth Model of Decision Making under Ambiguity | Econometrica, 73(6), 1849–1892 | Theory | https://doi.org/10.1111/j.1468-0262.2005.00640.x | [METADATA-ONLY] | Citation/DOI verified via EconPapers/ORA snippets |
| BE-57 | Heath, C., & Tversky, A. | 1991 | Preference and belief: Ambiguity and competence in choice under uncertainty | Journal of Risk and Uncertainty, 4(1), 5–28 | Lab Exp | https://doi.org/10.1007/BF00057884 | [METADATA-ONLY] | Citation/DOI verified via reference snippets |
| BE-58 | Trautmann, S. T., & van de Kuilen, G. | 2015 | Ambiguity Attitudes | In G. Keren & G. Wu (Eds.), The Wiley Blackwell Handbook of Judgment and Decision Making (pp. 89–116), Wiley | Review (chapter) | https://doi.org/10.1002/9781118468333.ch3 | [METADATA-ONLY] | Citation/DOI verified via Tilburg/ResearchGate snippets |
| BE-59 | Dimmock, S. G., Kouwenberg, R., Mitchell, O. S., & Peijnenburg, K. | 2016 | Ambiguity aversion and household portfolio choice puzzles: Empirical evidence | Journal of Financial Economics, 119(3), 559–577 | Field Survey | https://doi.org/10.1016/j.jfineco.2016.01.003 | [ABSTRACT-ONLY] | Abstract verified via PubMed/IDEAS snippets |
| BE-60 | Kocher, M. G., Lahno, A. M., & Trautmann, S. T. | 2018 | Ambiguity aversion is not universal | European Economic Review, 101, 268–283 | Lab Exp | https://doi.org/10.1016/j.euroecorev.2017.09.016 | [VERIFIED-LIVE] | IDEAS/RePEc page browsed live; aversion only for moderate-likelihood gains |
| BE-61 | Bühren, C., Meier, F., & Pleßner, M. | 2023 | Ambiguity aversion: bibliometric analysis and literature review of the last 60 years | Management Review Quarterly, 73(2), 495–525 | Systematic Review / Bibliometric | https://doi.org/10.1007/s11301-021-00250-9 | [ABSTRACT-ONLY] | Abstract & PRISMA count (524 publications) verified via PMC8667021/IDEAS snippets |

### Citation Verification Summary
- **`[VERIFIED-LIVE]`:** 8 (BE-05, BE-06, BE-07, BE-16, BE-38, BE-41, BE-46, BE-60)
- **`[ABSTRACT-ONLY]`:** 34 (BE-01, BE-02, BE-04, BE-08, BE-09, BE-10, BE-11, BE-13, BE-14, BE-17, BE-19, BE-20, BE-22, BE-23, BE-24, BE-26, BE-29, BE-31, BE-32, BE-33, BE-34, BE-36, BE-39, BE-43, BE-44, BE-45, BE-48, BE-49, BE-50, BE-51, BE-52, BE-53, BE-59, BE-61)
- **`[METADATA-ONLY]`:** 19 (BE-03, BE-12, BE-15, BE-18, BE-21, BE-25, BE-27, BE-28, BE-30, BE-35, BE-37, BE-40, BE-42, BE-47, BE-54, BE-55, BE-56, BE-57, BE-58)
- **`[UNVERIFIED-DO-NOT-TRUST]`:** 0
- **Total Citations:** 8 + 34 + 19 + 0 = **61** (BE-01 through BE-61)
