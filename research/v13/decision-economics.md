# Business Foresight v1.3 — Workstream 4: Decision Economics

> **Status**: Research-only reference module (v1.3 draft input; NOT a runtime skill prompt).  
> **Scope**: 8 core Decision Economics mechanisms, each structured across 12 standardized analytical subsections, grounded in verified primary/meta-analytic literature with explicit verification tags and cross-workstream double-counting guards.  
> **Evidence Policy**: Zero fabricated DOIs, URLs, sample sizes, or effect sizes. Unverified statistics are explicitly omitted. Every citation is tagged `[VERIFIED-LIVE]`, `[ABSTRACT-ONLY]`, `[METADATA-ONLY]`, or `[UNVERIFIED-DO-NOT-TRUST]` (see final Evidence Register table).  
> **Verification Date**: December 29, 2026.

## Mechanism Index & Cross-Workstream Map

| # | Mechanism | Core Economic Question | Primary Workstream Overlaps (Double-Counting Guards) | Key Citation IDs |
|---|---|---|---|---|
| 1 | Opportunity cost | What is the net value of the best forgone alternative using the *same binding scarce resource*? | Economic value of time savings (WS3), mental accounting (WS1), present bias (WS1) | DE-01 to DE-07 |
| 2 | Sunk versus avoidable costs | Which future cash/time outflows actually differ across alternatives going forward? | Sunk cost fallacy (WS1), loss aversion (WS1), switching costs (WS2), career/reputational risk (WS2) | DE-08 to DE-18 |
| 3 | Marginal decision analysis | Does the next discrete increment generate positive incremental contribution net of full induced costs? | Opportunity cost (DE-1), economic value of time savings (WS3), switching costs (WS2) | DE-19 to DE-22 |
| 4 | Expected value of information | Does gathering a specific signal change a decision enough to justify its cost and delay? | Ambiguity aversion (WS1), present bias (WS1), revealed vs. stated preferences (WS3) | DE-23 to DE-28 |
| 5 | Real options | What is the value of deferring, staging, expanding, switching, or abandoning an irreversible commitment? | Ambiguity aversion (WS1), loss aversion (WS1), switching costs (WS2), sunk cost fallacy (WS1) | DE-29 to DE-34 |
| 6 | Reversibility | How much non-recoverable economic, legal, or reputational loss remains if the decision is reversed? | Switching costs (WS2), loss aversion (WS1), sunk vs. avoidable costs (DE-2), real options (DE-5) | DE-35 to DE-39, DE-55 |
| 7 | Regret minimization | Under unquantifiable uncertainty, which choice minimizes worst-case ex-post shortfall vs. the best action in that state? | Loss aversion (WS1), ambiguity aversion (WS1), career/reputational risk (WS2), present bias (WS1) | DE-40 to DE-43 |
| 8 | Resource-constrained entrepreneurship | How should cash- or capacity-constrained ventures sequence hypotheses, affordable losses, and improvised resources? | EVOI (DE-4), real options (DE-5), reversibility (DE-6), sunk cost fallacy (WS1), economic value of time savings (WS3) | DE-44 to DE-54 |

---

## 1. Opportunity cost

### 1. Scientific definition
Opportunity cost is the economic value of the **best mutually exclusive forgone alternative** sacrificed when committing a scarce, binding resource (cash, capacity, labor hours, attention, or physical space) to a chosen action. Formally, if action $a$ and competing feasible actions $a' \in \mathcal{A} \setminus \{a\}$ draw on the same constrained resource $R$, then the opportunity cost of choosing $a$ is $OC(a) = \max_{a' \in \mathcal{A} \setminus \{a\}} V(a')$, and the economic profit (surplus) of $a$ is $V(a) - OC(a)$. Crucially, only the single *best* forgone alternative counts—not the sum of all unchosen alternatives—and an unallocated, truly idle resource with zero competing use has an opportunity cost of zero.

### 2. Primary academic sources with DOI or verified URL
- **Maguire, Persson, & Tinghög (2023; online 2025)** [DE-01] `[VERIFIED-LIVE]` — *Opportunity cost neglect: a meta-analysis*, *Journal of the Economic Science Association*, 9(2), 176–192. DOI: `10.1007/s40881-023-00134-6`. (First preregistered meta-analysis covering 12 articles, 39 experiments, 12,093 participants, $N = 14,005$ observations.)
- **Frederick, Novemsky, Wang, Dhar, & Nowlis (2009)** [DE-02] `[METADATA-ONLY]` — *Opportunity Cost Neglect*, *Journal of Consumer Research*, 36(4), 553–561. DOI: `10.1086/599764`. (Foundational behavioral demonstration; statistics corroborated via [DE-01] and [DE-04].)
- **Spiller (2011)** [DE-03] `[METADATA-ONLY]` — *Opportunity Cost Consideration*, *Journal of Consumer Research*, 38(4), 595–610. DOI: `10.1086/660045`. (Links opportunity cost consideration to situational budget constraints and accessibility of alternatives; corroborated via [DE-04].)
- **Plantinga, Krijnen, Zeelenberg, & Breugelmans (2018)** [DE-04] `[VERIFIED-LIVE]` — *Evidence for Opportunity Cost Neglect in the Poor*, *Journal of Behavioral Decision Making*, 31(1), 65–73. DOI: `10.1002/bdm.2041`. (Five high-powered experiments testing income/scarcity moderation.)
- **Persson & Tinghög (2020)** [DE-05] `[ABSTRACT-ONLY]` — *Opportunity cost neglect in public policy*, *Journal of Economic Behavior & Organization*, 170, 301–312. DOI: `10.1016/j.jebo.2019.12.012`. (Experiments with general public and healthcare priority-setting experts, $n = 957$.)
- **Potter & Sanders (2012)** [DE-06] `[ABSTRACT-ONLY]` — *Do Economists Recognize an Opportunity Cost When They See One? A Dismal Performance or an Arbitrary Concept?*, *Southern Economic Journal*, 79(2), 248–256. DOI: `10.4284/0038-4038-2011.218`. (Theoretical and methodological critique of [DE-07].)
- **Ferraro & Taylor (2005)** [DE-07] `[METADATA-ONLY]` — *Do Economists Recognize an Opportunity Cost When They See One? A Dismal Performance from the Dismal Science*, *The B.E. Journal of Economic Analysis & Policy*, 4(1), 1–12. URL: `https://ideas.repec.org/a/bpj/bejeap/vcontributions.4y2005i1n7.html`. (Survey of $n = 199$ professional economists; 21.6% figure verified via [DE-06].)

### 3. Empirical evidence and contradictory findings
- **Substantially smaller meta-analytic effect than seminal study**: While **Frederick et al. (2009)** [DE-02] reported large declines in willingness to buy when opportunity costs were made explicit (Cohen's $d = 0.45\text{–}0.85$, as cited in [DE-01]), the preregistered meta-analysis by **Maguire, Persson, & Tinghög (2023/2025)** [DE-01] across 39 experiments ($N = 14,005$ observations, 12,093 participants, 5 countries) found a **small but robust** random-effects effect of **Cohen's $d = 0.22$** (95% CI [0.15, 0.27]; $\log \text{OR} = 0.39$, $z = 6.02$, $p < 0.0001$, rate change 1.48; moderate heterogeneity $I^2 = 63.11\%$, $Q(38) = 103.01$, $p < 0.0001$).
- **Publication bias & outlier sensitivity**: In [DE-01], funnel plot asymmetry tests were significant *with* [DE-02] included (Regression test $z = 2.56, p = 0.01$; Rank Correlation Kendall's $\tau = 0.28, p = 0.01$), and became **non-significant** when [DE-02] was excluded ($z = 0.85, p = 0.40$; $\tau = 0.13, p = 0.29$). Excluding [DE-02], the pooled effect fell to **Cohen's $d = 0.16$** (95% CI [0.10, 0.22]; $\log \text{OR} = 0.29$, $z = 5.05$, $p < 0.0001$, rate change 1.34).
- **Scarcity hypothesis contradicted**: Prior work ([DE-03], plus scarcity theory discussed in [DE-04]) predicted that people under tighter budget constraints should spontaneously attend to opportunity costs. **Plantinga et al. (2018)** [DE-04] tested this in 5 experiments (note minor published text discrepancy: abstract states `N = 2325`, Methods/Table 1 sum to `N = 2438`) and **rejected the prediction**: reminding participants of opportunity costs reduced buying from 62.8% (control) to 47.8% (reminder), **OR = 0.54** (95% CI [0.39, 0.74], $z = -3.81, p < 0.001$; $Q(4) = 13.25, p = 0.010$), with **no negative interaction with effective income** ($b = 0.08, z = 1.22, p = 0.222$, 95% CI [−0.05, 0.21]). If anything, in Experiment 2 (tablet) and exploratory analyses of material goods, lower-income participants showed *stronger* neglect.
- **Domain, age, and reversal anomalies**: **Persson & Tinghög (2020)** [DE-05] ($n = 957$) found opportunity cost reminders reduced willingness to fund public health programs by 6–10 percentage points, **failed to confirm** opportunity cost neglect in private consumption overall, and found an age reversal (younger participants exhibited neglect; older participants spent *more* when reminded).
- **Conceptual disagreement among trained economists**: **Ferraro & Taylor (2005)** [DE-07] found only **21.6%** of 199 professional economists chose the keyed "correct" answer to a concert-ticket opportunity cost question. However, **Potter & Sanders (2012)** [DE-06] demonstrated that depending on accounting conventions and substitute-good willingness-to-pay assumptions, *every* answer choice in [DE-07] is theoretically defensible—highlighting ambiguity in real-world framing rather than pure incompetence.

### 4. Replication limitations and boundary conditions
- **Hypothetical vignette dominance**: In [DE-01], nearly all 39 experiments used hypothetical choices (only one experiment in [DE-02] used consequential choices), and two-thirds relied on online convenience samples (MTurk/Prolific).
- **Under-represented non-consumer domains**: Over half (21 of 39) of the experiments in [DE-01] were consumer-goods choices; evidence in B2B procurement, capital budgeting, and intertemporal/time allocation remains thin.
- **Situational vs. structural scarcity**: Situational tight pay-cycles induce look-ahead in [DE-03], whereas chronic low income does *not* eliminate neglect in [DE-04]; structural constraints do not automatically substitute for explicit choice prompts.
- **Bindingness condition**: Economic opportunity cost applies strictly when alternatives compete for the **same scarce, non-shareable resource** within the same time window. Imputing peak-period value to off-peak idle capacity systematically overstates opportunity cost.

### 5. Observable business indicators
- Proposals evaluated solely against "is accounting ROI > 0?" or "did we already pay salaries?" without naming a mutually exclusive displaced project.
- Full utilization ($\ge 95\text{–}100\%$) of a bottleneck role (senior engineer, certified technician, press line, ICU bed, cash runway) paired with low-value "yes" approvals.
- Decisions framed as binary *opportunities* ("Should we take Project A?") rather than comparative *choices* ("Should we do A instead of B, or hold capacity for C?").
- Unpriced founder/executive hours omitted from project contribution statements when those hours displace revenue-generating sales or delivery.
- Backlog queues growing while throughput revenue stays flat or declines.

### 6. Alternative rational explanations (or when naive application fails)
- **Zero-slack vs. genuine slack**: Assigning an aggressive opportunity cost rate to genuinely idle labor or unused off-peak capacity falsely rejects cash-positive work.
- **Search and coordination costs**: Exhaustively enumerating every conceivable alternative across the firm can exceed the surplus differential between the top two options (bounded rationality).
- **Non-fungibility and skill specificity**: An idle junior designer cannot instantly execute a bottlenecked database migration; quoting the senior DBA's hourly value as the junior's opportunity cost commits a category error.
- **Strategic/relational side benefits**: Accepting a lower-margin anchor contract may unlock distribution, references, or learning that raises the value of *future* alternatives beyond the immediate forgone margin.

### 7. Falsification conditions
An "opportunity cost neglect" diagnosis is falsified if:
1. The resource committed has verified spare capacity throughout the delivery window with zero displaced revenue, service degradation, or burnout cost.
2. No feasible alternative $a'$ uses the same scarce resource inside the same horizon (non-fungibility or missing demand for alternative output).
3. Making the exact best forgone alternative explicit with matched units does not lower the decision maker's willingness to approve the focal project.
4. The claimed alternative $a'$ is unverified/hypothetical (e.g., assumed pipeline sales with no paying authority), meaning $OC(a)$ has been fabricated rather than observed.

### 8. Practical decision rules
- **Core economic profit test**: For mutually exclusive uses of binding resource $R$ over horizon $T$:
  $$\text{Economic Profit}(a) = V_{\text{net}}(a) - \max_{a' \in \mathcal{A}_{\text{feasible}} \setminus \{a\}} V_{\text{net}}(a')$$
  Approve $a$ only if $\text{Economic Profit}(a) \ge 0$ (where $V_{\text{net}}$ uses consistent currency units, e.g., USD or contribution per bottleneck-hour).
- **Bottleneck contribution rate rule**: When multiple divisible jobs compete for one scarce resource with capacity $K$ (hours, machine-hours, USD cash):
  $$r_i = \frac{\text{Price}_i - \text{Avoidable Variable Cost}_i}{\text{Bottleneck Units Consumed}_i} \quad \left[\frac{\text{USD}}{\text{unit of } R}\right]$$
  Rank descending by $r_i$ and allocate up to $K$.
- **Idle-capacity check**: If spare capacity $\ge$ required units and no competing demand exists in horizon $T$, set $OC(R) = 0$ (plus any wear/fatigue/option-value cost).
- **No fabricated benchmarks**: Never plug in "CEO target hourly rate" or peak-season average margin unless that exact hour can be converted into cash by a verified alternative during horizon $T$.

### 9. Fictional positive example
**Al-Noor Packaging** (fictional corrugated-box manufacturer) has **40 senior engineering hours** available next month before hitting its hard capacity cap (already fully salaried).
- **Project A (internal dashboard redesign)**: Avoidable vendor cost = \$0; estimated productivity saving (verified downstream labor reduction) = **\$4,000** ($\frac{\$4{,}000}{40\text{ hr}} = \$100/\text{hr}$).
- **Project B (custom SKU workflow for a contracted distributor)**: Avoidable cash cost = \$0; contracted fee net of delivery = **\$12,000** ($\frac{\$12{,}000}{40\text{ hr}} = \$300/\text{hr}$).
- **Accounting view**: Both look "profitable" because engineering salary is fixed.
- **Opportunity-cost view**: Choosing A forfeits B: $\text{EP}(A) = \$4{,}000 - \$12{,}000 = -\$8{,}000$. Choosing B forfeits A: $\text{EP}(B) = \$12{,}000 - \$4{,}000 = +\$8{,}000$. **Decision**: Allocate the 40 hours to **Project B**; defer A until slack exists.

### 10. Fictional counterexample
**Cedar Creek Bakery** (fictional local bakery) receives a one-off Tuesday-afternoon wholesale pastry order requiring **10 oven/baker hours**. Tuesday afternoons are off-peak: the baker is salaried with 10 truly unallocated hours, ovens are already warmed, no retail demand is displaced, and no competing order exists.
- **Order economics**: Revenue = \$600; avoidable ingredients + boxes + incremental utilities = \$350; incremental contribution = **+\$250** (\$25/hr).
- **Naive opportunity-cost error**: An advisor applies the bakery's *Saturday morning peak margin* (\$40/hr × 10 hr = \$400) as the "opportunity cost" and concludes net = $\$250 - \$400 = -\$150$, rejecting the order.
- **Reality**: Saturday peak demand cannot be shifted to Tuesday afternoon, so true $OC = \$0$. Rejecting destroys **\$250** in real cash contribution.

### 11. Applicability across industries
- **B2B SaaS / Software**: Engineering roadmap prioritization (core retention vs. custom enterprise one-offs); CSM/solutions-engineer hours.
- **Professional Services & Healthcare**: Billable consultant/surgeon/bed-day allocation where capacity is strictly fixed in the short run.
- **Manufacturing & Logistics**: Bottleneck machine-hours, dock doors, cold-storage pallets, fleet tonnage.
- **Consumer & E-commerce**: Ad spend budget allocation across channels; shelf space/working capital tied up in slow-moving SKUs.
- **Public Sector / Nonprofits**: Fixed annual budgets where funding one program directly displaces QALYs or beneficiaries elsewhere ([DE-05]).

### 12. Risks of misuse or double counting
- **Overlap with Economic Value of Time Savings (WS3)**: Treating "saved hours" as both an explicit revenue gain AND an opportunity-cost reduction double-counts the exact same hour. Count a freed hour **once**, valued only at its *actual* next-best cash-converting (or verified utility) use.
- **Overlap with Mental Accounting (WS1)**: Rigid departmental budgets can fabricate artificial opportunity costs (or hide real ones) by banning cross-bucket comparisons.
- **Overlap with Present Bias (WS1)**: Immediate, vivid alternatives feel like larger opportunity costs than distant compounding alternatives (e.g., short-term consulting cash vs. product reliability).
- **Double-counting with Switching Costs (WS2) & Sunk Cost Fallacy (WS1)**: Never deduct both an unrecoverable sunk expenditure *and* the opportunity cost of redeploying a non-cash-generating asset.

---

## 2. Sunk versus avoidable costs

### 1. Scientific definition
A **sunk cost** is an expenditure of money, time, or effort that has **already been incurred and cannot be recovered** regardless of which action is chosen next. An **avoidable cost** is any future outflow that **can still be prevented** by choosing an alternative action (or shutting down / abandoning). Under normative forward-looking choice theory, optimal decisions depend *exclusively* on **avoidable future costs and future benefits** across alternatives; sunk costs cancel out identically from every option's differential payoff:
$$\Delta \pi(a_1, a_2) = \left[B(a_1) - C_{\text{avoid}}(a_1) - \cancel{C_{\text{sunk}}}\right] - \left[B(a_2) - C_{\text{avoid}}(a_2) - \cancel{C_{\text{sunk}}}\right]$$
If an asset has resale, salvage, or scrap value $S$, then $S$ is **avoidable** (forgone if kept, recovered if sold), while $(\text{Historical Cost} - S)$ is sunk.

### 2. Primary academic sources with DOI or verified URL
- **Arkes & Blumer (1985)** [DE-08] `[METADATA-ONLY]` — *The psychology of sunk cost*, *Organizational Behavior and Human Decision Processes*, 35(1), 124–140. DOI: `10.1016/0749-5978(85)90049-4`. (Classic behavioral demonstration; vignette properties examined in [DE-18].)
- **Roth, Robbert, & Straus (2015)** [DE-09] `[ABSTRACT-ONLY]` — *On the sunk-cost effect in economic decision-making: A meta-analytic review*, *Business Research*, 8(1), 99–138. DOI: `10.1007/s40685-014-0014-8`. (Meta-analysis of 98 effect sizes distinguishing utilization vs. progress decisions.)
- **Sleesman, Conlon, McNamara, & Miles (2012)** [DE-10] `[METADATA-ONLY]` — *Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment*, *Academy of Management Journal*, 55(3), 541–562. DOI: `10.5465/amj.2010.0696`. (Synthesizes multiple psychological, social, and structural escalation drivers.)
- **Friedman, Pommerenke, Lukose, Milam, & Huberman (2007)** [DE-11] `[ABSTRACT-ONLY]` — *Searching for the sunk cost fallacy*, *Experimental Economics*, 10(1), 79–104. DOI: `10.1007/s10683-006-9134-0`. (Incentivized lab experiment finding a "surprisingly small" sunk cost effect.)
- **Ashraf, Berry, & Shapiro (2010)** [DE-12] `[ABSTRACT-ONLY]` — *Can Higher Prices Stimulate Product Use? Evidence from a Field Experiment in Zambia*, *American Economic Review*, 100(5), 2383–2413. DOI: `10.1257/aer.100.5.2383`. (Field experiment separating screening vs. sunk-cost effects.)
- **Negrini, Riedl, & Wibral (2022)** [DE-13] `[ABSTRACT-ONLY]` — *Sunk cost in investment decisions*, *Journal of Economic Behavior & Organization*, 200, 1105–1135. DOI: `10.1016/j.jebo.2022.06.028`. (Incentivized two-stage experiment documenting a **reverse** sunk cost effect.)
- **McAfee, Mialon, & Mialon (2010)** [DE-14] `[ABSTRACT-ONLY]` — *Do Sunk Costs Matter?*, *Economic Inquiry*, 48(2), 323–336. DOI: `10.1111/j.1465-7295.2008.00184.x`. (Formal economic theory showing when conditioning on past costs is rational.)
- **Dorison, Umphres, & Lerner (2022)** [DE-15] `[ABSTRACT-ONLY]` — *Staying the course: Decision makers who escalate commitment are trusted and trustworthy*, *Journal of Experimental Psychology: General*, 151(4), 960–965. DOI: `10.1037/xge0001101`. (3 preregistered experiments, $N = 3,888$, showing reputational rewards for escalating.)
- **Soman (2001)** [DE-16] `[METADATA-ONLY]` — *The mental accounting of sunk time costs: why time is not like money*, *Journal of Behavioral Decision Making*, 14(3), 169–185. DOI: `10.1002/bdm.370`.
- **Petrov, Chan, et al. (2023)** [DE-17] `[ABSTRACT-ONLY]` — *Sunk Cost Effects for Time Versus Money: Replication and Extensions Registered Report of Soman (2001)*, *International Review of Social Psychology*, 36, 17. DOI: `10.5334/irsp.883`. (Registered Report, $N = 821$, mixed replication.)
- **Białek & Biesiada (2025)** [DE-18] `[VERIFIED-LIVE]` — *On the Low Reliability of Sunk Cost Vignettes*, *Brain Sciences*, 15(8), 808. DOI: `10.3390/brainsci15080808`. (Psychometric test of classic sunk cost vignettes, $N = 395$.)

### 3. Empirical evidence and contradictory findings
- **Meta-analytic distinction matters**: **Roth, Robbert, & Straus (2015)** [DE-09] synthesized **98 effect sizes** of monetary sunk costs and confirmed the effect emerges overall, *but* magnitude and moderators depend on whether the choice is a **utilization decision** (using something already paid for—attenuated by time) versus a **progress decision** (committing new resources to continue/complete a project—most relevant in business). Older adults were less susceptible than younger adults.
- **Null/small findings in incentivized & field settings**: **Friedman et al. (2007)** [DE-11] tested 11 treatment variables in an incentivized computer search task and observed only a **"surprisingly small"** sunk cost effect, insensitive to proposed psychological drivers. In a real-world field experiment on water purification in Zambia, **Ashraf, Berry, & Shapiro (2010)** [DE-12] found **economically important screening effects** (higher prices select higher-use buyers) but **"no consistent evidence of sunk-cost effects."**
- **Reversal in incentivized investments**: **Negrini, Riedl, & Wibral (2022)** [DE-13] ran a two-stage incentivized continuation experiment and observed a **robust *reverse* sunk cost effect** (larger initial investment → *lower* probability of continuing), even while replicating the classic bias in hypothetical scenarios with the same paradigm. Authors attribute the reversal to risk aversion without asset integration and loss aversion.
- **Mixed registered replication for sunk time vs. money**: **Petrov et al. (2023)** [DE-17] ($N = 821$) replicated the money-vs.-time difference in Soman's Study 1 (original $\phi_c = .61$ [.43, .78]; replication $\phi_c = .38$ [.31, .45]), **failed to replicate** it in Study 2 (sunk cost effects appeared for *both* money $\phi_c = .23$ [.14, .33] and time $\phi_c = .32$ [.23, .42], vs. original time $\phi_c = .02$), and **failed to replicate** Study 5 (money-like accounting strengthening sunk-time effects).
- **Poor psychometric unity across classic vignettes**: **Białek & Biesiada (2025)** [DE-18] ($N = 395$: Exp 1 $n = 198$, Exp 2 $n = 197$) showed canonical vignettes from Arkes & Blumer (1985) and Soman (2001) have **unacceptable internal consistency ($\omega = 0.14\text{–}0.57$)** and weak intercorrelations (e.g., Michigan ski trip vs. airline scenario $r = -0.02$), implying "sunk cost behavior" conflates multiple distinct motives (loss aversion, social signaling, consistency, optimistic belief updating).
- **Multi-driver escalation & reputational utility**: **Sleesman et al. (2012)** [DE-10] emphasized that sunk costs are only one of several psychological, social, and structural drivers of escalation. **Dorison, Umphres, & Lerner (2022)** [DE-15] ($N = 3,888$) showed observers attribute greater trustworthiness to escalators and **entrust 29% more money** to them, while escalators actually return **15% more money** in trust games—creating real reputational incentives to stay the course.

### 4. Replication limitations and boundary conditions
- **Hypothetical vs. incentivized gap**: The largest effects arise in hypothetical vignettes ([DE-08], [DE-13]), whereas real-money experiments often shrink ([DE-11]), vanish ([DE-12]), or reverse ([DE-13]).
- **Construct heterogeneity**: Per [DE-18], you cannot assume a manager who honors sunk costs in one scenario (e.g., personal spending) behaves identically in a corporate progress decision.
- **Utilization vs. progress**: Time decays utilization sunk costs ([DE-09]); in B2B settings, escalating *new* cash/headcount (progress decisions) is structurally different from merely consuming prepaid seats.
- **Partial recoverability**: Real business assets are rarely 0% or 100% sunk; resale markets, vendor credit memos, and tax write-offs turn portions of historical spend into **avoidable/recoverable** cash.

### 5. Observable business indicators
- Investment memos justifying incremental spend using phrasing like "we've already invested \$X, we can't walk away now" or "need to recoup our spend."
- Reporting total *historical-plus-future* project P&L instead of isolated *forward-only* net cash flow vs. shutdown/alternative.
- Failure to separate **contractual cancellation penalties** and **salvage/resale value** from unrecoverable past invoices.
- Ignoring **sunk-cost screening** (confusing willingness to pay today with prior commitment by the same buyer cohort).

### 6. Alternative rational explanations (or when naive application fails)
**McAfee, Mialon, & Mialon (2010)** [DE-14] rigorously show three conditions under which conditioning future decisions on past sunk costs is **rational**:
1. **Informational content**: Past outlays may carry Bayesian signal about true remaining cost, technical feasibility, or asset quality.
2. **Reputational concerns**: Abandoning a visibly championed initiative can penalize credibility with boards, lenders, customers, or partners (empirically corroborated by [DE-15]).
3. **Financial and time constraints**: Binding cash/time limits mean prior outlays depleted remaining liquidity, raising the shadow price of continuing or forcing a risk-averse truncation (consistent with [DE-13]).
- **Additionally (forward-looking confusion)**: Historical *commitments* often create *future* avoidable liabilities (e.g., lease termination fees, SLA penalties, severance) that are NOT sunk and *must* be counted.

### 7. Falsification conditions
A "sunk cost fallacy" claim is falsified if:
1. When framed purely on a **zero-based forward-looking sheet** (historical outlays masked; only future cash inflows, avoidable costs, salvage values, and exit penalties shown), the continuation option *still* beats all alternatives including shutdown.
2. The prior expenditure carries verified Bayesian information about higher success probability or lower remaining cost compared to starting fresh.
3. The decision maker faces a binding external termination/reputational penalty whose expected cost exceeds the net loss of finishing.
4. Apparent "sunk-cost usage" by customers is actually a **selection/screening effect** ([DE-12]).

### 8. Practical decision rules
- **Zero-based forward comparison test**: Strip every unrecoverable past invoice to zero. Compare every candidate $a \in \{\text{continue}, \text{pivot}, \text{sell/wind-down}\}$ strictly on:
  $$V_{\text{fwd}}(a) = \text{PV}(\text{Future Inflows}_a) + \text{Salvage/Refund}_a - \text{Avoidable Future Costs}_a - \text{Exit/Reputation Penalties}_a$$
  Select $\arg\max_a V_{\text{fwd}}(a)$.
- **Salvage separation rule**: Historical book cost $H$ is irrelevant except via tax shields $\tau \cdot (\text{tax loss on disposal})$. Cash recoverable today ($S$) enters positively under "abandon/sell" (equivalently, as an opportunity cost of "continue").
- **Pre-commitment kill criteria**: Because personal responsibility and trust signals bias mid-stream abandonment ([DE-10], [DE-15]), write falsifiable stop/continue thresholds *before* spending the initial tranche.

### 9. Fictional positive example
**Helios Diagnostics Lab** (fictional biotech SME) previously spent **\$180,000** (non-refundable, zero resale value, ignore tax shield for simplicity) developing a legacy reagent assay.
- **Continue legacy**: Avoidable remaining cost = **\$90,000**; PV of future net cash inflows = **\$70,000** → $V_{\text{fwd}}(\text{continue}) = \$70{,}000 - \$90{,}000 = \mathbf{-\$20{,}000}$.
- **Shut down (no replacement)**: Avoidable cost = \$0; inflows = \$0 → $V_{\text{fwd}}(\text{stop}) = \mathbf{\$0}$.
- **Pivot to licensed assay**: Avoidable licensing + setup = **\$50,000**; PV of future net cash inflows = **\$110,000** → $V_{\text{fwd}}(\text{pivot}) = \$110{,}000 - \$50{,}000 = \mathbf{+\$60{,}000}$.
- **Decision**: Ignore the \$180,000 sunk spend. Choose **pivot** (+\$60,000 vs. −\$20,000 continue, saving **\$80,000** going forward; and even without pivot, stopping saves \$20,000 vs. continuing).

### 10. Fictional counterexample
**Northwind Freight** (fictional regional logistics operator) spent **\$500,000** (non-refundable) migrating its dispatch system, which is 85% complete. Remaining finish cost = **\$60,000**. Operational benefit of the completed system (PV) = **\$120,000**. Abandoning and rebuilding from scratch costs **\$140,000** for the same \$120,000 benefit. Abandoning outright without rebuilding incurs a **\$45,000** customer SLA termination penalty.
- **Naive "kill the underwater \$500k project" reaction**: Looks at total accounting result ($\$120{,}000 - \$560{,}000 = -\$440{,}000$) and abandons the project.
- **Correct forward-only comparison**:
  - Finish: $\$120{,}000 - \$60{,}000 = \mathbf{+\$60{,}000}$.
  - Rebuild: $\$120{,}000 - \$140{,}000 = \mathbf{-\$20{,}000}$.
  - Abandon (pay SLA): $\mathbf{-\$45{,}000}$.
- **Result**: Naive abandonment destroys **\$105,000** relative to finishing (\$60,000 − (−\$45,000)). Past spend did not make finishing bad—only the *future* \$60,000 vs. \$120,000 matters.

### 11. Applicability across industries
- **Enterprise IT / ERP & R&D**: Classic progress-decision escalation traps; partial salvage often near zero.
- **Construction & Infrastructure**: Large sequential capital outlays, milestone penalties, and rework vs. termination decisions.
- **Consumer Subscriptions & Digital Media**: Prepaid usage (utilization) vs. renewal (progress), plus screening vs. sunk-cost pricing tests ([DE-12]).
- **Biotech / Pharma**: Stage-gated Phase I/II/III pipelines where historical burn is massive and only remaining trial cost vs. risk-adjusted NPV governs continuation.
- **Manufacturing & Aerospace**: Used-equipment resale values make *part* of past CapEx avoidable rather than 100% sunk.

### 12. Risks of misuse or double counting
- **Overlap with Sunk Cost Fallacy (WS1)**: WS4 treats the *accounting/economic boundary* (what is truly sunk vs. avoidable/recoverable/contractually owed); WS1 treats the *psychological tendency* to condition on truly sunk costs. Never score both as separate negative signals on the same project.
- **Overlap with Loss Aversion (WS1)**: Reverse sunk cost effects ([DE-13]) and reluctance to "realize" a write-off often reflect reference-point loss aversion rather than ignorance of sunk cost math.
- **Overlap with Switching Costs (WS2)**: Future vendor migration fees, retraining, and downtime are **avoidable future costs**—NOT sunk costs. Labeling real switching costs "sunk cost fallacy" is a major analytical error.
- **Overlap with Career/Reputational Risk (WS2)**: Per [DE-15], continuing can be reputationally rewarded; classify that as an agency/reputation incentive (WS2), not a cognitive arithmetic mistake.

---

## 3. Marginal decision analysis

### 1. Scientific definition
Marginal decision analysis evaluates whether altering an activity by **one additional unit (or smallest feasible discrete batch)** adds more to total benefit than to total cost. Formally, for profit function $\pi(Q) = R(Q) - C(Q)$, optimality for a smooth, interior, convex problem requires equating **marginal revenue** and **marginal cost**:
$$MR(Q^*) = \frac{dR}{dQ} = \frac{dC}{dQ} = MC(Q^*) \quad \text{with} \quad \frac{d^2\pi}{dQ^2} < 0$$
In real business operations with discrete orders, step-fixed costs, and capacity caps, the exact condition is **incremental analysis**: expand by batch $\Delta Q$ iff $\Delta R(\Delta Q) - \Delta C_{\text{total}}(\Delta Q) > 0$, where $\Delta C_{\text{total}}$ includes step-fixed jumps, congestion, cannibalization, and price-erosion effects on *existing* inframarginal units.

### 2. Primary academic sources with DOI or verified URL
- **Coase (1937)** [DE-19] `[METADATA-ONLY]` — *The Nature of the Firm*, *Economica*, 4(16), 386–405. DOI: `10.1111/j.1468-0335.1937.tb00002.x`. (Extends marginal balancing to internal vs. market transaction costs.)
- **Hall & Hitch (1939)** [DE-20] `[METADATA-ONLY]` — *Price Theory and Business Behaviour*, *Oxford Economic Papers*, os-2(1), 12–45. DOI: `10.1093/oxepap/os-2.1.12`. (Classic survey finding UK firms used full-cost/markup rules rather than explicit $MR = MC$ calculation.)
- **Blinder (1991)** [DE-21] `[ABSTRACT-ONLY]` — *Why Are Prices Sticky? Preliminary Results from an Interview Study*, *American Economic Review*, 81(2), 89–96; NBER Working Paper 3646. DOI: `10.3386/w3646`. (Interview study of first 72 of 200 projected price-setters documenting price rigidity and adjustment lags.)
- **Milgrom & Roberts (1990)** [DE-22] `[METADATA-ONLY]` — *The Economics of Modern Manufacturing: Technology, Strategy, and Organization*, *American Economic Review*, 80(3), 511–528. URL: `https://ideas.repec.org/a/aea/aecrev/v80y1990i3p511-28.html`. (Supermodularity/complementarities framework showing why piecewise marginal optimization fails under non-convexities.)

### 3. Empirical evidence and contradictory findings
- **Firms rarely compute continuous $MR = MC$ directly**: Starting with **Hall & Hitch (1939)** [DE-20], empirical business surveys consistently show firms rely on average/full-cost markups and heuristic rules rather than literal calculus-based marginal pricing. Later survey synthesis discussed via [DE-20]'s follow-on literature notes a reconciliation: firms often adjust markups according to demand elasticity even when framing decisions in cost-plus language.
- **Price stickiness and adjustment lags**: **Blinder (1991)** [DE-21] (first 72 firm interviews of a projected 200) found the **median firm changes prices annually**, with adjustments typically lagging **3–4 months** behind demand or cost shocks—inconsistent with frictionless continuous re-optimization on every marginal shift.
- **Non-convexities and system complementarities break local marginalism**: **Milgrom & Roberts (1990)** [DE-22] showed mathematically that when inputs are complements (e.g., flexible manufacturing, rapid setup, quality systems, lean inventory), changing *one* variable marginally can **reduce** performance; firms must shift a coherent *bundle* of choices simultaneously rather than climbing local gradients.
- **Institutional discrete choice vs. continuous margins**: While **Coase (1937)** [DE-19] framed firm boundaries at the margin ("equalizing the marginal cost of organizing internally vs. using the market"), modern transaction-cost scholarship emphasizes discrete governance shifts (make vs. buy, single vs. multi-plant) where smooth continuity does not hold.

### 4. Replication limitations and boundary conditions
- **Differentiability & divisibility**: Calculus $MR = MC$ fails whenever capacity arrives in lumpy blocks (a second shift, truck, warehouse, data-center cluster, or regulatory license).
- **Local vs. global optima**: Marginal tests detect local hill-climbing gains, not whether an entire business model sits on an inferior peak ([DE-22]).
- **Demand-side fairness and inframarginal erosion**: Lowering price to capture the marginal customer can trigger price-matching wars, fairness backlash, or repricing of *all* existing inframarginal customers.
- **Data availability**: In practice, historical accounting ledgers report *average* fully absorbed costs, masking true variable and step-fixed marginal costs unless explicitly separated.

### 5. Observable business indicators
- Rejecting profitable segmented incremental volume solely because its price sits below *average total cost* (which allocates fixed overhead).
- Approving expansion batches assuming constant historical unit cost near 90–100% utilization (ignoring overtime, scrap spikes, queue congestion, or step-fixed CapEx).
- Offering broad discounts to chase marginal volume without tracking cannibalization or renewal-price erosion across existing accounts.
- Running A/B tests on isolated complementary features without testing coordinated bundles ([DE-22]).

### 6. Alternative rational explanations (or when naive application fails)
- **Full-cost/average-cost pricing as a commitment/fairness norm**: Charging above short-run MC protects long-run fixed-cost recovery, signals quality, and avoids customer anger over perceived surge gouging (consistent with stickiness in [DE-20], [DE-21]).
- **Option value / congestion buffers**: Running deliberately below 100% utilization preserves surge responsiveness and prevents non-linear queuing collapse—true economic MC rises sharply near capacity.
- **Strategic bundling / loss leaders**: Pricing a marginal entry unit below standalone MC can be optimal when it locks in high-margin complements, consumables, or network effects.

### 7. Falsification conditions
A naive "price > marginal cost → take the deal" rule is falsified if:
1. Taking the batch pushes utilization past a step-fixed cost threshold (new equipment, shift, warehouse, or SLA tier) whose total cost exceeds the batch's gross contribution.
2. Offering the lower marginal price leaks to existing customers (cannibalization loss $> \text{incremental contribution}$).
3. The marginal batch consumes scarce capacity with higher-margin alternative demand (positive opportunity cost exceeds batch margin).
4. Input/product complementarities make incremental adjustment strictly inferior to coordinated discrete redesign ([DE-22]).

### 8. Practical decision rules
- **Discrete batch test (exact, replaces smooth $MR=MC$)**:
  $$\Delta \pi(\Delta Q) = \underbrace{P_{\text{new}} \cdot \Delta Q}_{\text{New Revenue}} - \underbrace{Q_{\text{old}} \cdot \Delta P_{\text{leakage}}}_{\text{Inframarginal Erosion}} - \underbrace{\left(C_{\text{var}}(\Delta Q) + \Delta C_{\text{step-fixed}} + C_{\text{congestion}} + OC(R_{\text{used}})\right)}_{\text{Full Incremental Cost}}$$
  Approve iff $\Delta \pi(\Delta Q) > 0$.
- **Minimum sustainable price floor** (for strictly segregated, non-cannibalizing, spare-capacity orders only):
  $$P_{\text{floor}} = \frac{C_{\text{var}}(\Delta Q) + \Delta C_{\text{step-fixed}} + C_{\text{congestion}} + OC(R_{\text{used}})}{\Delta Q}$$
- **Long-run sustainability check**: Average price across all tiers must still cover total fixed + capital costs ($\bar{P} \ge ATC$); short-run marginal pricing cannot substitute for long-run solvency.

### 9. Fictional positive example
**Harborview SaaS** (fictional B2B scheduling tool) serves **200 paying seats** at **\$100/seat/mo** (\$20,000/mo revenue). Fixed platform + team cost = **\$14,000/mo**; variable hosting + support = **\$20/seat/mo**.
- Current average total cost (ATC) = $\frac{\$14{,}000}{200} + \$20 = \mathbf{\$90/\text{seat/mo}}$.
- A verified, fenced-off university lab (zero commercial overlap, zero cannibalization, spare server headroom) requests **50 incremental seats** at **\$50/seat/mo** (\$2,500/mo revenue).
- **Naive ATC rejection**: Rejects because \$50 < \$90 ATC.
- **Marginal test**: $\Delta R = 50 \times \$50 = \$2{,}500$; $\Delta C_{\text{var}} = 50 \times \$20 = \$1{,}000$; $\Delta C_{\text{step}} = \$0$; leakage = \$0; $OC = \$0$.
- **$\Delta \pi = +\$1{,}500/\text{mo}$** (lifting total monthly profit from \$2,000 to \$3,500). **Decision**: Accept the fenced cohort (with contract clause preventing commercial resale).

### 10. Fictional counterexample
**Verve Specialty Roasters** (fictional café) sells **1,000 retail cups/day** at **\$4.00/cup** (variable beans/milk/cup = **\$1.20/cup**; current utilization = **98%** of its single commercial espresso machine). A nearby office offers a rush contract for **200 extra cups/day** at **\$3.00/cup** (\$600/day revenue).
- **Naive marginal view**: Compares \$3.00 price vs. \$1.20 variable cost → assumes $(3.00 - 1.20) \times 200 = \mathbf{+\$360/\text{day}}$ profit.
- **Full incremental cost check**:
  - Direct variable cost: $200 \times \$1.20 = \$240/\text{day}$.
  - Step-fixed second espresso machine (lease + maintenance): **\$180/day**.
  - Extra barista shift required for peak rush: **\$210/day**.
  - Queue congestion losing 30 full-price retail cups/day: $30 \times (\$4.00 - \$1.20) = \mathbf{\$84/\text{day}}$ lost contribution.
  - Total incremental cost = $\$240 + \$180 + \$210 + \$84 = \mathbf{\$714/\text{day}}$.
- **True $\Delta \pi = \$600 - \$714 = \mathbf{-\$114/\text{day}}$**. Naive marginalism turns a losing contract into a false win.

### 11. Applicability across industries
- **Airlines, Hotels, Cloud/SaaS**: Classic low short-run MC with high fixed costs; heavily dependent on strict price segmentation to prevent inframarginal leakage.
- **Manufacturing & Food Service**: High sensitivity to step-fixed shifts, overtime, and 85–95% utilization congestion knees.
- **Professional Services**: Step-fixed hiring (full-time FTEs vs. contractors) makes marginal project economics lumpy.
- **Retail & Distribution**: Basket-level complementarities often violate single-SKU marginal independence.

### 12. Risks of misuse or double counting
- **Overlap with Opportunity Cost (DE-1)**: If you count $OC(R_{\text{used}})$ inside full incremental cost *and* separately subtract the displaced project margin, you double-count the bottleneck constraint.
- **Overlap with Economic Value of Time Savings (WS3)**: Valuing marginal labor savings when workers cannot be downsized or redeployed to paying work overstates $\Delta \pi$.
- **Overlap with Switching Costs (WS2)**: One-time onboarding/migration costs amortized poorly across short-term marginal contracts misstate true batch profitability.
- **Long-run trap (Present Bias WS1)**: Repeatedly accepting below-ATC marginal deals trains buyers to expect lower reference prices (WS3) and erodes reinvestment capacity over time.

---

## 4. Expected value of information

### 1. Scientific definition
Expected Value of Information (VOI) quantifies the **maximum expected improvement in decision payoff (or reduction in expected opportunity loss)** achieved by resolving or reducing epistemic uncertainty *before* committing to an action $d \in \mathcal{D}$ ([DE-23], [DE-24]). With unknown state/parameters $\theta \sim p(\theta)$ and payoff $NB(d, \theta)$ (or loss $L(d,\theta) = -NB(d,\theta)$):
- **EVPI** (Expected Value of Perfect Information): upper bound on *any* study/signal:
  $$\text{EVPI} = \mathbb{E}_\theta\left[\max_d NB(d, \theta)\right] - \max_d \mathbb{E}_\theta\left[NB(d, \theta)\right]$$
- **EVPPI** (Partial Perfect Information): upper bound for resolving a specific subset $\phi \subset \theta$.
- **EVSI** (Expected Value of Sample Information): expected value of an *imperfect*, real-world study/pilot generating data $y$:
  $$\text{EVSI}(y) = \mathbb{E}_y\left[\max_d \mathbb{E}_{\theta|y}[NB(d, \theta)]\right] - \max_d \mathbb{E}_\theta[NB(d, \theta)]$$
- **ENBS** (Expected Net Benefit of Sampling): $\text{ENBS}(y) = \text{EVSI}(y) - C_{\text{study}}(y)$, where $C_{\text{study}}$ includes cash, time, and delay cost. **Key theorem**: If no conceivable signal outcome could switch the optimal action, $\text{EVPI} = \text{EVSI} = 0$.

### 2. Primary academic sources with DOI or verified URL
- **Howard (1966)** [DE-23] `[ABSTRACT-ONLY]` — *Information Value Theory*, *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22–26. DOI: `10.1109/TSSC.1966.300074`. (Foundational proof linking probability, decision consequences, and monetary value of information; notes non-additivity across uncertain factors.)
- **Jackson, Baio, Heath, Strong, Welton, & Wilson (2022)** [DE-24] `[VERIFIED-LIVE]` — *Value of Information Analysis in Models to Inform Health Policy*, *Annual Review of Statistics and Applications*, 9, 95–118. DOI: `10.1146/annurev-statistics-040120-010730`. (Comprehensive modern review of EVPI, EVPPI, EVSI, ENBS, and structural uncertainty.)
- **Fenwick, Steuten, Knies, et al. (2020)** [DE-25] `[ABSTRACT-ONLY]` — *Value of Information Analysis for Research Decisions—An Introduction: Report 1 of the ISPOR Value of Information Analysis Emerging Good Practices Task Force*, *Value in Health*, 23(2), 139–150. DOI: `10.1016/j.jval.2020.01.001`.
- **Rothery, Strong, Koffijberg, et al. (2020)** [DE-26] `[ABSTRACT-ONLY]` — *Value of Information Analytical Methods: Report 2 of the ISPOR Value of Information Analysis Emerging Good Practices Task Force*, *Value in Health*, 23(3), 277–286. DOI: `10.1016/j.jval.2020.01.004`.
- **Strong, Oakley, & Brennan (2014)** [DE-27] `[METADATA-ONLY]` — *Estimating multiparameter partial expected value of perfect information from a probabilistic sensitivity analysis sample: a nonparametric regression approach*, *Medical Decision Making*, 34(3), 311–326. DOI: `10.1177/0272989X13505910`.
- **Runge, Rushing, Lyons, & Rubenstein (2023)** [DE-28] `[ABSTRACT-ONLY]` — *A Simplified Method for Value of Information Using Constructed Scales*, *Decision Analysis*, 20(3), 220–230. DOI: `10.1287/deca.2023.0474`. (Constructed-scale CVOI for early-stage problems lacking full probabilistic models.)

### 3. Empirical evidence and contradictory findings
- **Extensive applied validation in high-stakes domains**: As documented in [DE-24] and [DE-25], VOI analysis is institutionalized in health technology assessment (e.g., ISPOR Task Force guidelines), structural engineering inspections, geosciences, and natural resource management ([DE-28]). For example, [DE-24] highlights the Reeves et al. surgical wound dressing case study (where population-level EVPPI ~ £2B far exceeded RCT cost, motivating a 394-patient pilot before assessing a 3,000-patient trial whose EVSI fell from ~£2B to ~£1.5B after pilot data arrived).
- **Non-additivity warning**: **Howard (1966)** [DE-23] demonstrated that even for *statistically independent* uncertain variables, the value of jointly resolving them can differ from the sum of resolving each separately—contradicting naive "rank-and-sum" spreadsheet sensitivity heuristics.
- **Structural uncertainty & model-dependence tension**: Both [DE-24] and [DE-26] emphasize a fundamental limitation: VOI calculations are *strictly conditional* on the chosen prior distribution $p(\theta)$ and model structure. When model structural uncertainty dominates (e.g., unknown market category or "unknown unknowns"), formal EVPI can severely misstate true research value.
- **Practical adoption friction**: As [DE-28] highlights, full Bayesian EVSI computation is often too demanding during early decision framing, motivating simplified relevance × magnitude decompositions (CVOI)—yet simplified proxies sacrifice exact monetary calibration.

### 4. Replication limitations and boundary conditions
- **Known action space assumption**: Standard VOI assumes the set of actions $\mathcal{D}$ and payoff functions remain *fixed* after new evidence arrives ([DE-24]); in fast-moving markets, new options emerge or delay causes opportunities to expire.
- **Requires calibrated priors**: Garbage-in priors produce false precision; overconfident priors artificially compress EVPI toward zero, while diffuse uniform priors inflate it.
- **Delay & leakage costs**: Information acquisition is rarely instantaneous; if waiting costs market share, cash burn, or competitive tipping, the *cost of delay* must be added to $C_{\text{study}}$.
- **Biased signals**: If the test suffers from hypothetical bias or unrepresentative respondents (e.g., non-paying free users in WS3), true diagnostic sensitivity drops and actual EVSI shrinks toward zero.

### 5. Observable business indicators
- Teams commissioning expensive market-research decks, surveys, or prototypes **without naming which decision changes** depending on the result.
- Confusing **entropy/curiosity reduction** (Shannon information: "interesting to know") with **decision consequence** (Howard information: "changes action and payoff") ([DE-23]).
- Skipping cheap, high-diagnostic tests (e.g., asking a real buyer with authority to sign or prepay) in favor of costly low-diagnostic proxies (e.g., vanity waitlist surveys).
- Scaling research budgets past the **maximum possible error cost** (e.g., spending \$50k researching a \$20k reversible bet).

### 6. Alternative rational explanations (or when naive application fails)
- **Organizational alignment / political legitimacy**: Sometimes a study's true function is not uncertainty resolution for the analyst, but building consensus across a buying committee or satisfying regulatory audit requirements (WS2).
- **Stakeholder signaling / trust**: Demonstrating rigorous due diligence can unlock financing or board approval even when the lead decision maker already leans strongly one way.
- **Discovery / option generation**: Exploratory qualitative research may invent a *new* superior option $d_{\text{new}} \notin \mathcal{D}$, violating standard VOI's fixed action-set assumption ([DE-24]).

### 7. Falsification conditions
A recommendation to "gather more information first" is falsified on VOI grounds if:
1. One option strictly dominates all others across every plausible state of nature ($\text{EVPI} = 0$).
2. The cost of the proposed test (cash + time + delay loss) exceeds **EVPI** (necessary condition fails: $C_{\text{study}} > \text{EVPI} \ge \text{EVSI}$).
3. Under every plausible outcome of the *imperfect* test, the posterior-optimal action stays unchanged ($\text{EVSI} = 0$).
4. The proposed test measures a non-binding population or non-paying proxy whose likelihood ratio $P(y|\theta_1)/P(y|\theta_2) \approx 1$.

### 8. Practical decision rules
- **Two-stage gate**:
  1. **Necessary test**: Compute upper bound $\text{EVPI}$. If $C_{\text{study}} \ge \text{EVPI}$, **do not run the study**; act on current prior or reframe the decision.
  2. **Sufficient test**: For a concrete test design $y$ with sensitivity/specificity $P(y|\theta)$, compute $\text{EVSI}(y)$ and $\text{ENBS}(y) = \text{EVSI}(y) - (C_{\text{cash}} + C_{\text{time}} + C_{\text{delay}})$. Run $y$ iff $\text{ENBS}(y) > 0$.
- **Prioritize high-EVPPI parameters first**: Target the *single* uncertain assumption most likely to flip the action (e.g., whether a buyer with authority accepts the price) rather than refining already-robust inputs.
- **Early-stage framing**: When reliable probabilities do not exist, apply the qualitative CVOI decomposition from [DE-28] (*relevance of uncertainty to decision* × *magnitude of uncertainty*) to rank tests before building heavy Monte Carlo models.

### 9. Fictional positive example
**Solis AgTech** (fictional soil-sensor vendor) faces a binary regional launch decision:
- States: High demand ($p = 0.40$), Low demand ($p = 0.60$).
- **Launch**: +\$200,000 (High), −\$100,000 (Low) → $\text{EV} = 0.4(200{,}000) + 0.6(-100{,}000) = \mathbf{+\$20{,}000}$.
- **Don't launch**: \$0 in both states → $\text{EV} = \$0$.
- Best prior action = Launch (+\$20,000).
- **EVPI**: $E[\text{PI}] = 0.4(200{,}000) + 0.6(0) = \$80{,}000 \implies \text{EVPI} = \$80{,}000 - \$20{,}000 = \mathbf{\$60{,}000}$.
- **Proposed paid 10-farm pilot**: Total cost $C_{\text{study}} = \mathbf{\$15{,}000}$; diagnostic accuracy $P(\text{Pos}|\text{High}) = 0.80$, $P(\text{Neg}|\text{Low}) = 0.80$.
  - $P(\text{Pos}) = 0.4(0.8) + 0.6(0.2) = 0.44$. Posterior: $P(\text{High}|\text{Pos}) = \frac{0.32}{0.44} = \frac{8}{11}$. Expected launch payoff given Pos = $\frac{8}{11}(200{,}000) + \frac{3}{11}(-100{,}000) = \frac{1{,}300{,}000}{11} \approx +\$118{,}182 \to \text{Launch}$.
  - $P(\text{Neg}) = 0.4(0.2) + 0.6(0.8) = 0.56$. Posterior: $P(\text{High}|\text{Neg}) = \frac{0.08}{0.56} = \frac{1}{7}$. Expected launch payoff given Neg = $\frac{1}{7}(200{,}000) + \frac{6}{7}(-100{,}000) = -\frac{400{,}000}{7} \approx -\$57{,}143 \to \text{Don't launch (\$0)}$.
  - $E[\text{with pilot}] = 0.44 \times \frac{1{,}300{,}000}{11} + 0.56 \times 0 = \mathbf{\$52{,}000}$.
  - $\text{EVSI} = \$52{,}000 - \$20{,}000 = \mathbf{\$32{,}000}$.
  - $\text{ENBS} = \$32{,}000 - \$15{,}000 = \mathbf{+\$17{,}000}$.
- **Decision**: **Run the \$15,000 pilot**; it generates **+\$17,000** net expected economic value.

### 10. Fictional counterexample
**Marigold Apparel** (fictional retailer) considers paying **\$25,000** for a consumer focus-group study before picking between two seasonal palettes under Trend A ($p = 0.80$) vs. Trend B ($p = 0.20$):
- **Palette X (classic)**: +\$100,000 (Trend A), +\$40,000 (Trend B) → EV = **+\$88,000**.
- **Palette Y (bold)**: +\$70,000 (Trend A), +\$30,000 (Trend B) → EV = **+\$62,000**.
- Palette X **strictly dominates** Palette Y in *both* states.
- $E[\text{PI}] = 0.8(100{,}000) + 0.2(40{,}000) = \$88{,}000 \implies \text{EVPI} = \$88{,}000 - \$88{,}000 = \mathbf{\$0}$.
- **Result**: $\text{ENBS} = \$0 - \$25{,}000 = \mathbf{-\$25{,}000}$. Even a 100%-accurate free oracle cannot improve this choice.

### 11. Applicability across industries
- **Pharma / MedTech / Health Policy**: Gold-standard application for sizing clinical trials and coverage-with-evidence policies ([DE-24], [DE-25], [DE-26]).
- **B2B SaaS & Marketplaces**: Sizing A/B tests, pricing pilots, and enterprise proof-of-concepts against engineering/delay costs.
- **Oil, Gas, Mining & Energy**: Value of seismic surveys, test wells, and geotechnical sampling prior to irreversible extraction CapEx.
- **Retail & CPG**: Pre-launch demand tests before committing to factory minimums (MOQs).

### 12. Risks of misuse or double counting
- **Overlap with Ambiguity Aversion (WS1)**: Paying for low-value studies simply to reduce subjective discomfort—when $\text{EVSI} < C_{\text{study}}$—is ambiguity aversion disguised as "rigor."
- **Overlap with Present Bias (WS1)**: Under-weighting *delay costs* (lost cash flow today while researching) artificially inflates ENBS.
- **Overlap with Revealed vs. Stated Preferences (WS3)**: Plugging stated survey accuracy into $P(y|\theta)$ massively overestimates EVSI when real-world hypothetical bias is high.
- **Double-counting with Real Options (DE-5)**: Waiting-for-information value in a decision tree *is* the real option to defer; do not add a separate "option value bonus" on top of EVSI!

---

## 5. Real options

### 1. Scientific definition
A **real option** is the right—**without the obligation**—to take a specific future business action (defer, stage/compound, expand, contract, switch inputs/outputs, or abandon) on a real, non-financial asset at a predetermined or bounded exercise cost as uncertainty resolves over time ([DE-29], [DE-30], [DE-31]). Because payoffs are asymmetric (capture upside, truncate downside), **expanded NPV** equals:
$$\text{NPV}_{\text{expanded}} = \text{NPV}_{\text{static}} + \text{Option Value (Flexibility)}$$
Under high uncertainty ($\sigma$) and irreversibility ($I$), standard "invest if $\text{NPV}_{\text{static}} > 0$" is suboptimal because investing *kills* the option to wait; the optimal trigger satisfies $V^* = \frac{\beta_1}{\beta_1 - 1} I > I$ (where $\beta_1 > 1$ decreases as uncertainty rises, raising the required hurdle ratio) ([DE-29], [DE-30]).

### 2. Primary academic sources with DOI or verified URL
- **McDonald & Siegel (1986)** [DE-29] `[METADATA-ONLY]` — *The Value of Waiting to Invest*, *Quarterly Journal of Economics*, 101(4), 707–727. DOI: `10.2307/1884175`. (Foundational continuous-time optimal investment timing model.)
- **Dixit & Pindyck (1994)** [DE-30] `[METADATA-ONLY]` — *Investment under Uncertainty*, Princeton University Press (ISBN 978-0-691-03410-2). URL: `https://ideas.repec.org/a/eee/jrpoli/v22y1996i3p218-218.html`. (Canonical synthesis of irreversible investment under uncertainty.)
- **Trigeorgis & Reuer (2017)** [DE-31] `[METADATA-ONLY]` — *Real options theory in strategic management*, *Strategic Management Journal*, 38(1), 42–63. DOI: `10.1002/smj.2593`. (Major review integrating real options valuation, reasoning, and strategy.)
- **Adner & Levinthal (2004)** [DE-32] `[METADATA-ONLY]` — *What Is Not a Real Option: Considering Boundaries for the Application of Real Options to Business Strategy*, *Academy of Management Review*, 29(1), 74–85. Open PDF URL: `https://faculty.wharton.upenn.edu/wp-content/uploads/2012/05/AMR-Real-Options.pdf`. (Influential boundary critique; note separate published reply has DOI `10.5465/amr.2004.11851738`.)
- **Kulatilaka & Perotti (1998)** [DE-33] `[METADATA-ONLY]` — *Strategic Growth Options*, *Management Science*, 44(8), 1021–1031. DOI: `10.1287/mnsc.44.8.1021`. (Game-theoretic critique showing strategic preemption can make *early commitment* superior to waiting.)
- **Bloom, Bond, & Van Reenen (2007)** [DE-34] `[METADATA-ONLY]` — *Uncertainty and Investment Dynamics*, *Review of Economic Studies*, 74(2), 391–415. DOI: `10.1111/j.1467-937X.2007.00426.x`. (Empirical firm-panel evidence that higher uncertainty makes firms respond more cautiously to demand shocks.)

### 3. Empirical evidence and contradictory findings
- **Macro/firm-level wait-and-see support**: **Bloom, Bond, & Van Reenen (2007)** [DE-34] documented empirically that firms respond **more cautiously** to positive demand shocks when uncertainty is elevated—directly matching real-options "zone of inaction" / hysteresis predictions.
- **Boundary critique — mislabeling open-ended search as real options**: **Adner & Levinthal (2004)** [DE-32] argued that many strategic initiatives lack the strict structural requirements of financial options (defined exercise price, exogenous uncertainty resolution, and enforceable abandonment triggers). Treating vague, path-dependent exploration as a "real option" risks justifying undisciplined escalation instead of crisp option exercise/abandonment.
- **Strategic competition contradiction (commitment vs. waiting)**: Standard single-firm models ([DE-29], [DE-30]) imply higher uncertainty *always* increases the value of waiting. **Kulatilaka & Perotti (1998)** [DE-33] overturned that universal prediction in oligopolistic/strategic settings: when early irreversible investment deters rivals or captures exclusive growth options, **higher uncertainty can actually favor *early commitment* over waiting**.
- **Spanning and organizational-execution failures**: Real options *pricing* relies on market spanning (replicating portfolios) rarely met by unique startup/R&D projects; behavioral/organizational studies highlighted in [DE-31] note managers frequently **fail to abandon** out-of-the-money options due to agency issues and sunk-cost psychology, destroying option asymmetry.

### 4. Replication limitations and boundary conditions
- **Required four conditions**: Genuine real-option value requires (a) **uncertainty that resolves with time**, (b) **partial/full irreversibility** of the full investment, (c) **flexibility to defer or abandon** without losing the entire opportunity, and (d) **pre-specified exercise/abandonment governance** ([DE-30], [DE-32]).
- **Endogenous vs. exogenous uncertainty**: Option value is cleanly realized when uncertainty resolves exogenously or via staged learning; if the firm learns *only* by committing full capital (time-to-build / endogenous learning), simple Black-Scholes analogies break down.
- **No free lunch on maintenance cost**: Holding an option alive often burns carrying cost (retainers, R&D burn, license renewals, lost cash flows during waiting) that must be subtracted from option value.

### 5. Observable business indicators
- Staged financing/contracts with explicit go/no-go gates, pilot buyout clauses, lease extension options, or dual-source standby agreements.
- Explicit comparison between *commit-full-now* vs. *small-tranche-now-plus-exercise-window*.
- Clear **abandonment triggers** (dates, metrics, owner who does *not* suffer career penalty for killing an out-of-the-money option).
- Absence of immediate winner-take-all preemption risk that would expire the option if deferred.

### 6. Alternative rational explanations (or when naive application fails)
- **Preemption / first-mover commitment**: In network-effects, exclusive-license, or capacity-preemption markets ([DE-33]), waiting forfeits the underlying opportunity entirely.
- **Cash-flow leakage during waiting**: If deferring for 12 months permanently forfeits 12 months of high-margin cash flows ("dividend yield" in option terms), waiting can become value-destructive even under high volatility.
- **Option-labeling excuse for indecision**: Managers routinely invoke "keeping our options open" to justify pet projects that have no expiration date, no bounded strike price, and zero willingness to kill ([DE-32]).

### 7. Falsification conditions
A "real options" justification for investing in a **negative static-NPV** pilot or holding a **positive static-NPV** project back is falsified if:
1. The commitment is already **fully reversible** at near-zero cost (no irreversibility → no option premium for waiting).
2. Uncertainty will **not meaningfully resolve** during the deferral window (e.g., waiting leaves the posterior unchanged).
3. Competitors can preempt or the underlying franchise expires during the wait window ([DE-33]).
4. Governance lacks an enforceable abandonment mechanism—if the firm cannot actually walk away in the bad state, downside is *not* truncated, so there is **no option** ([DE-32]).

### 8. Practical decision rules
- **Two-state discrete option check** (transparent alternative to Black-Scholes when spanning fails):
  1. Compute static commit-now NPV: $\text{NPV}_{\text{now}} = \frac{p V_{\text{high}} + (1-p) V_{\text{low}}}{1+r} - I$.
  2. Compute wait/stage NPV (assuming abandonment in bad state and $C_{\text{hold}}$ carrying cost/lost flow):
     $$\text{NPV}_{\text{wait}} = \frac{p \max(V_{\text{high}} - I_{\text{later}},\, 0) + (1-p)\max(V_{\text{low}} - I_{\text{later}},\, 0)}{1+r} - C_{\text{hold}}$$
  3. **Option Value of Waiting** $= \text{NPV}_{\text{wait}} - \text{NPV}_{\text{now}}$. Wait iff $\text{Option Value} > 0$ AND preemption loss $< \text{Option Value}$.
- **Minimum governance test (Adner & Levinthal gate [DE-32])**: Reject the label "real option" unless the memo specifies in writing: (1) *exact strike cost*, (2) *exercise window / expiry date*, (3) *observable trigger metric*, and (4) *designated abandonment authority*.

### 9. Fictional positive example
**Kestrel Cold Chain** (fictional refrigerated logistics firm) considers building an irreversible automated depot today for $I = \mathbf{\$1{,}000{,}000}$ at discount rate $r = \mathbf{10\%}$. Next year ($t=1$), regional demand resolves to Good ($p = 0.50$, PV at $t=1 = \$1{,}800{,}000$) or Bad ($p = 0.50$, PV at $t=1 = \$600{,}000$). No rival can preempt the land option, and $C_{\text{hold}} = \$0$ for 1 year.
- **Static NPV (commit today)**:
  $$\text{NPV}_{\text{now}} = \frac{0.5(1{,}800{,}000) + 0.5(600{,}000)}{1.10} - 1{,}000{,}000 = \$1{,}090{,}909 - \$1{,}000{,}000 = \mathbf{+\$90{,}909}$$
  *(Naive static NPV approves investing immediately!)*
- **Wait 1 year (exercise only if Good)**:
  $$\text{NPV}_{\text{wait}} = \frac{0.5(1{,}800{,}000 - 1{,}000{,}000) + 0.5(0)}{1.10} = \frac{\$400{,}000}{1.10} = \mathbf{+\$363{,}636}$$
- **Option value of waiting** $= \$363{,}636 - \$90{,}909 = \mathbf{+\$272{,}727}$. **Decision**: Defer 1 year.

### 10. Fictional counterexample
**Boreal Telecom** (fictional regional ISP) faces the **exact same numbers** as Kestrel ($I = \$1{,}000{,}000$, $r = 10\%$, $\text{NPV}_{\text{now}} = +\$90{,}909$), *except* a single exclusive municipal fiber franchise is awarded on a first-commit basis. If Boreal waits 1 year, a rival locks in the franchise and Boreal's $t=1$ payoff drops to **\$0** in both states (option expires worthless).
- **Naive real-options error**: "Uncertainty is high—wait 1 year!"
- **True comparison**: $\text{NPV}_{\text{now}} = \mathbf{+\$90{,}909}$ vs. $\text{NPV}_{\text{wait (preempted)}} = \mathbf{\$0}$. Waiting destroys **\$90,909** (strategic commitment dominates flexibility, per [DE-33]).

### 11. Applicability across industries
- **Biotech / Pharma**: Multi-stage clinical trials (classic compound options with clear regulatory expiry/gates).
- **Energy, Mining & Real Estate**: Deferred drilling/development, peaking plants, land banking, modular phasing.
- **B2B SaaS / Enterprise AI**: Staged pilot-to-enterprise rollouts, multi-cloud portability, modular API integration.
- **Manufacturing**: Flexible multi-purpose plants vs. single-product dedicated lines.

### 12. Risks of misuse or double counting
- **Overlap with EVOI (DE-4)**: Option-to-wait value under Bayesian updating mathematically *embeds* the value of information arriving during the wait window. **Never add EVSI + option-to-wait value together** on the same uncertainty.
- **Overlap with Reversibility (DE-6)**: Irreversibility creates the option premium for *waiting*; reversibility eliminates the penalty for *acting now*. Avoid crediting the same flexible contract twice.
- **Overlap with Sunk Cost Fallacy (WS1)**: Calling a failing project a "live call option" without pre-set kill criteria masks escalation of commitment.
- **Overlap with Ambiguity Aversion (WS1)**: Indecision from discomfort with unknown probabilities can masquerade as "preserving option value."

---

## 6. Reversibility

### 1. Scientific definition
**Reversibility** measures the fraction of a decision's economic, operational, contractual, legal, and reputational commitments that **can be recovered or undone** after initial execution within a specified time horizon $T$. Equivalently, **irreversibility cost** is the net non-recoverable loss incurred upon reverting to the prior state:
$$\text{Irreversibility}(a, T) = C_{\text{commit}}(a) - S_{\text{net}}(a, T) + C_{\text{unwind}}(a, T) + C_{\text{damage}}(a, T)$$
where $S_{\text{net}}$ is salvage/refund received, $C_{\text{unwind}}$ covers termination fees, severance, and rollback labor, and $C_{\text{damage}}$ captures permanent customer, brand, safety, or regulatory harm. The **Degree of Reversibility** lies on a continuous spectrum $\rho = 1 - \frac{\text{Irreversibility}}{\text{Total Exposure}} \in [0, 1]$, rather than a naive binary split. In the economics of irreversible investment, **Arrow & Fisher (1974)** [DE-35], **Bernanke (1983)** [DE-36], and **Pindyck (1991)** [DE-37] establish that irreversibility interacts asymmetrically with uncertainty: only *downside* bad news matters for irreversible choices (**the Bad News Principle**, [DE-36]).

### 2. Primary academic sources with DOI or verified URL
- **Arrow & Fisher (1974)** [DE-35] `[ABSTRACT-ONLY]` — *Environmental Preservation, Uncertainty, and Irreversibility*, *Quarterly Journal of Economics*, 88(2), 312–319. DOI: `10.2307/1883074`. (Foundational quasi-option value under irreversibility and learning.)
- **Bernanke (1983)** [DE-36] `[METADATA-ONLY]` — *Irreversibility, Uncertainty, and Cyclical Investment*, *Quarterly Journal of Economics*, 98(1), 85–106. DOI: `10.2307/1885568`. (Establishes the "Bad News Principle" for irreversible commitments.)
- **Pindyck (1991)** [DE-37] `[ABSTRACT-ONLY]` — *Irreversibility, Uncertainty, and Investment*, *Journal of Economic Literature*, 29(3), 1110–1148; NBER Working Paper 3307. DOI: `10.3386/w3307`. (Open PDF: `https://web.mit.edu/rpindyck/www/Papers/IrreverUncertInvestmentJEL1991.pdf`. Synthesizes why irreversibility invalidates naive NPV rules.)
- **Ramey & Shapiro (2001)** [DE-38] `[ABSTRACT-ONLY]` — *Displaced Capital: A Study of Aerospace Plant Closings*, *Journal of Political Economy*, 109(5), 958–992. DOI: `10.1086/322828`. (Direct empirical measurement of physical capital irreversibility and resale discounts.)
- **Ghemawat & del Sol (1998)** [DE-39] `[METADATA-ONLY]` — *Commitment versus Flexibility?*, *California Management Review*, 40(4), 26–42. DOI: [10.2307/41165963](https://doi.org/10.2307/41165963). (Distinguishes **firm specificity** vs. **usage specificity** of resources; DOI verified live via Crossref audit.)
- **Bezos (2016; 2015 Letter to Shareholders)** [DE-55] `[METADATA-ONLY]` — Amazon *2015 Letter to Shareholders* (published April 2016). **Practitioner heuristic, NOT peer-reviewed academic evidence** — origin of the widely cited "Type 1 (one-way door) vs. Type 2 (two-way door)" managerial taxonomy.

### 3. Empirical evidence and contradictory findings
- **Severe real-world physical irreversibility**: **Ramey & Shapiro (2001)** [DE-38] studied equipment-level liquidation from aerospace plant closings in the 1990s and found three stark facts: (1) even net of age-related depreciation, **used equipment sold at substantial discounts** relative to replacement cost; (2) the more specialized the asset, the larger the discount (selling to industry outsiders brought even lower prices); and (3) **liquidation itself took several years**. Real-world asset reversibility is far slower and costlier than textbook assumptions.
- **Asset specificity duality**: **Ghemawat & del Sol (1998)** [DE-39] clarified that irreversibility is not one dimension—a resource can be *firm-specific* (hard to sell externally) yet *usage-flexible* (redeployable across internal units), or vice versa (e.g., standard ERP skill transferable across firms but locked to one function). Treating all investments as uniformly irreversible exaggerates commitment risk.
- **Uncertainty-driven investment drag**: **Bernanke (1983)** [DE-36] and **Pindyck (1991)** [DE-37] show analytically that when reversal is costly, uncertainty reduces current investment even under risk neutrality—because avoiding a bad irreversible outcome holds real economic value.
- **Practitioner heuristic vs. hidden tail harm**: While **Bezos's Type 1/Type 2 heuristic** [DE-55] warns against applying heavy Type 1 approval bureaucracy to fast Type 2 experiments, no peer-reviewed empirical RCT directly validates the binary door metaphor; in practice, teams systematically *misclassify* technically reversible software deployments as "two-way doors" while ignoring *irreversible* data loss, regulatory breaches, or customer trust damage.

### 4. Replication limitations and boundary conditions
- **Technical vs. total reversibility**: Code feature flags, cancelable SaaS plans, and rented office space capture *contractual/technical* reversibility only—they miss *reputational, clinical, safety, legal, and customer-trust* irreversibility.
- **Macro/cycle dependence**: Asset resale discounts deepen sharply in industry downturns ("fire-sale" illiquidity), making reversibility **state-dependent**—lowest precisely when you most want to reverse.
- **Empirical gap on organizational/digital reversibility**: Direct empirical estimates comparable to [DE-38] for software architectures, brand pivots, and AI workflow deployments remain scarce.

### 5. Observable business indicators
- Termination/break clauses, monthly vs. multi-year lock-ins, pilot buyout caps, deposit refundability.
- Secondary-market depth and liquidation lead time for specialized equipment ([DE-38]).
- Internal redeployability across business units ([DE-39]).
- Presence of *irreversible externalities* (PHI/PII leaks, billing errors, safety hazards, regulatory filings, public pricing anchors, irreversible brand shifts).
- Governance process mismatch: heavy multi-committee sign-offs stalling low-exposure reversible tests, OR casual "ship it" rollouts hitting irreversible compliance/trust exposure.

### 6. Alternative rational explanations (or when naive application fails)
- **Credible commitment value**: Deliberately walking through a one-way door (e.g., long-term supplier off-take, dedicated plant, open-source license, service-level guarantee) lowers partner holdup fear and unlocks better terms or deters rival entry ([DE-33], [DE-39]).
- **Cost premium of reversibility**: Flexible month-to-month contracts, generalist tools, and modular engineering often cost 20–50% more per unit or deliver lower peak efficiency than committed equivalents. Buying unnecessary reversibility on low-uncertainty, repeatable operations wastes margin.

### 7. Falsification conditions
A "this is safely reversible (two-way door)" classification is falsified if:
1. Unwinding triggers regulatory reporting, statutory liability, patient/customer harm, or irreversible public/brand damage.
2. Expected secondary-market discount + liquidation delay under the *bad* demand state exceeds the stated capped loss ([DE-38]).
3. Exit penalties, notice periods, severance, or data-migration unwind hours leave substantial unrecoverable cash outflow.
4. Once launched, switching customers back incurs unacceptable relationship/churn loss.

### 8. Practical decision rules
- **Full-spectrum irreversibility audit (never binary!)**: Score *every* proposed commitment across **5 separate unwind vectors** (worst-case bad state, horizon $T$):
  $$\text{Total Unwind Loss} = L_{\text{contract/capex}} + L_{\text{liquidation/delay}} + L_{\text{operational rollback}} + L_{\text{legal/regulatory}} + L_{\text{reputation/churn}}$$
- **Proportional governance rule**: Match validation rigor and approval speed to **Total Unwind Loss** (relative to cash runway / risk budget), *not* to upfront invoice size alone (a \$0 software update with \$200k regulatory exposure is a one-way door).
- **Cheap reversibility engineering**: Before committing to an irreversible asset, check whether a time-boxed reversible substitute (lease, concierge manual service, shadow mode, feature flag with non-destructive logs, capped pilot cohort) converts the decision to a low-loss experiment.

### 9. Fictional positive example
**Dune Cloud Analytics** (fictional B2B SaaS) tests demand for a specialized automated compliance reporting module.
- **Option 1 (irreversible build)**: Hire 3 dedicated specialists (annualized + severance exposure) + 2-year third-party certification/platform lease = **\$420,000** non-recoverable exposure over Year 1; 6 months to market.
- **Option 2 (reversible concierge pilot)**: Rent a month-to-month API vendor (\$2,000/mo × 2 mo = \$4,000) + manual QA review on synthetic/redacted demo data (80 contract hours × \$175/hr = \$14,000); \$0 exit fee, zero customer-facing billing/regulatory exposure = **\$18,000** capped unwind loss over 60 days.
- **Decision**: Execute Option 2 first, capping maximum downside at **\$18,000** (saving **\$402,000** worst-case irreversible exposure) until paying buyers validate ≥ \$200,000/yr ARR demand.

### 10. Fictional counterexample
**Riverbend Medical Devices** (fictional clinic software vendor) deploys a "reversible" billing-engine update to **150 paying clinics** with a one-click code rollback toggle (**\$0 technical rollback cost**). The team labels it a "two-way door" and skips staging validation.
- **Day 4 outcome**: A tax-code rounding bug mis-bills **400 patient insurance claims**. Rolling back code takes 10 minutes (\$0), **but cannot reverse real-world damage**:
  - Audit, legal, and claims-reprocessing labor: **\$85,000** avoidable cash outflow.
  - Permanent churn of 18 clinics (\$10,000/yr ARR × 2-year horizon = \$180,000 lost revenue; at 60% gross margin = **\$108,000** lost gross profit).
- **True unwind loss**: $\$0 + \$85{,}000 + \$108{,}000 = \mathbf{\$193{,}000}$. Technical rollback ≠ economic reversibility!

### 11. Applicability across industries
- **Heavy Manufacturing, Aerospace & Energy**: Physical asset specificity and multi-year liquidation delays dominate ([DE-38]).
- **Healthcare, FinTech & Regulated Infrastructure**: Legal/patient-safety/compliance externalities turn tiny technical changes into irreversible events.
- **B2B SaaS & Consumer Digital**: High technical reversibility on UI/internal experiments, *low* reversibility on pricing anchors, public outages, and data/trust breaches.
- **Hospitality & Retail**: Long commercial leases vs. pop-up/short-term kiosk trials.

### 12. Risks of misuse or double counting
- **Overlap with Switching Costs (WS2)**: Switching costs are the *unwind costs* borne by a buyer or firm when changing vendors/platforms; avoid counting "high switching cost" and "low reversibility" as two independent penalties for the same lock-in clause.
- **Overlap with Real Options (DE-5)**: Irreversibility *creates* option value of waiting; count it once inside the option structure rather than double-deducting it from static NPV *and* adding a waiting penalty.
- **Overlap with Sunk vs. Avoidable Costs (DE-2)**: Reversibility is *ex-ante* (before committing); sunk vs. avoidable is *ex-post* (after committing).
- **Overlap with Loss Aversion (WS1)**: Calling a reversible decision "risky/irreversible" to avoid modest bounded downside reflects loss aversion, not genuine economic lock-in.

---

## 7. Regret minimization

### 1. Scientific definition
Regret minimization spans two distinct scientific traditions that must **not** be conflated:
1. **Normative / Statistical Decision Theory — Minimax Regret (Savage / Wald / Manski)**: Given actions $a \in \mathcal{A}$ and unknown states $s \in \mathcal{S}$ *without* credible prior probabilities (Knightian uncertainty), **ex-post regret** is the opportunity loss relative to the best action *in hindsight* for that state:
   $$R(a, s) = \max_{a' \in \mathcal{A}} \pi(a', s) - \pi(a, s) \ge 0$$
   The **minimax regret** rule chooses the action minimizing worst-case regret across all plausible states:
   $$a^*_{\text{MR}} = \arg\min_{a \in \mathcal{A}} \max_{s \in \mathcal{S}} R(a, s)$$
   Unlike *maximin* (which maximizes worst absolute payoff and can be overly pessimistic), minimax regret benchmarks shortfall against what was actually achievable in each state ([DE-42], [DE-43]).
2. **Behavioral / Psychological — Regret Theory & Anticipated Regret**: Descriptive theory ([DE-40]) modeling utility directly as sensitive to counterfactual comparisons ("what I would have received had I chosen differently"), plus meta-analytic evidence on how **anticipated action vs. inaction regret** shifts choices ([DE-41]).

### 2. Primary academic sources with DOI or verified URL
- **Loomes & Sugden (1982)** [DE-40] `[METADATA-ONLY]` — *Regret Theory: An Alternative Theory of Rational Choice Under Uncertainty*, *The Economic Journal*, 92(368), 805–824. DOI: `10.2307/2232669`. (Foundational economic regret theory; builds on Savage 1951 minimax regret concept.)
- **Brewer, DeFrank, & Gilkey (2016)** [DE-41] `[ABSTRACT-ONLY]` — *Anticipated regret and health behavior: A meta-analysis*, *Health Psychology*, 35(11), 1264–1275. DOI: `10.1037/hea0000294`. (Random-effects meta-analysis of 81 studies, $n = 45,618$.)
- **Manski (2004)** [DE-42] `[METADATA-ONLY]` — *Statistical Treatment Rules for Heterogeneous Populations*, *Econometrica*, 72(4), 1221–1246. DOI: `10.1111/j.1468-0262.2004.00530.x`. (Modern revival of minimax-regret statistical treatment choice from trial data.)
- **Manski (2019)** [DE-43] `[ABSTRACT-ONLY]` — *Treatment Choice With Trial Data: Statistical Decision Theory* [subtitle omitted; landing page verified via DOI], *The American Statistician*, 73(sup1), 296–304. DOI: `10.1080/00031305.2018.1513377`. (Contrasts minimax-regret empirical success rules against conventional $p$-value hypothesis testing.)

### 3. Empirical evidence and contradictory findings
- **Substantial behavioral effects & action/inaction asymmetry**: **Brewer, DeFrank, & Gilkey (2016)** [DE-41] (81 studies, $n = 45,618$) found anticipated regret strongly associated with behavioral **intentions ($r_+ = 0.50, p < 0.001$)** and actual **behavior ($r_+ = 0.29, p < 0.001$)**—stronger than other anticipated negative emotions and risk appraisals. Crucially, **action regret** predicted *weaker* intentions/behavior (and shrank for less severe/distal hazards), whereas **inaction regret** predicted *stronger* intentions/behavior and remained stable across severity/distance.
- **Minimax regret outperforms rigid hypothesis testing in finite samples**: As summarized in **Manski (2019)** [DE-43] (citing Manski & Tetenov 2016), under binary-outcome two-arm trials, the minimax-regret-optimal **Empirical Success (ES)** rule achieves $\epsilon$-optimality with dramatically smaller samples than conventional hypothesis tests: e.g., **2 observations/arm** at $\epsilon = 0.10$ (vs. 33 for a 5% one-sided $z$-test) and **145 observations/arm** at $\epsilon = 0.01$ (vs. 3,488 for a 5% $z$-test).
- **Normative axiom violation (IIA) & state-space fragility**: Minimax regret notoriously **violates Independence of Irrelevant Alternatives (IIA)**—adding a new action that you would *never* choose overall can raise the column maximum in one extreme state and flip the winning choice between two existing options (see Counterexample below).
- **Domain gap for business strategy**: While formal minimax regret is mature in econometrics/clinical trials ([DE-42], [DE-43]) and psychological regret is meta-analyzed in health ([DE-41]), empirical RCTs validating "regret minimization frameworks" for **corporate/startup capital allocation** remain virtually nonexistent.

### 4. Replication limitations and boundary conditions
- **Probabilities truly absent vs. lazily skipped**: Minimax regret is defensible under genuine Knightian uncertainty or partial identification ([DE-42], [DE-43]); using it when credible empirical base rates *do* exist lets ultra-rare extreme states dominate and wastes expected value.
- **Sensitivity to arbitrary state bounds**: Expanding the modeled state space to include far-fetched catastrophe states immediately blows up maximum regret and biases choice toward hedging.
- **Health-to-business transfer caution**: Effect sizes in [DE-41] ($r_+ = 0.29\text{–}0.50$) come from personal health behaviors (vaccines, screening), *not* B2B corporate committees or founders' equity bets.
- **Emotional distortion**: In organizational life, "anticipated regret" often tracks *personal blame* (commission errors look worse to boards than omission errors) rather than objective economic payoff shortfall.

### 5. Observable business indicators
- Explicit payoff matrices across discrete macro/regulatory/demand scenarios where no historical frequency distribution exists.
- Diversification/hedging investments (dual sourcing, modular standards, multi-region backups) sized to cap worst-case shortfall relative to the ex-post optimal choice.
- Executive rhetoric evoking personal counterfactuals ("I don't want to regret missing this when I'm 80" = *inaction regret*; "nobody gets fired for buying IBM" = *action regret*).
- Pilot/test sample sizes calibrated for tolerable *maximum regret* ($\epsilon$-optimality) rather than arbitrary $p < 0.05$ statistical significance ([DE-43]).

### 6. Alternative rational explanations (or when naive application fails)
- **Expected utility / Bayesian maximization**: Whenever defensible probabilities exist, maximizing expected payoff (or risk-adjusted expected utility) dominates minimax regret and avoids IIA distortions.
- **Ruin avoidance (maximin / survival constraint)**: Minimax regret ignores *bankruptcy absorption states*. A strategy with low regret (\$40k vs. \$100k best) can still be fatal if its absolute payoff in one state falls below solvency! Check hard survival floor *before* computing regret.
- **Symmetric hedging vs. asymmetric bets**: In venture/power-law portfolios where losing 1× is acceptable and missing a 50× outlier dominates regret, minimax regret behaves differently than in linear SME cash-flow businesses.

### 7. Falsification conditions
Applying minimax regret as the primary decision rule is falsified if:
1. Credible empirical probabilities or base rates exist for the states (should use expected value/utility or VOI instead).
2. Adding an implausible or dominated extreme alternative flips the ranking of two core options (IIA pathology).
3. The winning minimax-regret option breaches a **hard solvency/survival floor** in any plausible state (must apply survival/maximin constraint first).
4. The analysis substitutes *emotional/blame regret* for quantified payoff shortfall $\max_{a'}\pi(a',s) - \pi(a,s)$.

### 8. Practical decision rules
- **Two-step constrained minimax regret** (use *only* when credible probabilities are unavailable):
  1. **Survival filter**: Eliminate any action $a$ where $\min_{s \in \mathcal{S}_{\text{plausible}}} \pi(a, s) < \pi_{\text{ruin floor}}$.
  2. **Regret table**: Across surviving actions $\mathcal{A}_{\text{safe}}$ and defensible, evidence-bounded states $\mathcal{S}_{\text{plausible}}$:
     $$R(a, s) = \max_{a' \in \mathcal{A}_{\text{safe}}} \pi(a', s) - \pi(a, s), \qquad a^* = \arg\min_{a \in \mathcal{A}_{\text{safe}}} \max_{s \in \mathcal{S}_{\text{plausible}}} R(a, s)$$
- **IIA sanity check**: Re-run the matrix dropping any fringe/outlier action to verify the winner doesn't flip artificially.
- **Experimental sample-size note**: For low-stakes, bounded, two-option trials with balanced arms, consider $\epsilon$-regret tolerance (Empirical Success rule, [DE-43]) rather than over-spending on large $p < 0.05$ tests.

### 9. Fictional positive example
**Portside Marine Parts** (fictional distributor) faces **unquantifiable tariff policy** next quarter (credible probabilities unavailable; three plausible regimes: Low 0%, Medium 15%, High 35%). All options stay above solvency floor (-\$50k limit). Net quarterly profit (\$k):

| Strategy | Low (0%) | Medium (15%) | High (35%) | Regret (Low / Med / High) | **Max Regret** |
|---|---|---|---|---|---|
| A: Single domestic supplier | \$120k | \$110k | \$100k | \$80k / \$5k / \$0k | \$80k |
| B: Single offshore supplier | \$200k | \$80k | −\$40k | \$0k / \$35k / \$140k | \$140k |
| **C: Dual-source (50/50)** | **\$160k** | **\$115k** | **\$60k** | **\$40k / \$0k / \$40k** | **\$40k** |

- Column maxima: Low = \$200k, Med = \$115k, High = \$100k.
- **Decision**: Choose **Strategy C (dual-sourcing)**—caps worst-case ex-post shortfall at **\$40k** (vs. \$80k for A, \$140k for B), while avoiding hyper-conservative Strategy A (which maximin would pick).

### 10. Fictional counterexample
**Linden Learning** (fictional edtech firm) has **reliable market data**: $P(\text{Normal } s_1) = \mathbf{0.95}$, $P(\text{Shock } s_2) = \mathbf{0.05}$. Initial options:
- **Action 1 (expand)**: $s_1 = +\$100\text{k}$, $s_2 = -\$10\text{k} \implies \text{EV} = 0.95(100) + 0.05(-10) = \mathbf{+\$94.5\text{k}}$.
- **Action 2 (stay flat)**: $s_1 = \$0$, $s_2 = +\$80\text{k} \implies \text{EV} = 0.95(0) + 0.05(80) = \mathbf{+\$4.0\text{k}}$.
- Now add a niche hedge **Action 3**: $s_1 = +\$20\text{k}$, $s_2 = +\$120\text{k} \implies \text{EV} = 0.95(20) + 0.05(120) = \mathbf{+\$25.0\text{k}}$.
- With Action 3 present, column maxima become $s_1 = \$100\text{k}$, $s_2 = \$120\text{k}$:
  - Action 1 regret: \$0 ($s_1$), **\$130k** ($s_2$) → Max regret = **\$130k**.
  - Action 2 regret: \$100k ($s_1$), \$40k ($s_2$) → Max regret = **\$100k**.
  - Action 3 regret: **\$80k** ($s_1$), \$0 ($s_2$) → Max regret = **\$80k**.
- **Failure**: Blind minimax regret selects **Action 3 (EV = +\$25.0k)** over **Action 1 (EV = +\$94.5k)**, **destroying \$69.5k of expected value** due to a 5% tail state and an irrelevant alternative (IIA violation).

### 11. Applicability across industries
- **Supply Chain & Geopolitics**: Tariff, sanctions, and supplier disruption hedging where macro frequencies lack stable base rates.
- **Clinical Trials / Public Health / A/B Policy**: Statistical treatment rules under partial identification ([DE-42], [DE-43]).
- **Climate & Energy Transition**: Long-horizon infrastructure portfolios facing deep structural uncertainty.
- **Venture/Product Roadmaps**: Only for true Knightian forks—NOT routine funnel optimization where probabilities are observable.

### 12. Risks of misuse or double counting
- **Overlap with Loss Aversion (WS1)**: Emotional regret over visible losses frequently duplicates loss aversion; never penalize an option twice (once for loss weighting, once for "regret").
- **Overlap with Ambiguity Aversion (WS1)**: Preferring safe, low-variance status quo because of unknown probabilities can resemble minimax regret—separate objective *payoff regret* from subjective discomfort.
- **Overlap with Career & Reputational Risk (WS2)**: Anticipated *action regret* ([DE-41]) maps closely to executive blame avoidance ("don't stick your neck out"). Classify blame asymmetry under WS2 incentives, not economic regret.
- **Overlap with Present Bias (WS1)**: Inaction regret is temporally stable ([DE-41]), whereas immediate action regret looms larger in short-term reviews, distorting multi-year choices.

---

## 8. Resource-constrained entrepreneurship

### 1. Scientific definition
Resource-constrained entrepreneurship analyzes how founders and small firms operating under **severe binding limits on cash, credit, time, talent, and institutional infrastructure** make sequential venture decisions under uncertainty. Three major research streams converge (and partially tension) here:
1. **Scientific / Theory-Based Approach** ([DE-44]–[DE-47]): Entrepreneurs formulate explicit causal theories of value, derive falsifiable hypotheses, run bounded tests, and terminate or pivot systematically rather than escalating blindly.
2. **Effectuation** ([DE-50]–[DE-52]): Non-predictive *control logic* starting from given means, **affordable loss** (committing only what one can afford to lose rather than maximizing expected return), pre-committed stakeholder partnerships, and contingency leverage.
3. **Entrepreneurial Bricolage** ([DE-53], [DE-54]): "Making do by applying combinations of the resources at hand to new problems and opportunities"—refusing resource-environment constraints via improvisation and recombination.

### 2. Primary academic sources with DOI or verified URL
- **Camuffo, Cordova, Gambardella, & Spina (2020)** [DE-44] `[ABSTRACT-ONLY]` — *A Scientific Approach to Entrepreneurial Decision Making: Evidence from a Randomized Control Trial*, *Management Science*, 66(2), 564–586. DOI: `10.1287/mnsc.2018.3249`. (RCT, 116 Italian startups, 16 data points over ~1 year.)
- **Camuffo, Gambardella, Messinese, Novelli, Paolucci, & Spina (2024)** [DE-45] `[ABSTRACT-ONLY]` — *A Scientific Approach to Entrepreneurial Decision Making: Large Scale Replication and Extension*, *Strategic Management Journal*, 45(6), 1209–1237. DOI: `10.1002/smj.3580`. (Large-scale replication: **759 firms across 4 RCTs**.)
- **Novelli & Spina (2024)** [DE-46] `[ABSTRACT-ONLY]` — *Making business model decisions like scientists: Strategic commitment, uncertainty, and economic performance*, *Strategic Management Journal*, 45(13), 2642–2695. DOI: `10.1002/smj.3636`. (Field experiment, **261 entrepreneurs** — critical boundary condition!)
- **Agarwal et al. (2025)** [DE-47] `[ABSTRACT-ONLY]` — *Does a Theory-of-Value Add Value? Evidence from a Randomized Control Trial with Tanzanian Entrepreneurs*, *Organization Science*, 36(2), 601–625. DOI: `10.1287/orsc.2023.17590`. (Developing-economy agribusiness RCT testing theory-and-evidence vs. evidence-only.)
- **Koning, Hasan, & Chatterji (2022)** [DE-48] `[ABSTRACT-ONLY]` — *Experimentation and Start-up Performance: Evidence from A/B Testing*, *Management Science*, 68(9), 6434–6453. DOI: `10.1287/mnsc.2021.4209`. (Large-sample archival/quasi-experimental study of digital A/B testing adoption.)
- **Hunt, Townsend, Lerner, & Brownell (2024)** [DE-49] `[ABSTRACT-ONLY]` — *Pivot, persist or perish? Knowledge problems and the extraordinarily tight boundary conditions of entrepreneurs as scientists*, *Journal of Business Venturing Insights*, 21, e00459. DOI: `10.1016/j.jbvi.2024.e00459`. (Epistemological critique of EaS.)
- **Sarasvathy (2001)** [DE-50] `[METADATA-ONLY]` — *Causation and Effectuation: Toward a Theoretical Shift from Economic Inevitability to Entrepreneurial Contingency*, *Academy of Management Review*, 26(2), 243–263. DOI: `10.2307/259121`.
- **Read, Song, & Smit (2009)** [DE-51] `[ABSTRACT-ONLY]` — *A meta-analytic review of effectuation and venture performance*, *Journal of Business Venturing*, 24(6), 573–587. DOI: `10.1016/j.jbusvent.2008.02.005`. (Meta-analysis of **9,897 new ventures** across prior JBV studies; 48 studies noted in PDF snippet.)
- **Arend, Sarooghi, & Burkemper (2015)** [DE-52] `[METADATA-ONLY]` — *Effectuation As Ineffectual? Applying the 3E Theory-Assessment Framework to a Proposed New Theory of Entrepreneurship*, *Academy of Management Review*, 40(4) [page range unverified in search; omitted]. DOI: `10.5465/amr.2014.0455`. (Sharp theoretical critique of effectuation.)
- **Baker & Nelson (2005)** [DE-53] `[METADATA-ONLY]` — *Creating Something from Nothing: Resource Construction through Entrepreneurial Bricolage*, *Administrative Science Quarterly*, 50(3), 329–366. DOI: `10.2189/asqu.2005.50.3.329`.
- **Mateus & Sarkar (2024)** [DE-54] `[ABSTRACT-ONLY]` — *Bricolage – a systematic review, conceptualization, and research agenda*, *Entrepreneurship & Regional Development*, 36(7–8), 833–854. DOI: `10.1080/08985626.2024.2303426`. (Systematic review of **126 Web of Science articles**.)

### 3. Empirical evidence and contradictory findings
- **Strong RCT evidence for scientific approach — with nuance on pivots & terminations**: **Camuffo et al. (2020)** [DE-44] ($N = 116$ startups) found scientifically trained founders performed better, pivoted more often, and were not more likely to drop out in early stages. Scaling up, **Camuffo et al. (2024)** [DE-45] (**759 firms across 4 RCTs**) refined that result: scientific training produced a **positive impact on *idea termination*** (reducing false positives faster) and a **non-linear effect on radical pivots** (treated firms executed *few* pivots rather than zero or repeated thrashing).
- **Critical contradictory finding — short-term downside at low maturity**: **Novelli & Spina (2024)** [DE-46] (field experiment, **$N = 261$ entrepreneurs**) showed business model maturity *moderates* the scientific approach: firms with **already-crystallized** business models improved short-term economic performance, *whereas* firms with **under-developed** business models re-evaluated core assumptions, experienced **higher epistemic uncertainty**, and posted **worse short-term economic outcomes** than controls!
- **Developing-economy replication (theory matters)**: **Agarwal et al. (2025)** [DE-47] (Tanzanian agribusiness RCT) found that **theory-and-evidence** training outperformed **evidence-only** training, driven by more coordinated adjustments across both core and operational business model elements.
- **Digital experimentation payoff**: **Koning, Hasan, & Chatterji (2022)** [DE-48] found that high-tech startups adopting A/B testing improved performance by **30%–100% after one year of use** (note: relatively few firms adopt, raising selection/complementarity questions alongside causal identification).
- **Epistemological critique of "Entrepreneurs as Scientists"**: **Hunt et al. (2024)** [DE-49] argued that business venturing confronts *ambiguity, complexity, and equivocality*—not merely incomplete-information uncertainty—where Bayesian hypothesis testing has "extraordinarily tight boundary conditions."
- **Effectuation & bricolage — positive meta-evidence vs. rigor critiques**: **Read, Song, & Smit (2009)** [DE-51] synthesized data on **9,897 new ventures** and linked three effectuation principles positively with performance. Yet **Arend, Sarooghi, & Burkemper (2015)** [DE-52] challenged effectuation as underdeveloped on core theory-assessment criteria (falsifiability, boundary conditions, tautology risks), and **Mateus & Sarkar (2024)** [DE-54] (126-article systematic review) noted conceptual fragmentation and overlapping definitions differentiating bricolage from effectuation, improvisation, and frugal innovation.

### 4. Replication limitations and boundary conditions
- **Training-program self-selection**: RCTs ([DE-44]–[DE-47]) test startups entering accelerators/training programs; generalizability to solo informal microenterprises, heavily regulated deep-tech hardware, or corporate venture units is narrower.
- **Time-horizon sensitivity**: Per [DE-46], early-stage scientific scrutiny creates *short-term performance drag* via productive doubt and rethinking before long-term benefits accrue—evaluating interventions too early can yield false negatives.
- **Observational selection in A/B testing**: Adoption of A/B testing in [DE-48] correlates with broader experimentation capability; the 30%–100% gain reflects the *strategy bundle*, not simply installing testing software.
- **Regulated/physical constraints**: Improvised bricolage ([DE-53], [DE-54]) works poorly when strict external certification, safety standards, or precision tolerances disallow "good enough" workarounds.
- **No RCT meta-analysis of effectuation yet**: [DE-51] synthesizes *correlational* archival studies in JBV rather than randomized interventions; causal claims for effectuation remain weaker than for the scientific approach ([DE-44]–[DE-47]).

### 5. Observable business indicators
- Explicit **affordable-loss cap** stated as a dollar amount and fraction of remaining cash runway before running a test.
- Written **ex-ante theory + falsifiable hypothesis + stop/pivot threshold** *prior* to collecting customer feedback ([DE-44], [DE-47]).
- Recombining existing, borrowed, or zero-CapEx channels (manual concierge, WhatsApp/spreadsheet ops, shared kitchens/equipment) to validate real payer demand before buying fixed assets.
- Controlled number of purposeful pivots (not zero rigid persistence, not chaotic weekly thrashing) ([DE-45]).
- Upfront customer prepayments/deposits funding initial batch COGS rather than speculative inventory debt.

### 6. Alternative rational explanations (or when naive application fails)
- **Implicit founder wage & time burn**: "Zero-cash" bootstrapping/bricolage ignores real founder living expenses and opportunity cost, masking fatal slow bleed over 6–18 months.
- **Structural traps of chronic bricolage**: Relying on improvised workarounds indefinitely blocks scale, institutional buyers, and regulatory compliance (creating "duct-tape debt").
- **Premature over-theorizing / pivot paralysis**: Teaching heavy hypothesis testing to founders who have not yet crystallized *any* concrete offer can spike epistemic uncertainty and lower short-term revenue ([DE-46]).
- **Capital-intensive barriers**: In biotech, semiconductors, or regulated utilities, minimum viable proof requires certified lab infrastructure that no zero-budget MVP can bypass.

### 7. Falsification conditions
A resource-constrained bootstrapping / scientific-test plan is falsified if:
1. The proposed "MVP" fails to test the **binding feasibility or willingness-to-pay hypothesis** (e.g., improvised prototype cannot meet mandatory regulatory spec or avoids showing price to a paying buyer).
2. Uncounted **implicit founder burn** (living costs/forgone wages × duration) exceeds remaining runway or violates affordable loss.
3. Repeated uncoordinated pivots fail to narrow uncertainty—signaling absent ex-ante causal theory ([DE-45], [DE-47]) or intractable equivocality ([DE-49]).
4. Affordable loss exceeds the venture's remaining cash buffer, turning a reversible probe into a survival-ending bet.

### 8. Practical decision rules
- **Runway-capped affordable-loss test**: Before committing to any validation experiment $e$:
  $$L_{\text{max}}(e) = C_{\text{cash}}(e) + C_{\text{unwind}}(e) + (H_{\text{founder}}(e) \cdot w_{\text{survival}}) \le \alpha \cdot \text{Cash Runway}$$
  where $\alpha$ is a founder-defined *maximum tolerable loss fraction* per test (no universal benchmark—chosen so losing $e$ still preserves multiple shots on goal) and $w_{\text{survival}}$ is the founder's actual cash-out living burn/hr (never zero when savings are finite).
- **Theory-then-test card ([DE-44], [DE-47])**: Require 4 fields *before* building: (1) causal theory of value (*why* a named payer buys), (2) falsifiable prediction with explicit metric & payer authority, (3) pre-set continue/pivot/terminate threshold, (4) deadline & affordable-loss cap.
- **Binding-constraint test ordering**: Always test the *highest-EVPPI, most fatal* assumption first (e.g., regulatory pass/fail in hardware, paid deposit in B2B)—do not waste months polishing low-risk UI details via bricolage.
- **Maturity check ([DE-46])**: If the business model is *not yet crystallized*, limit the first step to a single concrete paid offer test rather than multi-variable abstract model interrogation.

### 9. Fictional positive example
**Qantara Cold-Brew Cooperative** (fictional emerging-market beverage startup, denominated in USD for comparability) has **\$4,000 total cash runway** and no external funding.
- **Full-commit trap**: Signing a 12-month commercial bottling lease + minimum run = **\$3,800** (95% of runway) before validating any paying café.
- **Constrained scientific test**: Hypothesis: *"At least 5 of 20 independent cafés approached with purchasing authority will prepay \$40 for a 1-week trial crate within 14 days."*
  - Test inputs: Shared off-peak kitchen (\$0 lease), bottles + beans + ice (**\$350**), delivery fuel (**\$150**) → capped cash loss = **\$500** (**12.5%** of \$4,000 runway).
- **Outcome**: 8 of 20 cafés prepay (**\$320** upfront cash collected); net cash spent = $\$500 - \$320 = \mathbf{\$180}$. **Remaining runway = \$3,820 (95.5%)**, with verified revealed-preference demand before committing to fixed equipment.

### 10. Fictional counterexample
**Tamarind Bio-Filtration** (fictional water-membrane startup) treats zero-budget bricolage as dogma in a regulated municipal-water market. Over **9 months**, the founder builds 4 makeshift PVC prototypes using **\$2,000** in hardware parts and runs uncertified informal tests to "stay lean."
- **Hidden implicit burn**: Founder draws **\$3,500/mo** personal savings to cover living expenses ($9 \times \$3{,}500 = \mathbf{\$31{,}500}$).
- **Total burned**: $\$2{,}000 + \$31{,}500 = \mathbf{\$33{,}500}$.
- **Failure**: When finally pitched to municipal procurement officers, the improvised membrane lacks mandatory ISO/regulatory material certification and cannot even enter trial evaluation. Nine months of "cheap" bricolage bypassed the *binding* regulatory constraint and destroyed \$33,500 (consistent with [DE-49] boundary limits on EaS/lean experimentation).

### 11. Applicability across industries
- **Digital / SaaS / Marketplaces**: Highest fit—low-cost A/B testing ([DE-48]) and rapid paid-pilot iteration.
- **Emerging-Market SMEs & Agribusiness**: Strong RCT validation for theory-and-evidence training ([DE-47]); bricolage is pervasive for working-capital relief ([DE-54]).
- **Local Services & Consumer Goods**: Concierge/pre-order demand tests work cleanly before leasing storefronts or committing MOQs.
- **Regulated Hardware, MedTech & Deep Tech**: Strictly bounded—must pair lean customer discovery with upfront regulatory/physics feasibility gates ([DE-49]).

### 12. Risks of misuse or double counting
- **Overlap with EVOI (DE-4), Real Options (DE-5), and Reversibility (DE-6)**: Resource-constrained scientific testing *operationalizes* EVOI + staged real options + capped reversibility under a cash constraint. Do **not** score a single pilot separately as "positive EVOI," "creates a real option," "high reversibility," *and* "affordable loss"—that counts the same \$500 pilot 4 times!
- **Overlap with Sunk Cost Fallacy (WS1)**: Calling continued makeshift patching "entrepreneurial grit / bricolage" masks escalation of commitment; enforce pre-committed termination thresholds ([DE-45]).
- **Overlap with Economic Value of Time Savings (WS3)**: Omitting founder survival burn understates affordable loss; conversely, counting notional executive consulting rates (\$500/hr) when the founder has no consulting client inflates it.
- **Overlap with Present Bias (WS1)**: Short-term revenue dips from rigorous theorizing ([DE-46]) can tempt founders back into ad-hoc hustling before learning pays off.

---

## Key Cross-Mechanism Contradictions & Evidence Gaps

1. **Opportunity cost neglect is smaller than textbook claims and does not vanish under poverty**: [DE-01] shrinks the meta-analytic effect from Frederick et al.'s $d = 0.45\text{–}0.85$ to $d = 0.22$ (and $d = 0.16$ excluding [DE-02], resolving funnel asymmetry). [DE-04] directly contradicts the prediction that poor/budget-constrained individuals spontaneously avoid neglect.
2. **Sunk cost effects reverse in incentivized investments and lack psychometric unity**: Meta-analysis [DE-09] confirms sunk cost effects, yet lab incentives yield tiny effects ([DE-11]), field RCTs find screening rather than sunk costs ([DE-12]), two-stage real-money investments show *reverse* sunk cost effects ([DE-13]), and classic vignettes fail reliability tests ($\omega = 0.14\text{–}0.57$, [DE-18]).
3. **Real options: waiting vs. strategic commitment**: Single-firm irreversibility models ([DE-29], [DE-30]) push toward *waiting*, whereas strategic oligopoly models ([DE-33]) prove competition can push toward *early commitment*.
4. **Scientific approach helps mature ventures but can hurt early short-term outcomes**: [DE-44] and [DE-45] validate idea termination and disciplined pivoting, whereas [DE-46] reveals lower short-term economic performance for ventures whose business model is still unformed.
5. **Major open evidence gaps**: (a) Few non-hypothetical B2B/enterprise studies of opportunity cost neglect; (b) scarcity of empirical liquidation-cost benchmarks for *digital/software* irreversibility (unlike physical aerospace assets in [DE-38]); (c) virtually no RCTs on minimax-regret frameworks in corporate strategy; (d) correlational rather than randomized causal evidence base for effectuation ([DE-51]) and bricolage ([DE-54]).

---

## Structured Citation List (For Evidence Register)

| ID | Authors | Year | Title | Venue | Type | DOI / URL | Verification Status | Access Notes |
|---|---|---|---|---|---|---|---|---|
| DE-01 | Maguire, A., Persson, E., & Tinghög, G. | 2023 (online CUP 2025) | Opportunity cost neglect: a meta-analysis | *Journal of the Economic Science Association*, 9(2), 176–192 | Meta-analysis / Systematic Review | `https://doi.org/10.1007/s40881-023-00134-6` | `[VERIFIED-LIVE]` | Open-access Cambridge Core HTML browsed directly; print vol. Dec 2023, CUP online Jan 17, 2025. |
| DE-02 | Frederick, S., Novemsky, N., Wang, J., Dhar, R., & Nowlis, S. | 2009 | Opportunity Cost Neglect | *Journal of Consumer Research*, 36(4), 553–561 | Lab Exp | `https://doi.org/10.1086/599764` | `[METADATA-ONLY]` | OUP landing paywalled; key effect sizes ($d = 0.45\text{–}0.85$) corroborated via DE-01 full text. |
| DE-03 | Spiller, S. A. | 2011 | Opportunity Cost Consideration | *Journal of Consumer Research*, 38(4), 595–610 | Lab Exp / Theory | `https://doi.org/10.1086/660045` | `[METADATA-ONLY]` | OUP landing paywalled; findings corroborated via DE-04 full-text review. |
| DE-04 | Plantinga, A., Krijnen, J. M. T., Zeelenberg, M., & Breugelmans, S. M. | 2018 | Evidence for Opportunity Cost Neglect in the Poor | *Journal of Behavioral Decision Making*, 31(1), 65–73 | Online Exp (5 experiments) | `https://doi.org/10.1002/bdm.2041` | `[VERIFIED-LIVE]` | PMC5763356 open-access HTML browsed; note abstract says `N = 2325`, Methods/Table 1 sum to `2438`. |
| DE-05 | Persson, E., & Tinghög, G. | 2020 | Opportunity cost neglect in public policy | *Journal of Economic Behavior & Organization*, 170, 301–312 | Online Exp ($n = 957$) | `https://doi.org/10.1016/j.jebo.2019.12.012` | `[ABSTRACT-ONLY]` | RePEc abstract verified via live search; full text behind Elsevier paywall. |
| DE-06 | Potter, J., & Sanders, S. | 2012 | Do Economists Recognize an Opportunity Cost When They See One? A Dismal Performance or an Arbitrary Concept? | *Southern Economic Journal*, 79(2), 248–256 | Theory / Critique | `https://doi.org/10.4284/0038-4038-2011.218` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; critiques DE-07 ($n = 199$, 21.6% metric verified). |
| DE-07 | Ferraro, P. J., & Taylor, L. O. | 2005 | Do Economists Recognize an Opportunity Cost When They See One? A Dismal Performance from the Dismal Science | *B.E. Journal of Economic Analysis & Policy*, 4(1), 1–12 | Survey / Empirical | `https://ideas.repec.org/a/bpj/bejeap/vcontributions.4y2005i1n7.html` | `[METADATA-ONLY]` | RePEc URL verified; no publisher DOI verified in search; 21.6% / $n=199$ corroborated via DE-06. |
| DE-08 | Arkes, H. R., & Blumer, C. | 1985 | The psychology of sunk cost | *Organizational Behavior and Human Decision Processes*, 35(1), 124–140 | Lab / Field Exp | `https://doi.org/10.1016/0749-5978(85)90049-4` | `[METADATA-ONLY]` | DOI and bibliographic metadata verified; vignette items analyzed in DE-18. |
| DE-09 | Roth, S., Robbert, T., & Straus, L. | 2015 | On the sunk-cost effect in economic decision-making: A meta-analytic review | *Business Research*, 8(1), 99–138 | Meta-analysis (98 effect sizes) | `https://doi.org/10.1007/s40685-014-0014-8` | `[ABSTRACT-ONLY]` | EconStor record (`hdl:10419/156273`) browsed; pooled point estimate not printed in abstract so omitted. |
| DE-10 | Sleesman, D. J., Conlon, D. E., McNamara, G., & Miles, J. E. | 2012 | Cleaning Up the Big Muddy: A Meta-Analytic Review of the Determinants of Escalation of Commitment | *Academy of Management Journal*, 55(3), 541–562 | Meta-analysis | `https://doi.org/10.5465/amj.2010.0696` | `[METADATA-ONLY]` | DOI and metadata verified; qualitative driver taxonomy corroborated via PMC9354500 & Frontiers 2018; numeric $k, r$ omitted. |
| DE-11 | Friedman, D., Pommerenke, K., Lukose, R., Milam, G., & Huberman, B. A. | 2007 | Searching for the sunk cost fallacy | *Experimental Economics*, 10(1), 79–104 | Lab Exp (incentivized) | `https://doi.org/10.1007/s10683-006-9134-0` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; 11 treatment variables verified. |
| DE-12 | Ashraf, N., Berry, J., & Shapiro, J. M. | 2010 | Can Higher Prices Stimulate Product Use? Evidence from a Field Experiment in Zambia | *American Economic Review*, 100(5), 2383–2413 | Field Exp | `https://doi.org/10.1257/aer.100.5.2383` | `[ABSTRACT-ONLY]` | AEA official abstract browsed directly; screening vs. sunk-cost results verified. |
| DE-13 | Negrini, M., Riedl, A., & Wibral, M. | 2022 | Sunk cost in investment decisions | *Journal of Economic Behavior & Organization*, 200, 1105–1135 | Lab Exp (incentivized) | `https://doi.org/10.1016/j.jebo.2022.06.028` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; reverse sunk cost finding verified. |
| DE-14 | McAfee, R. P., Mialon, H. M., & Mialon, S. H. | 2010 | Do Sunk Costs Matter? | *Economic Inquiry*, 48(2), 323–336 | Theory | `https://doi.org/10.1111/j.1465-7295.2008.00184.x` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; 3 rational channels verified. |
| DE-15 | Dorison, C. A., Umphres, C. K., & Lerner, J. S. | 2022 | Staying the course: Decision makers who escalate commitment are trusted and trustworthy | *Journal of Experimental Psychology: General*, 151(4), 960–965 | Preregistered Exp ($N = 3,888$) | `https://doi.org/10.1037/xge0001101` | `[ABSTRACT-ONLY]` | PubMed `34472961` browsed directly; +29% entrusted, +15% returned verified. |
| DE-16 | Soman, D. | 2001 | The mental accounting of sunk time costs: why time is not like money | *Journal of Behavioral Decision Making*, 14(3), 169–185 | Lab Exp | `https://doi.org/10.1002/bdm.370` | `[METADATA-ONLY]` | DOI verified; original effect sizes reported via DE-17 replication abstract. |
| DE-17 | Petrov, N. B., Chan, Y. K. M., et al. | 2023 | Sunk Cost Effects for Time Versus Money: Replication and Extensions Registered Report of Soman (2001) | *International Review of Social Psychology*, 36, 17 | Registered Report ($N = 821$) | `https://doi.org/10.5334/irsp.883` | `[ABSTRACT-ONLY]` | PubMed `40951812` / PMC12372683 abstract verified via live search; exact $\phi_c$ values verified; co-authors truncated as "et al." |
| DE-18 | Białek, M., & Biesiada, E. | 2025 | On the Low Reliability of Sunk Cost Vignettes | *Brain Sciences*, 15(8), 808 | Psychometric Exp ($N = 395$) | `https://doi.org/10.3390/brainsci15080808` | `[VERIFIED-LIVE]` | Open-access MDPI HTML browsed directly; $\omega = 0.14\text{–}0.57$, $r = -0.02$ verified verbatim. |
| DE-19 | Coase, R. H. | 1937 | The Nature of the Firm | *Economica*, 4(16), 386–405 | Theory | `https://doi.org/10.1111/j.1468-0335.1937.tb00002.x` | `[METADATA-ONLY]` | DOI and bibliographic metadata verified via search. |
| DE-20 | Hall, R. L., & Hitch, C. J. | 1939 | Price Theory and Business Behaviour | *Oxford Economic Papers*, os-2(1), 12–45 | Survey / Empirical | `https://doi.org/10.1093/oxepap/os-2.1.12` | `[METADATA-ONLY]` | OUP citation/DOI verified via search excerpts; full text paywalled. |
| DE-21 | Blinder, A. S. | 1991 | Why Are Prices Sticky? Preliminary Results from an Interview Study | *American Economic Review*, 81(2), 89–96 (NBER WP 3646) | Interview Study ($n = 72$) | `https://doi.org/10.3386/w3646` | `[ABSTRACT-ONLY]` | NBER WP 3646 abstract verified in search; median annual change & 3–4 mo lag verified. |
| DE-22 | Milgrom, P., & Roberts, J. | 1990 | The Economics of Modern Manufacturing: Technology, Strategy, and Organization | *American Economic Review*, 80(3), 511–528 | Theory | `https://ideas.repec.org/a/aea/aecrev/v80y1990i3p511-28.html` | `[METADATA-ONLY]` | Verified RePEc URL; no DOI verified in search. |
| DE-23 | Howard, R. A. | 1966 | Information Value Theory | *IEEE Transactions on Systems Science and Cybernetics*, 2(1), 22–26 | Theory | `https://doi.org/10.1109/TSSC.1966.300074` | `[ABSTRACT-ONLY]` | DOI and abstract excerpt (Shannon vs. decision value, non-additivity) verified via search. |
| DE-24 | Jackson, C. H., Baio, G., Heath, A., Strong, M., Welton, N. J., & Wilson, E. C. F. | 2022 | Value of Information Analysis in Models to Inform Health Policy | *Annual Review of Statistics and Applications*, 9, 95–118 | Review | `https://doi.org/10.1146/annurev-statistics-040120-010730` | `[VERIFIED-LIVE]` | PMC7612603 author manuscript browsed directly; formal definitions and Reeves et al. case verified. |
| DE-25 | Fenwick, E., Steuten, L., Knies, S., et al. | 2020 | Value of Information Analysis for Research Decisions—An Introduction: Report 1 of the ISPOR Value of Information Analysis Emerging Good Practices Task Force | *Value in Health*, 23(2), 139–150 | Consensus / Review | `https://doi.org/10.1016/j.jval.2020.01.001` | `[ABSTRACT-ONLY]` | PubMed `32113617` browsed directly. |
| DE-26 | Rothery, C., Strong, M., Koffijberg, H. E., et al. | 2020 | Value of Information Analytical Methods: Report 2 of the ISPOR Value of Information Analysis Emerging Good Practices Task Force | *Value in Health*, 23(3), 277–286 | Methods Review | `https://doi.org/10.1016/j.jval.2020.01.004` | `[ABSTRACT-ONLY]` | PubMed `32197720` / PMC7373630 abstract verified via live search. |
| DE-27 | Strong, M., Oakley, J. E., & Brennan, A. | 2014 | Estimating multiparameter partial expected value of perfect information from a probabilistic sensitivity analysis sample: a nonparametric regression approach | *Medical Decision Making*, 34(3), 311–326 | Methods | `https://doi.org/10.1177/0272989X13505910` | `[METADATA-ONLY]` | PubMed `24246566` and White Rose repository metadata verified via search. |
| DE-28 | Runge, M. C., Rushing, C., Lyons, J. E., & Rubenstein, M. A. | 2023 | A Simplified Method for Value of Information Using Constructed Scales | *Decision Analysis*, 20(3), 220–230 | Methods / Applied | `https://doi.org/10.1287/deca.2023.0474` | `[ABSTRACT-ONLY]` | USGS/INFORMS abstract verified via live search. |
| DE-29 | McDonald, R., & Siegel, D. | 1986 | The Value of Waiting to Invest | *Quarterly Journal of Economics*, 101(4), 707–727 | Theory | `https://doi.org/10.2307/1884175` | `[METADATA-ONLY]` | OUP/RePEc metadata and DOI verified via search; paywalled. |
| DE-30 | Dixit, A. K., & Pindyck, R. S. | 1994 | Investment under Uncertainty | Princeton University Press (ISBN 978-0-691-03410-2) | Monograph / Theory | `https://ideas.repec.org/a/eee/jrpoli/v22y1996i3p218-218.html` | `[METADATA-ONLY]` | Bibliographic record and ISBN verified via RePEc book review & publisher listings. |
| DE-31 | Trigeorgis, L., & Reuer, J. J. | 2017 | Real options theory in strategic management | *Strategic Management Journal*, 38(1), 42–63 | Review | `https://doi.org/10.1002/smj.2593` | `[METADATA-ONLY]` | DOI and pages verified via search; Wiley full text paywalled. |
| DE-32 | Adner, R., & Levinthal, D. A. | 2004 | What Is Not a Real Option: Considering Boundaries for the Application of Real Options to Business Strategy | *Academy of Management Review*, 29(1), 74–85 | Theory / Critique | `https://faculty.wharton.upenn.edu/wp-content/uploads/2012/05/AMR-Real-Options.pdf` | `[METADATA-ONLY]` | Original PDF URL verified in search; reply DOI `10.5465/amr.2004.11851738` kept separate (not assigned here). |
| DE-33 | Kulatilaka, N., & Perotti, E. C. | 1998 | Strategic Growth Options | *Management Science*, 44(8), 1021–1031 | Theory (Game-Theoretic) | `https://doi.org/10.1287/mnsc.44.8.1021` | `[METADATA-ONLY]` | INFORMS/RePEc metadata and DOI verified via search. |
| DE-34 | Bloom, N., Bond, S., & Van Reenen, J. | 2007 | Uncertainty and Investment Dynamics | *Review of Economic Studies*, 74(2), 391–415 | Empirical Panel | `https://doi.org/10.1111/j.1467-937X.2007.00426.x` | `[METADATA-ONLY]` | OUP/RePEc metadata verified; qualitative cautious-response finding corroborated via search snippet; exact regression coefficients omitted. |
| DE-35 | Arrow, K. J., & Fisher, A. C. | 1974 | Environmental Preservation, Uncertainty, and Irreversibility | *Quarterly Journal of Economics*, 88(2), 312–319 | Theory | `https://doi.org/10.2307/1883074` | `[ABSTRACT-ONLY]` | OUP/RePEc abstract verified via search; paywalled. |
| DE-36 | Bernanke, B. S. | 1983 | Irreversibility, Uncertainty, and Cyclical Investment | *Quarterly Journal of Economics*, 98(1), 85–106 | Theory | `https://doi.org/10.2307/1885568` | `[METADATA-ONLY]` | OUP/RePEc metadata and DOI verified via search. |
| DE-37 | Pindyck, R. S. | 1991 | Irreversibility, Uncertainty, and Investment | *Journal of Economic Literature*, 29(3), 1110–1148 (NBER WP 3307) | Review / Theory | `https://doi.org/10.3386/w3307` | `[ABSTRACT-ONLY]` | NBER WP 3307 abstract/DOI verified; MIT JEL PDF URL `https://web.mit.edu/rpindyck/www/Papers/IrreverUncertInvestmentJEL1991.pdf`. |
| DE-38 | Ramey, V. A., & Shapiro, M. D. | 2001 | Displaced Capital: A Study of Aerospace Plant Closings | *Journal of Political Economy*, 109(5), 958–992 | Empirical Archival | `https://doi.org/10.1086/322828` | `[ABSTRACT-ONLY]` | RePEc abstract verified via live search; discount/delay numeric percentages omitted (paywalled). |
| DE-39 | Ghemawat, P., & del Sol, P. | 1998 | Commitment versus Flexibility? | *California Management Review*, 40(4), 26–42 | Theory / Strategy | `https://doi.org/10.2307/41165963` | `[METADATA-ONLY]` | Official CMR DOI verified live via Crossref audit. |
| DE-40 | Loomes, G., & Sugden, R. | 1982 | Regret Theory: An Alternative Theory of Rational Choice Under Uncertainty | *The Economic Journal*, 92(368), 805–824 | Theory | `https://doi.org/10.2307/2232669` | `[METADATA-ONLY]` | OUP/DOI metadata verified via search; paywalled. |
| DE-41 | Brewer, N. T., DeFrank, J. T., & Gilkey, M. B. | 2016 | Anticipated regret and health behavior: A meta-analysis | *Health Psychology*, 35(11), 1264–1275 | Meta-analysis (81 studies, $n = 45,618$) | `https://doi.org/10.1037/hea0000294` | `[ABSTRACT-ONLY]` | PubMed `27607136` browsed directly; $r_+ = 0.50$ (intentions), $r_+ = 0.29$ (behavior) verified. |
| DE-42 | Manski, C. F. | 2004 | Statistical Treatment Rules for Heterogeneous Populations | *Econometrica*, 72(4), 1221–1246 | Theory / Econometrics | `https://doi.org/10.1111/j.1468-0262.2004.00530.x` | `[METADATA-ONLY]` | RePEc/DOI metadata verified via search. |
| DE-43 | Manski, C. F. | 2019 | Treatment Choice With Trial Data: Statistical Decision Theory [subtitle omitted] | *The American Statistician*, 73(sup1), 296–304 | Review / Theory | `https://doi.org/10.1080/00031305.2018.1513377` | `[ABSTRACT-ONLY]` | T&F abstract & Section 3.3.2 excerpts verified via search (ES rule vs. $z$-test sample sizes). |
| DE-44 | Camuffo, A., Cordova, A., Gambardella, A., & Spina, C. | 2020 | A Scientific Approach to Entrepreneurial Decision Making: Evidence from a Randomized Control Trial | *Management Science*, 66(2), 564–586 | Field RCT ($N = 116$) | `https://doi.org/10.1287/mnsc.2018.3249` | `[ABSTRACT-ONLY]` | INFORMS PubsOnLine official abstract browsed directly; 116 startups, 16 data points verified. |
| DE-45 | Camuffo, A., Gambardella, A., Messinese, D., Novelli, E., Paolucci, E., & Spina, C. | 2024 | A Scientific Approach to Entrepreneurial Decision Making: Large Scale Replication and Extension | *Strategic Management Journal*, 45(6), 1209–1237 | Replication RCTs ($N = 759$, 4 RCTs) | `https://doi.org/10.1002/smj.3580` | `[ABSTRACT-ONLY]` | City Research Online abstract browsed directly; 759 firms, idea termination & non-linear pivots verified. |
| DE-46 | Novelli, E., & Spina, C. | 2024 | Making business model decisions like scientists: Strategic commitment, uncertainty, and economic performance | *Strategic Management Journal*, 45(13), 2642–2695 | Field Exp ($N = 261$) | `https://doi.org/10.1002/smj.3636` | `[ABSTRACT-ONLY]` | City Research Online abstract browsed directly; maturity moderation verified. |
| DE-47 | Agarwal, R., Bacco, F., Camuffo, A., Coali, A., Gambardella, A., Msangi, H., Sonka, S., Temu, A., Waized, B., & Wormald, A. | 2025 | Does a Theory-of-Value Add Value? Evidence from a Randomized Control Trial with Tanzanian Entrepreneurs | *Organization Science*, 36(2), 601–625 | Field RCT (developing economy) | `https://doi.org/10.1287/orsc.2023.17590` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; theory-and-evidence > evidence-only finding verified. |
| DE-48 | Koning, R., Hasan, S., & Chatterji, A. | 2022 | Experimentation and Start-up Performance: Evidence from A/B Testing | *Management Science*, 68(9), 6434–6453 | Empirical Archival | `https://doi.org/10.1287/mnsc.2021.4209` | `[ABSTRACT-ONLY]` | INFORMS PubsOnLine abstract browsed directly; 30%–100% post-adoption improvement verified. |
| DE-49 | Hunt, R. A., Townsend, D. M., Lerner, D. A., & Brownell, K. M. | 2024 | Pivot, persist or perish? Knowledge problems and the extraordinarily tight boundary conditions of entrepreneurs as scientists | *Journal of Business Venturing Insights*, 21, e00459 | Theory / Critique | `https://doi.org/10.1016/j.jbvi.2024.e00459` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly. |
| DE-50 | Sarasvathy, S. D. | 2001 | Causation and Effectuation: Toward a Theoretical Shift from Economic Inevitability to Entrepreneurial Contingency | *Academy of Management Review*, 26(2), 243–263 | Theory | `https://doi.org/10.2307/259121` | `[METADATA-ONLY]` | DOI and bibliographic metadata verified via search. |
| DE-51 | Read, S., Song, M., & Smit, W. | 2009 | A meta-analytic review of effectuation and venture performance | *Journal of Business Venturing*, 24(6), 573–587 | Meta-analysis ($N = 9,897$ ventures) | `https://doi.org/10.1016/j.jbusvent.2008.02.005` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; 9,897 ventures verified (48 studies noted in PDF snippet). |
| DE-52 | Arend, R. J., Sarooghi, H., & Burkemper, A. | 2015 | Effectuation As Ineffectual? Applying the 3E Theory-Assessment Framework to a Proposed New Theory of Entrepreneurship | *Academy of Management Review*, 40(4) [pages omitted] | Theory / Critique | `https://doi.org/10.5465/amr.2014.0455` | `[METADATA-ONLY]` | AOM DOI and title verified via search; page range not directly verified so omitted. |
| DE-53 | Baker, T., & Nelson, R. E. | 2005 | Creating Something from Nothing: Resource Construction through Entrepreneurial Bricolage | *Administrative Science Quarterly*, 50(3), 329–366 | Qualitative / Theory | `https://doi.org/10.2189/asqu.2005.50.3.329` | `[METADATA-ONLY]` | DOI and metadata verified via Rutgers/ResearchGate records. |
| DE-54 | Mateus, S., & Sarkar, S. | 2024 | Bricolage – a systematic review, conceptualization, and research agenda | *Entrepreneurship & Regional Development*, 36(7–8), 833–854 | Systematic Review (126 articles) | `https://doi.org/10.1080/08985626.2024.2303426` | `[ABSTRACT-ONLY]` | RePEc abstract browsed directly; 126 Web of Science articles verified. |
| DE-55 | Bezos, J. | 2016 (for FY2015) | 2015 Letter to Shareholders (Amazon.com, Inc.) | Shareholder Letter (non-peer-reviewed) | Practitioner Heuristic | None verified | `[METADATA-ONLY]` | **Not peer-reviewed academic evidence**; included solely for transparent provenance of the "Type 1 / Type 2 door" metaphor. |

### Verification Status Tally
- `[VERIFIED-LIVE]`: **4** (DE-01, DE-04, DE-18, DE-24)
- `[ABSTRACT-ONLY]`: **27** (DE-05, DE-06, DE-09, DE-11, DE-12, DE-13, DE-14, DE-15, DE-17, DE-21, DE-23, DE-25, DE-26, DE-28, DE-35, DE-37, DE-38, DE-41, DE-43, DE-44, DE-45, DE-46, DE-47, DE-48, DE-49, DE-51, DE-54)
- `[METADATA-ONLY]`: **24** (DE-02, DE-03, DE-07, DE-08, DE-10, DE-16, DE-19, DE-20, DE-22, DE-27, DE-29, DE-30, DE-31, DE-32, DE-33, DE-34, DE-36, DE-39, DE-40, DE-42, DE-50, DE-52, DE-53, DE-55)
- `[UNVERIFIED-DO-NOT-TRUST]`: **0**
- **Total citations**: **55** (DE-01 through DE-55; 54 peer-reviewed academic works/monographs + 1 explicitly tagged practitioner letter).
