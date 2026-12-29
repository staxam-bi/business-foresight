# Workstream 2: Organizational Buying Behavior — Business Foresight v1.3

**Date:** 29 December 2026  
**Scope:** Nine organizational buying behavior mechanisms governing why B2B, public-sector, and institutional buyers adopt, delay, reject, or internally build solutions—even when firm-level net present value appears positive.  
**Epistemic Status:** Research synthesis and diagnostic framework. These mechanisms represent testable rival hypotheses, not automatic explanations for stalled sales or non-adoption.

## Verification Status Key

Every academic citation in this document is tagged according to what was directly inspected during this research session (no DOIs, sample sizes, or effect sizes are inferred from memory):

- **`[VERIFIED-LIVE]`** — Exact metadata, DOI/URL, and primary empirical findings verified live from an official publisher/PubMed record or verbatim excerpts of the open-access/author-deposited PDF.
- **`[ABSTRACT-ONLY]`** — Exact metadata, DOI/URL, and abstract verified live; full-text tables, heterogeneity statistics, and subgroup robustness checks were not inspected, so claims stay strictly bounded to verified abstract statements.
- **`[METADATA-ONLY]`** — Exact authors, year, title, venue, and DOI/URL verified live without full abstract/results retrieval; cited only for established theoretical constructs or framing (no unverified numerical effect sizes claimed).
- **`[UNVERIFIED-DO-NOT-TRUST]`** — Any source whose DOI or claim could not be confirmed live (explicitly flagged and excluded from quantitative evidence claims).

> **Legacy note:** Prior internal note `research/buyer-decisions.md` cites DOI `10.1111/j.1540-5414.2006.00138.x` for supplier-switching inertia. That exact DOI could not be resolved to its authors/title in live search results during this session, so it is **excluded** from the verified citation register below (`[UNVERIFIED-DO-NOT-TRUST]`) and replaced by live-verified switching-cost research (`OB-17` through `OB-20`).

---

## Executive Overview: Cross-Mechanism Architecture

Organizational purchases differ fundamentally from individual consumer purchases because **decision rights, cost bearing, operational effort, career exposure, and value capture are distributed across different actors and budgets**. Misdiagnosing one organizational friction as another—or mislabeling a rational economic constraint as a psychological bias—leads to ineffective remedies (e.g., discounting price when the binding blocker is budget ownership or switching risk).

| # | Mechanism | Primary Locus of Friction | Key Contradiction / Boundary Condition |
|---|---|---|---|
| 1 | Principal-agent problems | Divergent utility & asymmetric info between owner and delegate | Stewardship/intrinsic alignment can dominate; governance fixes (boards/equity) show contested empirical efficacy |
| 2 | Budget ownership | Fragmented silos, expiring funds, capital-allocation rules | Internal capital markets destroy value via rent-seeking in normal times, yet *create* value under external credit shocks |
| 3 | Organizational incentives | Misaligned KPIs, multitasking distortion, piece-rate penalties | A 0.92 SD meta-analytic swing on "interesting tasks" flipped negative crowding-out (`δ = −.13`) to positive (`δ = +.58`) after correcting coding errors |
| 4 | Switching costs | Transition, compatibility, learning, contractual & relational lock-in | Meta-analysis finds switching costs have only a *weak negative* effect on actual switching; market alternatives dominate |
| 5 | Procurement friction | Mandatory approvals, tenders, compliance rules, e-procurement UX | Stricter rules help low-capacity settings curb corruption, but *harm* outcomes in high-capacity settings by blocking optimal judgment |
| 6 | Career and reputational risk | Asymmetric blame, relative evaluation, career-concerns signaling | Early-career agents can *over-take* unconventional risks to signal learning ability—opposite of mid-career herding |
| 7 | Buying committees | Multi-role consensus, veto players, information filtering | Committees reduce Type-I errors (bad buys) at the cost of Type-II errors (missed good buys); SMEs rarely form large committees |
| 8 | Internal political resistance | Redistributed power, loss of jurisdiction, coalition sabotage | Resistance is not always irrational obstruction—it is often functional feedback signaling flawed change design or missing safeguards |
| 9 | Build versus buy decisions | Transaction costs, asset specificity, hold-up, residual control | Systematic review found only 24% of TCE uncertainty tests supported integration; relational governance substitutes for vertical integration |

---

## 1. Principal-Agent Problems

### 1. Scientific definition
A principal-agent problem arises when one party (the **principal**, e.g., shareholders, executives, taxpayers, or a business owner) delegates decision-making or operational authority to another party (the **agent**, e.g., managers, IT directors, procurement officers, or frontline operators) under conditions of **divergent preferences** and **asymmetric information**. Because the principal cannot costlessly observe the agent's actions (moral hazard) or private type/information (adverse selection), the agent may select, block, or manipulate organizational purchases to maximize personal utility rather than the principal's welfare. Total **agency costs** equal the sum of monitoring expenditures by the principal, bonding expenditures by the agent, and residual welfare loss (`OB-01`, `OB-02`).

### 2. Primary academic sources
- **`OB-01`** Jensen, M. C., & Meckling, W. H. (1976). Theory of the firm: Managerial behavior, agency costs and ownership structure. *Journal of Financial Economics*, 3(4), 305–360. DOI: `10.1016/0304-405X(76)90026-X` `[METADATA-ONLY]`
- **`OB-02`** Eisenhardt, K. M. (1989). Agency theory: An assessment and review. *Academy of Management Review*, 14(1), 57–74. DOI: `10.2307/258191` `[METADATA-ONLY]`
- **`OB-03`** Atkin, D., Chaudhry, A., Chaudry, S., Khandelwal, A. K., & Verhoogen, E. (2017). Organizational barriers to technology adoption: Evidence from soccer-ball producers in Pakistan. *The Quarterly Journal of Economics*, 132(3), 1101–1164. DOI: `10.1093/qje/qjx010` `[ABSTRACT-ONLY]`
- **`OB-04`** Prendergast, C. (1999). The provision of incentives in firms. *Journal of Economic Literature*, 37(1), 7–63. DOI: `10.1257/jel.37.1.7` `[ABSTRACT-ONLY]`
- **`OB-05`** Donaldson, L., & Davis, J. H. (1991). Stewardship theory or agency theory: CEO governance and shareholder returns. *Australian Journal of Management*, 16(1), 49–64. DOI: `10.1177/031289629101600103` `[METADATA-ONLY]`
- **`OB-06`** Dalton, D. R., Hitt, M. A., Certo, S. T., & Dalton, C. M. (2007). The fundamental agency problem and its mitigation: Independence, equity, and the market for corporate control. *The Academy of Management Annals*, 1(1), 1–64. DOI: `10.1080/078559806` `[ABSTRACT-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Direct field-experimental evidence:** In Atkin et al. (`OB-03`), researchers invented a waste-reducing cutting technology and randomly gave it to soccer-ball producers in Pakistan. Despite clear net firm-level benefits, take-up remained low after 15 months because piece-rate workers (cutters and printers) bore initial slowdowns with no reward for saving raw material—and actively resisted by misinforming owners about the technology's value. In a second randomized intervention, offering one cutter and one printer a lump-sum payment (approximately one month's earnings) conditional on demonstrating competence to the owner significantly increased adoption.
- **Survey of contracting reality:** Prendergast (`OB-04`) reviewed empirical incentive literature and concluded that while individuals clearly respond to pay-for-performance, real-world contracts rarely match theoretical optimal-agency designs, researchers struggle to distinguish between competing theories (incentives vs. worker sorting/selection), and evidence remains sparse for complex outputs that are hard to measure.
- **Contradictory evidence & critiques:**
  - *Stewardship theory* (`OB-05`) argues that managers often act as intrinsically motivated stewards aligned with organizational missions, reducing the assumed inevitability of opportunistic shirking and the need for heavy monitoring.
  - *Mitigation mechanisms remain unsettled:* Reviewing 75 years of corporate-governance research, Dalton et al. (`OB-06`) confirmed that the core divergence premise is secure, but concluded that all three classic agency remedies—board independence, equity ownership, and the market for corporate control—yield contentious, inconsistent empirical results.

### 4. Replication limitations and boundary conditions
- **`OB-03`** occurred in labor-intensive manufacturing plants in Sialkot, Pakistan under piece-rate compensation; exact effect magnitudes do not transfer directly to salaried B2B software buyers, though the underlying *private-information reporting distortion* generalizes conceptually.
- **`OB-01`** and **`OB-02`** are theoretical frameworks; agency models assume measurable outcomes, risk aversion asymmetry, and stable principal preferences—conditions violated in multi-stakeholder firms where "the principal" itself is fragmented (board vs. CEO vs. VP).
- **`OB-06`** focuses primarily on executive/board governance in public corporations rather than mid-level procurement or IT purchasing agents.
- **Boundary condition:** Principal-agent problems are strongest when (a) outcome observability is low, (b) verification cost is high, (c) agent tenure/horizon is shorter than the investment payback period, and (d) the agent does not share in the financial residual.

### 5. Observable business indicators
- Internal evaluators withhold pilot results or selectively report edge-case defects to executives without exposing baseline error rates.
- The buyer's stated evaluation criteria diverge sharply from the economic case (e.g., emphasizing vendor logos, custom features, or personal workload rather than P&L outcomes).
- Renewal or expansion stalls only when the individual evaluating the tool differs from the budget owner, or when employee turnover flips the decision immediately.
- Frontline users decline a free, demonstrably faster tool unless compensated for the learning dip or protected against reduced metrics.

### 6. Alternative rational explanations
- **Genuine information asymmetry without opportunism:** An IT manager reporting "this tool isn't ready" may sincerely observe integration risks invisible to the CEO, rather than deliberately misrepresenting value.
- **Capacity or skill deficit:** Agents may lack training or bandwidth to verify vendor claims, causing conservative rejection that looks like shirking.
- **Correctly priced risk:** The principal's spreadsheet may omit downtime, security compliance, or support burdens that the agent accurately internalizes.

### 7. Falsification conditions
The principal-agent hypothesis is **falsified or weakened** if:
1. Giving the **principal** direct, verified visibility into the same cost/benefit evidence and removing intermediary reporting friction produces the *same* rejection.
2. Putting decision rights and residual P&L payoff on the **same actor** (e.g., an owner-operator with no delegated evaluator) yields the same refusal rate.
3. Compensating or protecting the agent during the learning transition does **not** alter resistance when the technical case is unchanged.

### 8. Practical decision rules (non-manipulative)
- **Map principal vs. agent explicitly** before diagnosing demand: record who captures the gain, who bears transition effort, who controls reporting upward, and who holds spending authority.
- **Supply verifiable, decision-grade evidence to both parties** (e.g., raw audit logs, time-to-value measurements, failure modes, and exit steps) so principals do not rely solely on filtered summaries—without bypassing or undermining operational stakeholders.
- **Verify transition protection:** check whether the buyer's internal rollout accounts for short-term productivity dips during learning (e.g., temporary quota relief or funded sandbox hours), rather than pushing the vendor to sell around internal users.
- **Never generalize** from a single worker-incentive experiment (`OB-03`) to assume bad faith; treat hidden motives as unknown until tested.

### 9. Fictional positive example
**Northstar Packaging Co.** (fictional mid-market corrugated box maker) evaluates an automated nesting tool sold to its COO that cuts cardboard scrap by an estimated 4%, saving \$180,000/year. The plant scheduling lead—paid on hourly machine throughput (boxes cut per hour)—reports to the COO that the software "causes erratic jams and fails on rush orders." In reality, testing reveals the algorithm adds 12 minutes of setup planning per batch, lowering the scheduler's short-term throughput KPI while delivering all scrap savings to Corporate Purchasing's variance account. Once the COO shadows a parallel run and shifts the scheduler's metric to net contribution per shift (with a 6-week learning cushion), adoption succeeds immediately.

### 10. Fictional counterexample
**Harborview Clinics** (fictional regional outpatient network) sees its clinic managers reject a new patient-scheduling platform pitched to the CFO as saving 300 nurse-hours/month. At first glance, this looks like clinic-manager agency distortion protecting local slack. However, when the CFO personally audits a two-clinic trial, she discovers the vendor's tool breaks state-mandated interpreter booking rules and creates 11% more missed specialty appointments. Rejection disappears once compliance workflows are fixed—the managers were acting as accurate stewards (`OB-05`), not opportunistic agents.

### 11. Applicability across industries
- **Manufacturing / field operations:** High (piece rates, shift output targets, scrap vs. speed trade-offs).
- **Enterprise B2B / SaaS:** High (multi-layer delegation between VP sponsor, IT architect, procurement, and end users).
- **Public sector:** Very high (multiple principals—taxpayers, legislatures, regulators—with weak residual claims and high monitoring costs).
- **Healthcare / regulated:** Moderate-to-high (physicians and compliance officers act as professional agents with both fiduciary patient duties and personal time constraints).
- **Owner-operated SMBs:** Low (principal and agent are often the same person; non-purchase usually reflects cash flow, capacity, or utility rather than agency).

### 12. Risks of misuse or double counting
- **Overlap with Internal Political Resistance (WS2 #8):** Agency focuses on *divergent economic utility + hidden info/action*; politics focuses on *redistribution of formal power and coalition maneuvering*. Do not count both for the same metric conflict.
- **Overlap with Organizational Incentives (WS2 #3) and Career Risk (WS2 #6):** Misaligned pay formulas and reputation fears are specific *sources* of principal-agent divergence—model them once rather than stacking three penalties.
- **Overlap with Workstream 1 (Status Quo Bias / Loss Aversion):** An agent clinging to legacy tools to avoid personal effort or KPI drops looks like cognitive bias on the surface but is a rational payoff problem.
- **Misuse risk:** Calling legitimate stakeholder pushback "agency sabotage" breeds adversarial selling and ignores valid technical warnings.

---

## 2. Budget Ownership

### 1. Scientific definition
**Budget ownership** refers to the formal allocation of spending authority, line-item custody, and carryover rules across organizational units (e.g., IT vs. operations, corporate vs. business unit, CapEx vs. OpEx). Even when a purchase generates positive net value for the *consolidated organization*, it can be rejected if (a) the unit capturing the benefit does not control the required budget line, (b) the cost falls on a unit whose budget is evaluated as a fixed cost center, or (c) inter-temporal budget rules (e.g., annual "use-it-or-lose-it" expirations or divisional capital-rationing rules) distort the timing and quality of expenditure (`OB-07`, `OB-08`, `OB-10`).

### 2. Primary academic sources
- **`OB-07`** Liebman, J. B., & Mahoney, N. (2017). Do expiring budgets lead to wasteful year-end spending? Evidence from federal procurement. *American Economic Review*, 107(11), 3510–3549. DOI: `10.1257/aer.20131296` `[VERIFIED-LIVE]`
- **`OB-08`** Scharfstein, D. S., & Stein, J. C. (2000). The dark side of internal capital markets: Divisional rent-seeking and inefficient investment. *The Journal of Finance*, 55(6), 2537–2564. DOI: `10.1111/0022-1082.00299` `[ABSTRACT-ONLY]`
- **`OB-09`** Kuppuswamy, V., & Villalonga, B. (2016). Does diversification create value in the presence of external financing constraints? *Management Science*, 62(4), 905–923. DOI: `10.1287/mnsc.2015.2165` `[ABSTRACT-ONLY]`
- **`OB-10`** Xue, Y., Liang, H., & Boulton, W. R. (2008). Information technology governance in information technology investment decision processes: The impact of investment characteristics, external environment, and internal context. *MIS Quarterly*, 32(1), 67–96. DOI: `10.2307/25148829` `[METADATA-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Expiring budgets distort spending volume and quality:** In an archival analysis of U.S. federal procurement contracts from 2004 through 2009 (`OB-07`), Liebman and Mahoney documented that spending in the final (52nd) week of the fiscal year is **4.9× higher** than the rest-of-the-year weekly average. Using a dataset covering **\$130 billion in federal IT projects**, quality scores for projects initiated in the last week of the year were **2.2 to 5.6 times more likely** to fall below the central value. Exploiting a natural experiment in an agency with rollover authority (the U.S. Department of Justice), they found only a small year-end IT spending spike and no year-end drop-off in quality—though the authors explicitly caution that the DOJ quality result rests on a small number of contracts.
- **Internal capital-market distortion ("dark side"):** Scharfstein and Stein (`OB-08`) model a two-tiered agency structure in which division managers rent-seek to boost bargaining power, forcing headquarters to allocate capital preferentially rather than strictly by NPV—producing "socialism" where weaker divisions get cross-subsidized by stronger ones.
- **Contradictory finding ("bright side" under credit shocks):** Kuppuswamy and Villalonga (`OB-09`) provide archival evidence from the 2007–2009 financial crisis showing that centralized internal capital markets became *more* valuable—and internal capital allocation efficiency *increased*—when external capital constraints tightened. Thus, centralized budget ownership is not uniformly wasteful; its efficiency depends on external financing conditions.
- **Governance contingency:** IT governance research (`OB-10`) emphasizes that whether IT investment authority is centralized, decentralized, or federated depends systematically on investment characteristics, external environment, and internal context rather than a single universal optimum.

### 4. Replication limitations and boundary conditions
- **`OB-07`** studies U.S. federal government contracts where statutory appropriations expire annually; private firms with rolling forecasts, multi-year SaaS reserves, or discretionary CFO transfers exhibit weaker year-end spikes. Additionally, the authors note that the DOJ rollover quality comparison relies on a small sample of contracts.
- **`OB-08`** is a formal theoretical model of diversified conglomerates; empirical tests of diversification discounts are sensitive to selection bias and macroeconomic regime (see `OB-09`).
- Direct causal field experiments isolating **line-item ownership** (e.g., IT OpEx vs. Business Unit OpEx) in B2B SaaS purchasing remain limited in peer-reviewed journals; this is an acknowledged empirical gap.

### 5. Observable business indicators
- Champion endorses the ROI verbally but asks "Which budget would this come out of?" or tries to reclassify software as "consulting," "training," or "CapEx."
- Requests spike sharply in the last weeks of Q4 / fiscal year-end regardless of operational readiness, or deals freeze mid-year despite unchanged urgency.
- Split incentives across P&Ls: e.g., Procurement rejects a \$40k tool that saves Operations \$150k because IT/Procurement holds the software line item while Operations keeps the headcount savings.
- Purchasing happens on individual corporate cards below approval thresholds ("shadow IT") because central IT budgets are exhausted or frozen.

### 6. Alternative rational explanations
- **Hard cash or liquidity constraint:** A firm may genuinely have zero uncommitted cash or binding debt covenants, regardless of which department holds the line item.
- **Precautionary reserve holding:** As formalized in `OB-07`, holding cash back early in the fiscal year before spending it late can be a rational response to uncertain shocks and concave returns—not irrational hoarding.
- **Capital-allocation efficiency:** Centralized CFO veto may legitimately enforce hurdle rates across competing firm-wide projects whose opportunity costs exceed the focal vendor's ROI.

### 7. Falsification conditions
Budget ownership is **falsified or weakened** as the binding constraint if:
1. A firm-wide pooled innovation fund or CFO-sponsored transfer makes the cost budget-neutral to the owning unit, yet the same stakeholders still reject the purchase.
2. The unit capturing 100% of the benefit already holds sufficient unencumbered, non-expiring discretionary budget—and still declines.
3. Moving purchasing timing away from fiscal year-end does not eliminate the same demand/quality pattern.

### 8. Practical decision rules (non-manipulative)
- **Locate the exact cost center and benefit center** before modeling ROI; verify whether budget transfers or chargebacks exist internally.
- **Respect fiscal calendars transparently:** distinguish genuine "budget not yet allocated" from "low perceived value." Do **not** manufacture artificial year-end urgency to exploit expiring budgets (`OB-07`), because rushed low-fit deployments drive churn and poor outcomes.
- **Provide modular, budget-clear scopes** (e.g., separating one-time setup from recurring usage, clearly stating CapEx vs. OpEx accounting characteristics as verified by the buyer's finance team) so finance can allocate cleanly.

### 9. Fictional positive example
**Redwood Logistics Group** (fictional 14-warehouse freight distributor) evaluates a \$95,000/year dock-scheduling SaaS tool estimated to cut carrier detention penalties by \$320,000/year. Regional Operations Directors love the pilot, but the purchase dies twice at the VP of IT's desk. Diagnosis reveals a budget-ownership split: detention penalties sit on Regional Operations' P&L, whereas all SaaS licenses sit inside Corporate IT's capped annual budget, which is measured strictly on "IT spend as % of revenue." Once Finance authorizes a direct cross-charge moving the license cost into Operations' line item, the contract closes in three weeks without changing price or features.

### 10. Fictional counterexample
**Alderbrook Municipal Water** (fictional regional utility) fails to renew a pump-telemetry analytics tool despite its maintenance supervisor having \$120,000 of unused, non-expiring grant funds sitting in *his own* equipment-and-software line item. Initially flagged as a "siloed budget" failure, investigation shows the utility's pump operators distrust the alert false-positive rate (42%) and prefer allocating the \$120,000 toward replacing a physical backup valve. Budget ownership was completely unified; the refusal reflected competing real opportunity cost and product reliability.

### 11. Applicability across industries
- **Public sector & academia:** Very high (rigid statutory appropriations, fiscal-year expirations, separate capital/operating funds).
- **Enterprise / conglomerates:** High (matrixed P&Ls, IT chargebacks, internal capital rationing).
- **Healthcare / regulated:** High (distinct clinical, IT, and facilities budgets; capital committee cycles; reimbursement-tied spending).
- **SaaS / mid-market tech:** Moderate (fast-growing firms often split R&D, GTM, and Security budgets, driving card-based shadow spend).
- **Owner-operated SMBs:** Low (single unified checking account / owner P&L).

### 12. Risks of misuse or double counting
- **Overlap with Workstream 1 (Mental Accounting):** Labeling *statutory or corporate line-item walls* as individual "mental accounting" confuses hard institutional rules with cognitive framing. Count it as **budget ownership** when a manager literally cannot legally or procedurally move funds across lines; count it as **mental accounting** only when the *same* fungible owner arbitrarily segregates cash.
- **Overlap with Workstream 4 (Opportunity Cost):** Competing uses of a fixed *central* capital pool represent true opportunity cost, not silo pathology.
- **Overlap with Principal-Agent Problems (WS2 #1):** Divisional rent-seeking over internal capital (`OB-08`) sits at the intersection of both mechanisms—avoid double-penalizing the same deal.

---

## 3. Organizational Incentives

### 1. Scientific definition
**Organizational incentives** refer to the formal and informal reward, penalty, and evaluation structures (bonuses, commissions, quotas, KPIs, promotion criteria, and non-monetary recognition) that shape what employees and buying units optimize. In **multitasking environments**, tying high-powered rewards to easily measured dimensions (e.g., unit price, ticket count, throughput, or short-term cost reduction) predictably reallocates effort *away* from unmeasured or hard-to-measure dimensions (e.g., long-term total cost of ownership, quality, waste reduction, or cross-team productivity)—"rewarding A while hoping for B" (`OB-11`, `OB-12`).

### 2. Primary academic sources
- **`OB-11`** Holmstrom, B., & Milgrom, P. (1991). Multitask principal–agent analyses: Incentive contracts, asset ownership, and job design. *The Journal of Law, Economics, and Organization*, 7(Special Issue), 24–52. DOI: `10.1093/jleo/7.special_issue.24` `[METADATA-ONLY]`
- **`OB-12`** Kerr, S. (1975). On the folly of rewarding A, while hoping for B. *Academy of Management Journal*, 18(4), 769ff. DOI: `10.5465/255378` `[METADATA-ONLY]`
- **`OB-13`** Jenkins, G. D., Jr., Mitra, A., Gupta, N., & Shaw, J. D. (1998). Are financial incentives related to performance? A meta-analytic review of empirical research. *Journal of Applied Psychology*, 83(5), 777–787. DOI: `10.1037/0021-9010.83.5.777` `[ABSTRACT-ONLY]`
- **`OB-14`** Weibel, A., Rost, K., & Osterloh, M. (2010). Pay for performance in the public sector—Benefits and (hidden) costs. *Journal of Public Administration Research and Theory*, 20(2), 387ff. DOI: `10.1093/jopart/mup009` `[METADATA-ONLY]`
- **`OB-15`** Cerasoli, C. P., Nicklin, J. M., & Ford, M. T. (2014). Intrinsic motivation and extrinsic incentives jointly predict performance: A 40-year meta-analysis. *Psychological Bulletin*, 140(4), 980–1008. DOI: `10.1037/a0035661` `[METADATA-ONLY]`
- **`OB-16`** Kim, J. H., Gerhart, B., & Fang, M. (2022). Do financial incentives help or harm performance in interesting tasks? *Journal of Applied Psychology*, 107(1), 153–167. DOI: `10.1037/apl0000851` (PMID: `33705159`) `[VERIFIED-LIVE]`

### 3. Empirical evidence and contradictory findings
- **Quantity vs. quality divergence:** Jenkins et al. (`OB-13`) meta-analyzed 39 studies (47 relationships) and found financial incentives had a corrected correlation of **ρ̂ = +.34** with performance *quantity*, but were **unrelated to performance quality**. Setting (lab, field, simulation) and theoretical framework moderated effects, while task type did not.
- **Major meta-analytic contradiction & failed reproduction:** While Jenkins et al. (`OB-13`) found positive effects even on interesting tasks (re-expressed as **δ = +.79** in `OB-16`), Weibel, Rost, and Osterloh (`OB-14`, as reported in `OB-16`) reported a **negative** effect (**δ = −.13**) on interesting/complex tasks—a **0.92 SD discrepancy**. Re-examining both meta-analyses plus newly identified primary studies (K = 82 effect sizes, N = 7,987 total in `OB-16`), Kim, Gerhart, and Fang (`OB-16`) reproduced Jenkins et al. (`OB-13`) but **failed to reproduce Weibel et al. (`OB-14`)**: after correcting coding errors in `OB-14`, the effect flipped positive (**d = +.46**, rising to **d = +.54** when adding Jenkins' excluded studies). In their unified meta-analysis, Kim et al. (`OB-16`) found positive effects on both interesting (**δ = +.58**) and non-interesting (**δ = +.52**) tasks, robust across incentive intensity and autonomy—*yet consistently weaker for performance measured as quality*, especially in interesting tasks.
- **Joint intrinsic–extrinsic nuance:** As cited in `OB-16`, Cerasoli et al. (`OB-15`) found intrinsic motivation correlated with performance at `r_obs = +.27` when incentives were contingent on task performance versus `r_obs = +.21` when absent—contradicting simplistic claims that extrinsic pay universally destroys intrinsic effort, while still highlighting quality vs. quantity trade-offs.

### 4. Replication limitations and boundary conditions
- **High sensitivity to coding & study inclusion:** The 0.92 SD swing between `OB-13`/`OB-16` and `OB-14` demonstrates that meta-analyses of incentives require careful audit of task classification, coding fidelity, and quality-vs-quantity measurement.
- **Individual vs. team/organizational incentives:** `OB-16` explicitly excluded collective (team/firm) incentives and non-monetary rewards; its positive δ estimates apply strictly to **individual objective task performance** under monetary incentives.
- **Boundary condition (observable vs. hidden dimensions):** Per `OB-11`, high-powered incentives distort buying behavior most strongly when one dimension (e.g., purchase price discount vs. incumbent baseline) is cleanly measured while another (e.g., implementation risk, migration hours, post-launch uptime) is unmeasured or delayed past the bonus cycle.

### 5. Observable business indicators
- Procurement bonuses are tied strictly to "discount achieved vs. list price or prior year's unit cost," leading buyers to reject higher-sticker/lower-TCO solutions.
- Sales, support, or billable-hour staff resist automation tools that reduce **billable hours** or **ticket counts** (their measured activity) even when client outcomes improve.
- Internal engineering/IT leaders are rewarded for launching *custom internal systems* or hitting uptime SLAs, not retiring legacy tools or cutting cross-departmental cycle time.
- Contract timing follows quarterly/annual bonus accelerators rather than operational readiness.

### 6. Alternative rational explanations
- **Optimal risk sharing:** Weak incentives (flat salary) for buyers in volatile or hard-to-measure roles may be economically optimal (`OB-04`, `OB-11`), rather than an oversight.
- **Budgetary reality:** A procurement team demanding a unit-price discount may simply be enforcing a real liquidity cap rather than chasing a personal bonus metric.
- **Non-monetary norms & professional ethics:** Many healthcare, legal, and public-sector buyers respond to licensure liability and patient/public mandates more strongly than to variable pay.

### 7. Falsification conditions
The organizational-incentives explanation is **falsified or weakened** if:
1. Auditing the evaluator's actual compensation plan, KPIs, and promotion rubric shows rewards are tied to the *exact* holistic outcome the vendor improves (e.g., TCO, net margin, defect rate)—not a narrow conflicting proxy.
2. Comparing otherwise identical buyers where one has unit-price bonuses and the other has TCO/outcome bonuses yields **no difference** in adoption or shortlist selection.
3. Aligning measurement transparently (e.g., quantifying TCO savings in the buyer's preferred reporting units) fails to shift engagement.

### 8. Practical decision rules (non-manipulative)
- **Ask openly how success is measured** across each evaluator role (e.g., "How will this decision be reviewed in 12 months—unit cost, uptime, TCO, or audit readiness?").
- **Provide metric-compatible, verifiable math:** translate operational benefits into the *exact* audited metric the buyer's finance or procurement function tracks, without fabricating unverified savings or inflating list prices to manufacture "discounts."
- **Do not treat "motivation crowding-out" as a blanket rule** against incentive alignment—given `OB-16`'s correction of `OB-14`, verify empirically whether *quality* dimensions are actually unmeasured in the specific setting.
- **Avoid double counting** when a tool saves hours for salaried staff whose payroll does not shrink (`buyer-decisions.md` matched control principle): confirm whether the saved hours convert to billable work or avoided spend before counting them.

### 9. Fictional positive example
**Summit Legal Services** (fictional 120-attorney commercial law firm) evaluates a contract-review tool that reduces routine NDA drafting from 3.5 hours to 0.7 hours. Partners initially praise the demo, yet firm-wide adoption remains below 12% after six months. Reviewing the incentive structure explains why: senior associates are evaluated and paid bonuses on a **1,950-billable-hour target**, and routine NDAs are billed hourly to flat-rate retainer clients—meaning faster drafting forces associates to find extra billable matters just to hit their bonus threshold. Once the firm shifts retainer-work credits to fixed "matter value points," usage rises to 78% without changing the software.

### 10. Fictional counterexample
**Granite State Components** (fictional precision-machining supplier) has procurement officers whose annual bonus partially rewards cost reductions on indirect spend. When they reject a \$60,000/year preventive-maintenance SaaS tool in favor of a \$18,000/year spreadsheet-plus-alert plug-in, the SaaS vendor blames "short-sighted procurement bonus gaming." A post-mortem audit shows the cheaper plug-in captured 92% of the machine-downtime reduction on Granite's older non-networked lathes, leaving only \$9,000/year of incremental benefit for the \$42,000 extra fee. The buyers chose correctly on net NPV; the incentive formula was innocent.

### 11. Applicability across industries
- **Enterprise procurement / manufacturing:** Very high (unit-price / PPV variance bonuses vs. TCO/quality).
- **Professional services (legal, consulting, accounting):** Very high (billable-hour incentives directly conflict with time-saving tools).
- **SaaS / tech engineering:** Moderate-to-high (SLA uptime bonuses, ship-count OKRs, empire-building headcount).
- **Public sector:** Moderate (rigid civil-service pay caps dampen variable pay, shifting incentives toward rule compliance and audit avoidance; see `OB-14` nuance).
- **Owner-operated SMBs:** Low (fewer formal variable-pay formulas; owner absorbs net cash outcome directly).

### 12. Risks of misuse or double counting
- **Overlap with Principal-Agent Problems (WS2 #1):** Misaligned formal incentives are the primary *mechanism* through which principal-agent divergence manifests; do not assign separate independent risk scores to both when they describe the same bonus formula.
- **Overlap with Workstream 3 (Economic Value of Time Savings):** Billable-hour incentives convert "time saved" into *negative* personal revenue for the user—model this carefully so you do not assume time savings are automatically valued positively.
- **Overlap with Workstream 1 (Present Bias):** Short-term quarterly bonus targets mimic individual present bias, but the cause is institutional contract horizon, not hyperbolic discounting.

---

## 4. Switching Costs

### 1. Scientific definition
**Switching costs** are the real, perceived, or contractual one-time costs a buyer incurs when moving from an incumbent supplier, technology, or internal process to a challenger—including **procedural/transaction costs** (evaluation, contracting, data migration, parallel run, downtime), **learning/compatibility costs** (retraining, workflow redesign, ecosystem integration), **financial/contractual costs** (early termination fees, forfeited volume rebates, unamortized hardware), and **relational costs** (loss of trusted account support, institutional memory, or personal rapport) (`OB-17`, `OB-18`, `OB-20`). Switching costs are distinct from *switching barriers* broadly when barriers include non-cost forces like legal exclusivity or absence of alternatives (`OB-19`).

### 2. Primary academic sources
- **`OB-17`** Klemperer, P. (1995). Competition when consumers have switching costs: An overview with applications to industrial organization, macroeconomics, and international trade. *The Review of Economic Studies*, 62(4), 515–539. DOI: `10.2307/2298075` `[ABSTRACT-ONLY]`
- **`OB-18`** Burnham, T. A., Frels, J. K., & Mahajan, V. (2003). Consumer switching costs: A typology, antecedents, and consequences. *Journal of the Academy of Marketing Science*, 31(2), 109–126. DOI: `10.1177/0092070302250897` `[METADATA-ONLY]`
- **`OB-19`** Pick, D., & Eisend, M. (2014). Buyers' perceived switching costs and switching: A meta-analytic assessment of their antecedents. *Journal of the Academy of Marketing Science*, 42(2), 186–204. DOI: `10.1007/s11747-013-0349-2` `[ABSTRACT-ONLY]`
- **`OB-20`** Whitten, D., & Wakefield, R. L. (2006). Measuring switching costs in IT outsourcing services. *Journal of Strategic Information Systems*, 15, 219–248. Verified URL (author CV): `https://mays.tamu.edu/wp-content/uploads/2023/08/CV-Dwayne-Whitten.pdf` (DOI not verified live) `[METADATA-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Theoretical equilibrium effects:** Klemperer (`OB-17`) synthesizes industrial-organization theory showing how switching costs turn market share into an asset—explaining introductory "bargain" pricing to acquire customers, higher "harvesting" prices on locked-in incumbents, and multi-product bundling.
- **Meta-analytic surprise (weak direct effect on switching):** Pick and Eisend (`OB-19`) synthesized **170 independent samples across 152 manuscripts** on buyers' perceived switching costs and actual switching. Two key findings contradict simplistic lock-in assumptions:
  1. **Market-related variables** (availability of alternatives and competition) exerted the *strongest* influence on perceived switching costs, whereas **firm-related activities** (seller investments) played only a *minor* role.
  2. **Perceived switching costs had only a weak negative effect on actual switching behavior**, and effects were strongly context-dependent—for instance, **services (vs. goods) decreased** and **B2C (vs. B2B) settings increased** the link between antecedents and switching costs.
- **Multidimensional IT context:** IT outsourcing literature (`OB-20`) emphasizes that collapsing procedural, financial, learning, and relational switching costs into one generic score obscures which specific dimension drives retention—especially in complex IT environments where data/process entanglement dominates contractual fees.

### 4. Replication limitations and boundary conditions
- **`OB-19`** measures *perceived* switching costs across heavily cross-sectional marketing surveys (often B2C services and banking/telecom); objective archival switching costs in enterprise ERP, EHR, or defense systems can be substantially larger and harder to overcome than mean consumer estimates suggest.
- **`OB-19`** explicitly highlights moderating effects of **year and culture**, indicating structural market shifts (e.g., API standardization, cloud portability, regulatory data-portability rules) alter switching-cost magnitudes over time.
- **Note on legacy note exclusion:** The `Decision Sciences` 2006 DOI cited in `research/buyer-decisions.md` could not be independently confirmed in live search results and is omitted here.

### 5. Observable business indicators
- Incumbent renewal occurs despite overt buyer complaints about price increases or missing features.
- Buyers demand "zero-downtime migration," SOC-2/data-portability guarantees, or parallel-run overlap before running a pilot.
- Prospects compare the challenger's *total transition cost* (migration engineering + training + double-licensing + exit fees) against the incumbent's *marginal renewal cost only*.
- Strong gap between **greenfield win rates** (accounts with no incumbent) and **displacement win rates** (accounts on a legacy platform).

### 6. Alternative rational explanations
- **Optimal stay decision:** When discounted migration cost plus expected disruption risk genuinely exceeds the present value of the challenger's feature/price gain, staying put is **fully rational**, not inertia or bias.
- **Incumbent quality advantage:** Low churn may reflect genuine reliability, integration depth, or unbilled tacit support rather than lock-in.
- **Contract-cycle timing:** Buyers may intend to switch but rationally wait until their current annual/multi-year agreement approaches renewal to avoid duplicate payments.

### 7. Falsification conditions
Switching costs are **falsified or weakened** as the primary barrier if:
1. Greenfield buyers (clean start, zero incumbent, zero data migration) decline the offer at the *same* rate as entrenched incumbent buyers.
2. Credibly eliminating migration/exit costs (e.g., vendor-funded verified migration + buyout of remaining contract months + parallel-run rollback plan) produces no measurable increase in conversion.
3. The buyer switches freely between *other* competitors while declining only the focal vendor (pointing to product fit, trust, or price).

### 8. Practical decision rules (non-manipulative)
- **Quantify switching costs honestly in total cost of ownership:** include internal engineering hours, downtime exposure, retraining, parallel-run overlap, and termination fees alongside software price. Do **not** hide onboarding effort behind "10-minute setup" claims.
- **De-risk exit explicitly:** offer clean, documented data export formats and contractual exit terms (reducing future lock-in anxiety without relying on predatory multi-year traps).
- **Separate greenfield vs. displacement tests:** measure conversion separately for buyers with no incumbent versus buyers migrating off a legacy tool before assuming the product fails to deliver value.
- **Target transition windows respectfully:** track legitimate renewal/re-architecture windows rather than pressuring buyers into mid-contract double-spend.

### 9. Fictional positive example
**Clearwater Dental Group** (fictional 22-clinic DSO) pays \$140,000/year for a dated on-premise practice-management suite and receives a credible bid from a modern cloud platform at \$95,000/year. Clearwater declines to switch. Full TCO audit shows switching entails 850 staff retraining hours (\$42,500), 6 weeks of parallel billing reconciliation (\$28,000), custom insurance-EDI rebuilds (\$65,000), and a \$40,000 early-exit fee—**\$175,500 upfront** versus \$45,000/year gross savings (3.9-year undiscounted payback, exceeding Clearwater's 2-year planning horizon). By contrast, Clearwater buys the *exact same* cloud platform for a newly acquired 2-clinic greenfield location where no migration exists.

### 10. Fictional counterexample
**Beacon Fleet Leasing** (fictional mid-market logistics firm) renews its incumbent GPS vendor for three consecutive years despite a cloud challenger offering 30% lower pricing and automated data import within 48 hours (verified on a 10-truck pilot with zero downtime). Observers label it "high switching costs." Deeper review reveals the VP of Operations previously oversaw the incumbent's custom deployment and views a switch so soon after promoting that project internally as a personal career setback (Career Risk / Escalation of Commitment, WS2 #6 / WS1 Sunk Cost)—*not* actual migration cost.

### 11. Applicability across industries
- **Enterprise ERP / Healthcare EHR / Core banking:** Extreme (deep data schemas, clinical/financial validation, regulatory recertification).
- **Manufacturing / industrial hardware:** Very high (tooling compatibility, spare-parts ecosystems, operator safety certification).
- **Public sector:** High (multi-year tender lock-in, legacy mainframe dependencies).
- **B2B SaaS (horizontal collaboration / analytics):** Moderate (API connectors and CSV/JSON exports lower procedural costs, though workflow habits and integrations remain sticky).
- **SMB / transactional services:** Low-to-moderate (simpler data footprints, shorter contracts).

### 12. Risks of misuse or double counting
- **Overlap with Workstream 1 (Status Quo Bias & Endowment Effect):** Status quo bias is an *unjustified* psychological preference for the default holding costs equal; **switching costs are real economic costs**. Subtract verified transition costs *first* before claiming any psychological bias exists.
- **Overlap with Workstream 1 (Sunk Cost Fallacy):** Past spend already incurred on the incumbent is sunk and irrelevant—*unless* it created transferable assets (trained staff, clean integrations) whose replacement requires **future** switching cost. Never count past implementation spend as a switching cost.
- **Overlap with Workstream 3 (Free Alternatives):** Moving *off* a "free" incumbent spreadsheet or open-source stack still imposes real learning and integration switching costs even though license fee = \$0.

---

## 5. Procurement Friction

### 1. Scientific definition
**Procurement friction** denotes the time, procedural, legal, technical, and administrative costs imposed by formal purchasing governance—such as competitive bidding mandates, RFQ/RFP tenders, vendor onboarding/security reviews, contract redlining, compliance certifications (e.g., SOC 2, HIPAA, ISO 27001), approved-vendor lists, and e-procurement system workflows. Unlike malicious obstruction, procurement friction arises largely from **ex-ante risk control, anti-corruption rules, auditability mandates, and capacity constraints**, generating substantial **"passive waste"** (inefficiency that benefits no decision maker) alongside its intended governance protections (`OB-21`, `OB-22`, `OB-23`, `OB-24`, `OB-25`).

### 2. Primary academic sources
- **`OB-21`** Bandiera, O., Prat, A., & Valletti, T. (2009). Active and passive waste in government spending: Evidence from a policy experiment. *American Economic Review*, 99(4), 1278–1308. DOI: `10.1257/aer.99.4.1278` `[VERIFIED-LIVE]`
- **`OB-22`** Bosio, E., Djankov, S., Glaeser, E., & Shleifer, A. (2022). Public procurement in law and practice. *American Economic Review*, 112(4), 1091–1117. DOI: `10.1257/aer.20200738` `[ABSTRACT-ONLY]`
- **`OB-23`** Coviello, D., Guglielmo, A., & Spagnolo, G. (2018). The effect of discretion on procurement performance. *Management Science*, 64(2), 715–738. DOI: `10.1287/mnsc.2016.2628` `[ABSTRACT-ONLY]`
- **`OB-24`** Karjalainen, K., & van Raaij, E. M. (2011). An empirical test of contributing factors to different forms of maverick buying. *Journal of Purchasing and Supply Management*, 17(3), 185–197. DOI: `10.1016/j.pursup.2011.05.001` `[ABSTRACT-ONLY]`
- **`OB-25`** Brandon-Jones, A., & Carey, S. (2011). The impact of user-perceived e-procurement quality on system and contract compliance. *International Journal of Operations & Production Management*, 31, 274–296. DOI: `10.1108/01443571111111928` `[VERIFIED-LIVE]`

### 3. Empirical evidence and contradictory findings
- **Passive waste dominates active corruption:** Analyzing purchases of standardized goods by Italian public bodies around a national procurement agency policy experiment (`OB-21`), Bandiera, Prat, and Valletti found some public bodies systematically overpay for identical goods and that **passive waste (procedural inefficiency, regulatory burden, lack of incentives/capacity—not bribery or kickbacks) accounted for 83% of total estimated waste**.
- **Critical boundary & contradiction — when strict rules help vs. hurt:** In a landmark dataset spanning **187 countries** (`OB-22`), Bosio et al. measured procurement regulation as restrictions on procuring-entity discretion. Overall, laws correlated with practice and practice correlated with outcomes, **but laws alone did not correlate with outcomes**. Crucially, stricter procurement rules improved outcomes **only in low public-sector-capacity countries**, whereas in high-capacity countries rigid rules inhibited socially optimal discretion to screen out low-quality bidders.
- **Discretion does not necessarily degrade performance:** Using a regression discontinuity design on Italian public works (`OB-23`), Coviello, Guglielmo, and Spagnolo found that allowing buyers greater discretion below statutory open-auction thresholds increased repeat awards to incumbents, yet **did not deteriorate—and may have improved—observed procurement outcomes** across regions controlling for corruption and judicial efficiency.
- **Friction drives circumvention ("maverick buying"):** Survey evidence in Finnish public procurement (`OB-24`) found limiting task autonomy and providing training reduced non-compliant off-contract ("maverick") buying, whereas **rewards and sanctions did not appear helpful** across the three forms tested. In corporate e-procurement across four organizations (`OB-25`), contract compliance was significantly driven by user-perceived processing speed (`β = .24, p < .001`), specification (`β = .13, p < .05`), and content (`β = .28, p < .001`), challenging the assumption that mandatory internal monopolies guarantee compliance.

### 4. Replication limitations and boundary conditions
- **`OB-21`** and **`OB-23`** analyze Italian public-sector procurement (standardized goods and public works, respectively), where EU/national tender laws impose sharp thresholds; generalizability to high-velocity private SaaS depends on the strength of internal legal/security review gates.
- **`OB-22`** is cross-country observational data (187 countries) capturing broad institutional correlations rather than randomized rule changes.
- **`OB-25`** sampled e-procurement users in only four organizations (explicitly noted as a generalizability limitation by the authors).
- **Boundary condition:** Small purchases priced *below* procurement approval thresholds (e.g., credit-card discretionary limits) bypass most friction, creating sharp discontinuities in sales-cycle duration and drop-off right at threshold boundaries (e.g., \$10k, \$25k, \$100k).

### 5. Observable business indicators
- Verbal approval by operational sponsor followed by 90–180 days of silence in Legal, InfoSec, Privacy/DPA, or Vendor Risk Management queues.
- Sharp deal-drop-off clustering right above specific spend thresholds (e.g., 60% close rate at \$9,500 vs. 8% at \$12,000 when \$10,000 triggers mandatory RFP/InfoSec).
- High volume of small off-contract purchases ("maverick buying") on employee cards despite an approved corporate alternative.
- Buyers requesting extensive RFP questionnaires, SOC-2 Type II, penetration tests, cyber-insurance riders, or bespoke liability caps disproportionate to contract value.

### 6. Alternative rational explanations
- **Genuine risk transfer & legal duty:** In healthcare (HIPAA), banking (SOX/PCI), defense, or public contracting, slow InfoSec and legal reviews prevent catastrophic breaches, regulatory fines, or bid protests—they represent rational expected-loss reduction, not mere bureaucracy.
- **Scale economies from standardization:** Central frame agreements and approved-vendor lists genuinely cut per-vendor oversight and integration overhead across hundreds of suppliers.
- **Soft stall / polite rejection:** Sometimes teams blame "Legal/Procurement is slow" as a face-saving substitute for "We decided not to buy" or "We lost executive sponsorship."

### 7. Falsification conditions
Procurement friction is **falsified or weakened** as the cause of non-purchase if:
1. Offering a pre-approved, zero-friction purchasing path (e.g., existing marketplace/frame agreement, pre-signed standard MSA/DPA, or below-threshold pilot price) produces *no* acceleration or increase in completed purchases.
2. The buyer completes onboarding/legal review for a *similarly priced competitor* during the same quarter while stalling the focal vendor.
3. No regulatory, legal, or vendor-onboarding gate was ever actually initiated (meaning the deal died *upstream* of procurement).

### 8. Practical decision rules (non-manipulative)
- **Prepare standard compliance artifacts proactively:** maintain up-to-date security docs, DPA, subprocessor lists, plain-language MSAs, and verified insurance certificates—never hide security gaps or pressure buyers to evade InfoSec review.
- **Respect legitimate governance:** do **not** encourage "maverick buying" or contract splitting to dodge statutory or policy thresholds (high compliance/reputational liability and poor long-term retention).
- **Test friction vs. value separately:** distinguish deals that *enter* legal/security review (value confirmed, friction pending) from deals that *never trigger* procurement (value or authority unconfirmed).
- **Right-size transaction cost:** for low-value offers, verify whether total internal review hours (Legal + InfoSec + Procurement) exceed the expected net benefit—if so, procurement friction makes the deal genuinely negative-NPV for the buyer at small scale.

### 9. Fictional positive example
**Mercer Health Diagnostics** (fictional regional lab network) approves a \$18,000/year reagent-inventory dashboard after a strong 30-day pilot with lab directors. Yet six months pass without a PO. Investigation shows Mercer's Vendor Risk policy treats *any* cloud vendor touching laboratory order IDs—even pseudonymized—as "Tier-1 PHI," triggering a 140-hour InfoSec review with a 7-month queue. The expected first-year operational gain (\$26,000) barely covers the internal review labor cost (\$21,000 at loaded analyst rates) plus license fee—classic passive waste (`OB-21`). Once the vendor offers an air-gapped local CSV upload mode requiring zero live API or PHI ingestion, InfoSec reclassifies the tool to Tier-3 (5-hour review) and approves within two weeks.

### 10. Fictional counterexample
**Veridian Telecom** (fictional mid-market carrier) leaves a \$65,000 analytics proposal stalled "in Procurement review" for five months. The vendor assumes RFP bureaucracy and sends compliance packets weekly. Later discovery shows Procurement never received an intake ticket; the internal director who requested the proposal had her headcount frozen and stopped responding because there was no executive sponsor to sign the requisition. The friction label masked absent authority and changed priority.

### 11. Applicability across industries
- **Public sector & defense:** Extreme (statutory tender laws, protest rights, mandatory public RFPs).
- **Healthcare, banking, & insurance:** Very high (HIPAA/GDPR/PCI/DORA, model-risk governance, vendor-risk tiers).
- **Global enterprise:** High (dedicated Procurement, Legal, InfoSec, Privacy, Accessibility, ESG reviews).
- **Mid-market manufacturing / logistics:** Moderate (simpler legal/security, often owner/CFO sign-off plus credit/terms review).
- **SMBs & startups:** Low (often self-serve card checkout; friction appears mainly if data security is sensitive).

### 12. Risks of misuse or double counting
- **Overlap with Buying Committees (WS2 #7):** Legal, InfoSec, and Procurement are often *members* of the buying committee. Count **procurement friction** as the *process/transaction cost & delay*; count **buying committees** as the *preference aggregation & veto structure*. Do not double-count the same 6-week review cycle as two independent penalties.
- **Overlap with Workstream 4 (Opportunity Cost):** Queue time consumes scarce internal InfoSec/Legal analyst capacity with real shadow prices (other high-value projects delayed).
- **Overlap with Workstream 1 (Choice Overload):** Long vendor questionnaires and 20-vendor RFPs can overwhelm evaluators cognitively, though the trigger is institutional mandate rather than presentation clutter.

---

## 6. Career and Reputational Risk

### 1. Scientific definition
**Career and reputational risk** arises when an organizational decision maker evaluates a purchase based not only on expected firm payoff, but on how the decision's *outcome and visibility* will update internal and external labor-market beliefs about their **competence and judgment** ("career concerns"). Because failure from an unconventional choice is often penalized more harshly—and attributed more personally—than failure from conforming to an industry standard, risk-averse or benchmark-evaluated agents rationally herd toward established incumbents ("safe choices") even when an innovative alternative stochastically dominates (`OB-26`, `OB-27`, `OB-28`, `OB-29`).

### 2. Primary academic sources
- **`OB-26`** Scharfstein, D. S., & Stein, J. C. (1990). Herd behavior and investment. *American Economic Review*, 80(3), 465–479. URL: `https://ideas.repec.org/a/aea/aecrev/v80y1990i3p465-79.html` (no DOI verified live) `[METADATA-ONLY]`
- **`OB-27`** Holmstrom, B. (1999). Managerial incentive problems: A dynamic perspective. *The Review of Economic Studies*, 66(1), 169–182. DOI: `10.1111/1467-937X.00083` (also NBER WP 6875, `10.3386/w6875`) `[ABSTRACT-ONLY]`
- **`OB-28`** Zwiebel, J. (1995). Corporate conservatism and relative compensation. *Journal of Political Economy*, 103(1), 1–25. DOI: `10.1086/261973` `[ABSTRACT-ONLY]`
- **`OB-29`** Chevalier, J., & Ellison, G. (1999). Career concerns of mutual fund managers. *The Quarterly Journal of Economics*, 114(2), 389–432. DOI: `10.1162/003355399556034` (also NBER WP 6394, `10.3386/w6394`) `[ABSTRACT-ONLY]`
- **`OB-30`** Prendergast, C., & Stole, L. (1996). Impetuous youngsters and jaded old-timers: Acquiring a reputation for learning. *Journal of Political Economy*, 104(6), 1105–1134. DOI: `10.1086/262055` `[ABSTRACT-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Theoretical foundation of "blame-avoidance herding":** Scharfstein and Stein (`OB-26`) formalize how "sharing the blame" leads managers to mimic peer choices while ignoring private signals—preserving reputation when a consensus investment fails ("smart managers make the same mistake together"). Holmstrom (`OB-27`) derives how implicit labor-market learning links current visible outputs to future wages, driving divergence between **human-capital returns** and **firm financial returns**. Zwiebel (`OB-28`) proves that under relative performance evaluation, **average-ability managers refrain from adopting innovations that stochastically dominate the industry standard** because deviating forfeits the protective accuracy of the peer benchmark; *only very high- and very low-ability managers* innovate.
- **Archival field evidence:** Chevalier and Ellison (`OB-29`) studied mutual fund managers and found younger managers face harsher termination penalties when their fund's risk profile deviates from the peer objective group mean—and correspondingly take **lower unsystematic risk and deviate less** from typical peer behavior than older managers.
- **Direct theoretical contradiction (risk-taking reversal across career stage):** Prendergast and Stole (`OB-30`) predict the *opposite* dynamic under reputation-for-learning models: **early-career managers exaggerate their own private signals and take overly aggressive/unconventional actions** to appear as fast learners, before becoming *too conservative* later in tenure (unwilling to reverse past choices even when new information arrives). Thus, career concerns can cause *either* extreme conservatism *or* premature boldness depending on whether the labor market punishes variance (`OB-29`) or rewards perceived learning agility (`OB-30`).

### 4. Replication limitations and boundary conditions
- **`OB-29`** is archival evidence from U.S. mutual fund managers with daily, public, peer-indexed performance returns; corporate IT/procurement buyers operate under noisier, slower attribution, so termination thresholds differ dramatically.
- **`OB-26`**, **`OB-27`**, **`OB-28`**, and **`OB-30`** are formal mathematical models; direct randomized field experiments testing career-concern herding specifically inside B2B vendor selection remain scarce.
- **Boundary condition:** Conservatism peaks when (a) upside career reward for successful innovation is modest or capped (salaried corporate role), (b) downside blame for failure is salient and irreversible (e.g., payroll outage, security breach, patient safety), and (c) a universally recognized incumbent benchmark exists ("safe default").

### 5. Observable business indicators
- Buyers repeatedly ask for **peer logos specifically from their exact industry and firm-size tier** rather than technical benchmarks or ROI proofs.
- Prospects acknowledge a smaller challenger is technically superior or cheaper, then choose a pricier incumbent citing "board comfort," "auditability," or "proven track record."
- Internal champions hesitate to circulate a proposal upward unless a third-party analyst report, peer reference call, or pilot audit insulates them from blame.
- Mid-tenure managers refuse to revisit a failing vendor *they personally championed* 12–18 months earlier (`OB-30` late-tenure rigidity).

### 6. Alternative rational explanations
- **Vendor-viability / counterparty risk:** A small, unproven startup genuinely carries higher bankruptcy, roadmap-abandonment, and security-failure risk than a mature incumbent; preferring the mature vendor can minimize *expected firm loss*, not just personal blame.
- **Informational learning from peers:** When product quality is hard to verify ex-ante, following peer adoption can be a rational Bayesian shortcut to aggregate market information (true informational quality signal rather than reputational herding).
- **Support-ecosystem liquidity:** Choosing an industry-standard tool makes hiring experienced administrators, contractors, and auditors cheaper for the *firm*.

### 7. Falsification conditions
Career and reputational risk is **falsified or weakened** if:
1. Providing credible independent reliability assurance, equivalent vendor-solvency guarantees, and matched peer case studies does *not* narrow the gap between the challenger and incumbent.
2. **Owner-operators** (with zero career-termination risk and 100% upside capture) exhibit the exact same preference for the higher-priced incumbent as salaried corporate agents.
3. Anonymous/blind technical evaluations yield the same rejection of the challenger as attributed executive-committee reviews.

### 8. Practical decision rules (non-manipulative)
- **Provide genuine, verifiable risk-reduction evidence**—independent security audits, real uptime SLAs, reproducible pilot results, and comparable customer references—so prudent buyers can document *why* the choice is defensible to boards and auditors.
- **Offer reversible, bounded pilots** with explicit rollback criteria and failure metrics, lowering both *firm* downside and *personal* attribution risk.
- **Do not exploit fear:** avoid fear-mongering ("you'll get fired if you don't buy AI") or fabricated social proof; separate true counterparty/viability risk from personal blame asymmetry.
- **Distinguish career-stage regimes:** test whether a buyer is seeking *consensus protection* (`OB-28`/`OB-29`) or *differentiating innovation* (`OB-30`) rather than assuming uniform risk aversion.

### 9. Fictional positive example
**Ironwood Mutual Insurance** (fictional regional insurer) evaluates replacing a legacy claims-triage vendor with a newer specialist vendor that outperformed the incumbent on a blind 6-week backtest of 4,000 historical claims (14% faster triage, 1.8% lower leakage, equal accuracy). The VP of Claims—whose bonus is capped and who is 18 months from CFO consideration—still selects the incumbent at a 28% price premium. Internally she notes that if the *incumbent* misses a catastrophe-season SLA, "nobody blames me—everyone uses them," whereas a single glitch on the challenger would derail her promotion. Note: Ironwood's board had no formal requirement for the incumbent logo.

### 10. Fictional counterexample
**Copperline Fabrication** (fictional mid-sized metalworker) rejects a promising startup's predictive-maintenance sensor—even though the startup passed a 30-day accuracy trial—and picks a pricier established vendor. An analyst suspects career-risk herding by the Plant Manager. Yet Copperline's CFO (and 40% equity owner) co-signed the decision after reviewing the startup's audited balance sheet (only 5 months of cash runway) and discovering proprietary sensors would brick if the cloud backend shut down. That was rational counterparty-risk pricing, not reputational herding.

### 11. Applicability across industries
- **Enterprise IT / Cybersecurity / Finance:** Very high (asymmetric downside: breaches/outages trigger firings; quiet savings rarely earn equivalent upside).
- **Healthcare / Pharma / Aviation:** Very high (malpractice, regulatory scrutiny, professional reputation).
- **Public sector:** Very high (media/audit visibility, asymmetrical political blame for failed vendor experiments).
- **Institutional asset management / consulting:** Very high (peer-relative benchmarking; `OB-29`).
- **Startups / owner-operated SMBs:** Low-to-moderate (high upside share, lower peer-benchmarking insulation; some `OB-30` early-stage boldness).

### 12. Risks of misuse or double counting
- **Overlap with Workstream 1 (Loss Aversion & Ambiguity Aversion):** Asymmetric career payoffs look identical to *loss aversion* (`λ > 1`) in observed choice data—even if the agent has linear risk-neutral preferences over money! Do not double-count asymmetric bonus/termination risk as both loss aversion and career risk.
- **Overlap with Workstream 1 (Sunk Cost Fallacy):** A manager refusing to abandon a failing vendor they selected (`OB-30` "jaded old-timer" effect) looks like irrational sunk-cost attachment but may be rational reputation protection against admitting an earlier bad call.
- **Overlap with Principal-Agent Problems (WS2 #1):** Career concerns are an *implicit dynamic* agency problem; avoid scoring both independently for the same executive decision.

---

## 7. Buying Committees

### 1. Scientific definition
A **buying committee** (or **buying center**) is the informal or formal multi-person organizational unit comprising all individuals who participate in a purchase decision across distinct functional roles: **users** (who operate the product), **influencers** (who set specs or technical criteria), **buyers** (who negotiate terms/execute POs), **deciders** (who hold final authority), and **gatekeepers** (who control information flow and access) (`OB-31`, `OB-32`, `OB-33`). Economically, committee structure functions as a **screening architecture** (hierarchy/unanimity vs. polyarchy/majority) that trades off **Type-I errors** (approving a bad project/vendor) against **Type-II errors** (rejecting a good one), while introducing coordination delays, preference divergence, and veto dynamics (`OB-34`).

### 2. Primary academic sources
- **`OB-31`** Webster, F. E., Jr., & Wind, Y. (1972). A general model for understanding organizational buying behavior. *Journal of Marketing*, 36(2), 12–19. DOI: `10.2307/1250972` `[METADATA-ONLY]`
- **`OB-32`** Johnston, W. J., & Lewin, J. E. (1996). Organizational buying behavior: Toward an integrative framework. *Journal of Business Research*, 35(1), 1–15. DOI: `10.1016/0148-2963(94)00077-8` `[ABSTRACT-ONLY]`
- **`OB-33`** Cabanelas, P., Mora Cortez, R., & Charterina, J. (2023). The buying center concept as a milestone in industrial marketing: Review and research agenda. *Industrial Marketing Management*, 108, 65–78. DOI: `10.1016/j.indmarman.2022.10.026` `[ABSTRACT-ONLY]`
- **`OB-34`** Sah, R. K., & Stiglitz, J. E. (1986). The architecture of economic systems: Hierarchies and polyarchies. *American Economic Review*, 76(4), 716–727. URL: `https://www.jstor.org/stable/1806069` (no DOI verified live) `[METADATA-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Integrative synthesis of organizational buying risk:** Reviewing 25 years of post-1972 organizational buying research, Johnston and Lewin (`OB-32`) integrated foundational models (Webster–Wind, Sheth, Robinson–Faris–Wind) and highlighted how purchase risk (importance, complexity, uncertainty, time pressure) expands buying-center size, formalization, information search, and network complexity.
- **Fifty-year systematic review & research-decline gap:** Cabanelas, Mora Cortez, and Charterina (`OB-33`) systematically reviewed over 50 years of buying-center research and proposed a three-layer model (concept, deployment stages—formation, dynamics, outcomes—and contextual factors). Critically, they flagged a **contradiction between practice and literature**: while enterprise buying committees remain practically central, **academic publications on the buying center have declined since the late 2000s, and top-tier marketing journals have been nearly silent since the early 1990s**.
- **Committee architecture trade-off:** Sah and Stiglitz (`OB-34`) formally demonstrate why sequential/hierarchical approval committees (where *any* member can veto, e.g., Security, Legal, Finance, IT) systematically reject **more bad projects (fewer Type-I errors)** *and* **more good projects (more Type-II errors)** than decentralized/polyarchic approval structures (where *any* single unit can approve).
- **Important empirical nuance / gap:** Vendor industry surveys frequently report rising stakeholder counts ("6–10+ B2B buyers"), yet peer-reviewed, cross-industry empirical measurement of **modern SaaS/AI buying-committee sizes and actual veto incidence** remains sparse (`OB-33`)—avoid treating vendor-blog averages as universal scientific constants.

### 4. Replication limitations and boundary conditions
- **`OB-31`** and **`OB-32`** synthesize largely pre-internet industrial manufacturing purchasing; modern product-led growth (PLG), cloud marketplaces, and self-serve SMB software often bypass multi-role buying centers for low-ACV initial adoption.
- **`OB-33`** notes that most buying-center research focuses on large Western enterprises; SME buying centers are markedly smaller, less formalized, and underrepresented in empirical literature.
- **`OB-34`** assumes identical independent evaluators and zero strategic misrepresentation; real committees experience correlated biases, unequal veto power, and lobbying.

### 5. Observable business indicators
- Sales cycles expand suddenly when a previously uninvolved stakeholder (e.g., Security, Data Governance, Works Council, CFO) joins late with fresh criteria.
- Every stakeholder expresses individual interest, yet no single individual can confirm "Yes, we will sign if X is met."
- Conflicting RFP weightings emerge (e.g., Engineering prioritizes API extensibility; Finance prioritizes lowest 3-year cash outlay; Operations prioritizes ease of onboarding).
- Champion leaves or rotates roles, resetting the entire evaluation back to step 1.

### 6. Alternative rational explanations
- **Cross-functional risk coverage:** Including IT, Legal, Finance, and Operations genuinely reduces expensive Type-I errors (`OB-34`)—for instance, catching an incompatible SSO architecture or unlawful data residency *before* signing.
- **Change-management buy-in:** Broad committees slow *selection* precisely to speed *post-purchase adoption* by surfacing objections before rollout rather than after launch.
- **Non-urgent priority:** Slow committee scheduling may simply reflect that the problem is ranked #7 on the company's quarterly agenda, not structural deadlock.

### 7. Falsification conditions
Buying-committee friction is **falsified or weakened** if:
1. A verified single-signature decider (e.g., CEO with unilateral budget and authority, zero required co-signers) reviews the exact same offer and still declines.
2. All identified committee members explicitly agree in writing on criteria, timeline, and budget—yet the purchase still stalls due to price or missing capability.
3. Compressing the committee to fewer stakeholders speeds up "No" without raising "Yes."

### 8. Practical decision rules (non-manipulative)
- **Map all five roles factually** (Users, Influencers, Buyers, Deciders, Gatekeepers) early in any mid-market/enterprise evaluation—and explicitly identify *which* roles hold **veto authority** versus advisory input.
- **Verify single-point handoff packets:** give the champion a concise, factual summary usable by *each* stakeholder (technical architecture & exit plan for IT; TCO & cash timing for Finance; compliance docs for Legal/InfoSec; workflow impact for Operations)—as emphasized in `research/buyer-decisions.md`.
- **Do not treat a positive User demo as demand:** an enthusiastic end-user with zero budget or veto authority cannot validate willingness to pay.
- **Size the sales/validation motion to committee depth:** avoid multi-stage enterprise validation tests on micro-priced offers where committee coordination time alone dwarfs contract value.

### 9. Fictional positive example
**BlueRidge Medical Systems** (fictional 9-hospital network) evaluates a diagnostic-coding assistant delivering a verified net annual margin gain. Clinical Coding Directors approve; CFO signs off on the 14-month payback. Two weeks before signature, the Chief Information Security Officer and Chief Nursing Informatics Officer join the newly convened committee. Because each gatekeeper operates under a unilateral **veto rule** (`OB-34` hierarchy), the vendor must pass four separate reviews sequentially—and one unresolved integration objection from Nursing Informatics resets the entire committee for the next fiscal quarter, despite majority support (3 of 4 roles) and positive firm-level NPV.

### 10. Fictional counterexample
**Loom & Thread Apparel** (fictional 60-person e-commerce brand) pauses a \$24,000/year inventory-forecasting trial for four months, with five employees attending demos. The vendor assumes "buying-committee deadlock." In reality, the founder-CEO holds **100% unilateral purchase authority**; she invited four staff simply to gather factual feedback on workflow fit. Once the forecast accuracy benchmark came back only 1.1 percentage points better than her existing sheet (insufficient to justify the fee), she single-handedly said no. The group was consultative, not a veto committee.

### 11. Applicability across industries
- **Enterprise B2B / Global manufacturing:** Very high (multi-department technical, commercial, and executive committees).
- **Healthcare & Higher Education:** Very high (shared governance—clinicians/faculty committees, IT, administration, boards).
- **Public sector:** High (formal evaluation boards and council/commission votes).
- **Mid-market SaaS:** Moderate (typically 2–5 functional stakeholders for core stack; often 1–2 for point tools).
- **Owner-operated SMBs:** Low (often 1 decider, occasionally 1–2 trusted advisors/accountants).

### 12. Risks of misuse or double counting
- **Overlap with Procurement Friction (WS2 #5):** Adding Legal/InfoSec increases *both* committee count and procedural steps—measure **decision-rule veto count** separately from **process cycle time/cost**.
- **Overlap with Internal Political Resistance (WS2 #8):** Disagreement inside a buying committee over *legitimate technical criteria* (e.g., latency vs. price) is committee aggregation, not political turf warfare.
- **Overlap with Workstream 1 (Choice Overload):** Multi-vendor committees can suffer collective paralysis, yet **divergent stakeholder utility functions** explain deadlock even when only *two* options exist.

---

## 8. Internal Political Resistance

### 1. Scientific definition
**Internal political resistance** refers to overt or covert opposition by individuals, departments, or coalitions—such as stalling, withholding cooperation, promoting workarounds, lobbying executives, or sabotaging deployment—triggered when a proposed purchase or system threatens **intra-organizational power, autonomy, jurisdiction, resource control, status, or coalition interests** (`OB-35`, `OB-36`, `OB-40`). Unlike individual cognitive inertia alone, political resistance reflects **influence activities** (`OB-40`) over the *distributional* consequences of change inside the firm—though scholars strongly caution that behaviors labeled "resistance" frequently double as functional feedback about flawed implementation (`OB-38`, `OB-39`).

### 2. Primary academic sources
- **`OB-35`** Markus, M. L. (1983). Power, politics, and MIS implementation. *Communications of the ACM*, 26(6), 430–444. DOI: `10.1145/358141.358148` `[METADATA-ONLY]`
- **`OB-36`** Lapointe, L., & Rivard, S. (2005). A multilevel model of resistance to information technology implementation. *MIS Quarterly*, 29(3), 461–492. DOI: `10.2307/25148692` `[ABSTRACT-ONLY]`
- **`OB-37`** Kim, H.-W., & Kankanhalli, A. (2009). Investigating user resistance to information systems implementation: A status quo bias perspective. *MIS Quarterly*, 33(3), 567–582. DOI: `10.2307/20650309` `[METADATA-ONLY]`
- **`OB-38`** Dent, E. B., & Goldberg, S. G. (1999). Challenging "resistance to change." *The Journal of Applied Behavioral Science*, 35, 25–41. Verified URL: `https://www.semanticscholar.org/paper/Challenging-%E2%80%9CResistance-to-Change%E2%80%9D-Dent-Goldberg/48980d5b65ed04d0211418c37cf1cb2ad4c26964` (DOI not verified live) `[METADATA-ONLY]`
- **`OB-39`** Ford, J. D., Ford, L. W., & D'Amelio, A. (2008). Resistance to change: The rest of the story. *Academy of Management Review*, 33(2), 362–377. DOI: `10.5465/amr.2008.31193235` `[ABSTRACT-ONLY]`
- **`OB-40`** Milgrom, P. R. (1988). Employment contracts, influence activities, and efficient organization design. *Journal of Political Economy*, 96(1), 42–60. DOI: `10.1086/261523` `[ABSTRACT-ONLY]`
- **`OB-41`** Oreg, S. (2006). Personality, context, and resistance to organizational change. *European Journal of Work and Organizational Psychology*, 15(1), 73–101. DOI: `10.1080/13594320500451247` `[METADATA-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Interactionist power theory & multilevel escalation:** Markus (`OB-35`) replaced simplistic "people-blaming" or "tech-blaming" views with an interaction perspective: users embrace systems that reinforce their power position and resist those shifting data/control away. Lapointe and Rivard (`OB-36`) demonstrated empirically that resistance shifts *targets* dynamically during implementation—from the **IT system itself** → **system significance** (power balance vs. other user groups) → **system advocates** (power vs. sponsors)—and moves from independent individual compilation early on to **convergent group-level coalition resistance** later.
- **Influence costs in internal decisions:** Milgrom (`OB-40`) formally shows that whenever discretionary internal decisions have large *distributional* consequences across employees who cannot be costlessly compensated, affected actors waste productive resources lobbying/blocking ("influence activities")—explaining why firms intentionally restrict discretion on contentious decisions.
- **Major conceptual & counter-evidence critique ("resistance as rational loss or functional resource"):**
  - Dent and Goldberg (`OB-38`) challenged the blanket construct "resistance to change," arguing employees do not resist change per se—they resist *losses of status, pay, or comfort*.
  - Ford, Ford, and D'Amelio (`OB-39`) challenged the one-sided "change-agent-centric" narrative labeling recipients irrational or political, arguing change agents actively provoke resistance through poor framing/broken promises—and that **resistance can be a productive informational resource** highlighting real flaws in the proposed change.
  - Note also the scholarly critique of `OB-37` (status quo bias perspective in IS): while widely cited, subsequent analyses note IS researchers often operationalize it primarily as *rational cost-benefit transition calculation* rather than true cognitive bias.

### 4. Replication limitations and boundary conditions
- Much of the foundational IS resistance literature (`OB-35`, `OB-36`) rests on **intensive qualitative case studies** (thick longitudinal description rather than large-N randomized causal estimates), offering strong mechanism insight but limited generalizable effect sizes.
- Dispositional trait models (`OB-41`) explain variance across individuals in the *same* change setting, meaning resistance is jointly shaped by context, power shifts, and individual differences—never purely one factor.
- **Boundary condition:** Political resistance spikes sharply when a tool *re-centralizes previously private data*, automates a group's gatekeeping role, shifts headcount between VPs, or cuts across longstanding rival departments (e.g., Sales vs. Marketing, Corporate IT vs. Plant Ops, Admin vs. Physicians).

### 5. Observable business indicators
- Internal objections shift over time from fixable technical bugs ("feature X is missing") to questioning the sponsor's motives or organizational legitimacy (`OB-36` escalation).
- Affected departments lobby executives privately to build an internal alternative, delay data access, or withhold subject-matter experts during scoping.
- Non-adoption persists after purchase ("shelfware") via organized passive workarounds (e.g., maintaining duplicate offline spreadsheets).
- Opposing teams agree on *neither* the problem definition *nor* shared success metrics.

### 6. Alternative rational explanations
- **Functional early-warning feedback (`OB-39`):** Frontline workers objecting loudly may be protecting customers, patients, or uptime against a genuinely defective or under-resourced rollout.
- **Lack of training or excessive change fatigue:** What looks like turf warfare may stem from simultaneous overlapping reorganizations or insufficient onboarding support.
- **Genuine job-displacement risk (rational self-interest):** Workers protecting employment or pay are responding rationally to uncompensated distributional losses (`OB-38`, `OB-40`), not acting irrationally.

### 7. Falsification conditions
Internal political resistance is **falsified or weakened** if:
1. Redistributing control transparently—keeping data ownership, credit, and job security intact for affected teams—produces *no* drop in opposition.
2. Independent cross-functional testers with *no* stake in internal status or departmental headcount raise the exact same operational objections.
3. Fixing the specific workflow/technical defects cited by "resisters" converts them into active adopters (`OB-39`).

### 8. Practical decision rules (non-manipulative)
- **Treat objections as hypotheses first (`OB-39`):** document every complaint and verify objectively whether it reflects a technical defect, uncompensated workload, or power shift before categorizing it as "political."
- **Diagnose distributional winners and losers explicitly (`OB-40`):** map whose authority, visibility, headcount, or data access expands versus shrinks—do not hide distributional impacts behind "for the good of the company" slogans.
- **Involve affected stakeholders *before* specification lock-in:** participatory scoping reduces misunderstood workflows and distinguishes legitimate design fixes from zero-sum turf claims.
- **Never attempt covert executive bypass tactics** against legitimate operational guardians; unresolved resistance simply shifts from pre-sale blockage to post-sale shelfware (`OB-36`).

### 9. Fictional positive example
**Pacific Port Authority** (fictional regional freight terminal) introduces a unified cargo-visibility platform that gives Finance and Executive Operations real-time visibility into container-dwell times previously tracked in private spreadsheets by the Terminal Dispatch team. Initially, Dispatch cites minor UI bugs. Once those bugs are patched, objections escalate to personal critiques of the Operations VP ("HQ doesn't understand dock reality"), and Dispatch refuses to share historical exception logs—shifting the object of resistance from the *system* to *system significance* and *system advocates* (`OB-36`). The real trigger is loss of Dispatch's private information monopoly and scheduling discretion (`OB-35`, `OB-40`).

### 10. Fictional counterexample
**Maple Grove Hospital** (fictional community hospital) sees senior ER nurses vocally block a new automated triage-intake tablet system purchased by Administration. Administration blames "clinical turf politics." When an independent patient-safety committee observes a shadow shift, it confirms the tablet forces 14 mandatory taps before flagging acute chest pain—adding 90 seconds to high-acuity intake compared with verbal handoff. Redesigning a 1-tap emergency override immediately ends nurse opposition. The "resistance" was accurate safety feedback (`OB-39`), not political obstruction.

### 11. Applicability across industries
- **Enterprise / conglomerates:** Very high (siloed VPs, centralized vs. BU power struggles, legacy IT empires).
- **Healthcare / higher education:** Very high (dual authority between professional clinicians/faculty and hospital/university administrators).
- **Public sector / unionized manufacturing:** Very high (collective bargaining boundaries, civil-service jurisdiction, visible power transfers).
- **Fast-growing SaaS / mid-market:** Moderate (emerges sharply past ~150–300 employees as functional silos harden).
- **Micro-SMBs (<15 staff):** Low (minimal organizational layering or formal coalitions).

### 12. Risks of misuse or double counting
- **Overlap with Principal-Agent Problems (WS2 #1) and Organizational Incentives (WS2 #3):** Economic pay distortion belongs in #1/#3; *power/jurisdiction/status redistribution* belongs in #8. Do not triple-count one upset department manager.
- **Overlap with Workstream 1 (Status Quo Bias / Loss Aversion):** Note how `OB-37` bridges Status Quo Bias and IS resistance; if the loss is *real power, pay, or workload* (`OB-38`), avoid labeling it as an irrational cognitive bias.
- **Severe misuse risk:** "They're just being political" is one of the most dangerous lazy diagnoses in B2B product discovery—it blinds teams to real product flaws (`OB-39`).

---

## 9. Build Versus Buy Decisions

### 1. Scientific definition
**Build versus buy** (make-or-buy / vertical integration) is the organizational boundary decision determining whether to produce a capability internally (**hierarchy / build**), procure it externally from a vendor (**market / buy**), or use an intermediate arrangement (**hybrid / ally** such as co-development, open-source + support, or strategic partnership). Under **Transaction Cost Economics (TCE)** (`OB-42`, `OB-44`), firms integrate internally when **asset specificity** (relationship-specific investments), **uncertainty**, and **frequency** create high risks of ex-post hold-up, opportunism, and contractual maladaptation. Under **Property Rights Theory** (`OB-43`), ownership shifts residual control rights to the party whose non-contractible ex-ante investment matters most. Real-world decisions also weigh *internal capabilities*, *build-vs-buy total cost*, *strategic differentiation*, and *vendor lock-in* (`OB-46`, `OB-47`).

### 2. Primary academic sources
- **`OB-42`** Williamson, O. E. (1979). Transaction-cost economics: The governance of contractual relations. *The Journal of Law and Economics*, 22(2), 233–261. DOI: `10.1086/466942` `[METADATA-ONLY]`
- **`OB-43`** Grossman, S. J., & Hart, O. D. (1986). The costs and benefits of ownership: A theory of vertical and lateral integration. *Journal of Political Economy*, 94(4), 691–719. DOI: `10.1086/261404` `[METADATA-ONLY]`
- **`OB-44`** Geyskens, I., Steenkamp, J.-B. E. M., & Kumar, N. (2006). Make, buy, or ally: A transaction cost theory meta-analysis. *Academy of Management Journal*, 49(3), 519–543. DOI: `10.5465/AMJ.2006.21794670` `[VERIFIED-LIVE]`
- **`OB-45`** David, R. J., & Han, S.-K. (2004). A systematic assessment of the empirical support for transaction cost economics. *Strategic Management Journal*, 25(1), 39–58. DOI: `10.1002/smj.359` `[VERIFIED-LIVE]`
- **`OB-46`** Macher, J. T., & Richman, B. D. (2008). Transaction cost economics: An assessment of empirical research in the social sciences. *Business and Politics*, 10(1), 1–63. DOI: `10.2202/1469-3569.1210` `[ABSTRACT-ONLY]`
- **`OB-47`** Lacity, M. C., Khan, S., Yan, A., & Willcocks, L. P. (2010). A review of the IT outsourcing empirical literature and future research directions. *Journal of Information Technology*, 25(4), 395–433. DOI: `10.1057/jit.2010.21` `[METADATA-ONLY]`

### 3. Empirical evidence and contradictory findings
- **Broad meta-analytic synthesis:** Geyskens, Steenkamp, and Kumar (`OB-44`) meta-analyzed **557 correlations from 200 studies (209 independent samples)** testing Williamson's TCE make-buy-or-ally framework, examining asset specificity, uncertainty, frequency, and governance mode—demonstrating that empirical TCE has broad cumulative support across marketing, strategy, and industrial purchasing. Similarly, Macher and Richman (`OB-46`) reviewed the multidisciplinary empirical TCE literature and found considerable support for central tenets alongside lingering theoretical and measurement issues.
- **Sharp contradictory / mixed-support assessment:** In a systematic assessment of **63 empirical TCE studies**, David and Han (`OB-45`) reported substantially weaker and more mixed support than conventional wisdom claims:
  - Tests of **uncertainty** predicting integration: only **24%** supported TCE's prediction, while **16%** were statistically significant in the *opposite* direction (60% null/mixed).
  - Tests of the **asset specificity × uncertainty interaction** (tested in only 7 of 63 studies): of 30 tests, **13 supported** TCE while **4 ran opposite**.
  - Tests measuring **transaction costs directly** as an independent variable (51 tests): **45%** were statistically supported.
- **IT-specific evolution:** Empirical IT sourcing reviews (`OB-47`) show IT build-vs-buy decisions hinge not solely on static transaction costs, but also on retained internal capability, contract flexibility, supplier capability, and hybrid/selective sourcing—not binary all-in build vs. all-out buy.
- **Emerging note (AI coding / low-code — 2024–2026):** Lower software-building costs via AI coding assistants and open-source frameworks plausibly compress *initial* prototype build cost, shifting the build-vs-buy break-even toward "build" for simple internal glue tools; however, rigorous peer-reviewed meta-analyses of AI-era maintenance/TCO build-vs-buy shifts do **not** yet exist (evidence gap).

### 4. Replication limitations and boundary conditions
- **Indirect proxy measurement:** `OB-45` and `OB-46` note a pervasive methodological flaw—most empirical TCE studies proxy unobserved transaction costs via perceptual survey items (e.g., "how specialized is this asset?") rather than measuring actual contracting, hold-up, or internal governance costs directly.
- **Unit-of-analysis drift & selection:** Observational studies only see governance choices firms *selected*, rarely randomized counterfactuals showing what the unchosen option would have cost (missing performance comparisons).
- **Relational & modular substitutes:** Complex contracts, APIs, open data standards, and trust-based partnerships allow high asset specificity *without* full vertical integration, softening classic TCE predictions.
- **Omitted maintenance burden:** Internal "build" estimates systematically underprice ongoing maintenance, security patching, turnover/bus-factor risk, and opportunity cost of diverted engineering talent.

### 5. Observable business indicators
- Technical buyer says "we could build this internally in two sprints" (often scoping v0 prototype while omitting ongoing maintenance, auth, compliance, and support).
- Requests for source-code escrow, self-hosted deployments, open-API export, or custom IP ownership clauses—signals of hold-up / asset-specificity concern (`OB-42`, `OB-43`).
- High engineering idle/slack capacity or internal mandate to keep developers busy vs. lean teams defaulting to SaaS/buy.
- Unclear strategic boundary: firm claims a commodity workflow (e.g., billing, auth, reporting) is "core IP."

### 6. Alternative rational explanations
- **True core-differentiation / IP advantage:** Building internally when the capability *is* the firm's proprietary competitive moat—or depends on unshareable sensitive data—is strategically optimal (`OB-43`).
- **Regulatory/security sovereignty:** Defense, banking, or sensitive healthcare environments may legally require full operational control or air-gapped ownership that off-the-shelf cloud vendors cannot supply.
- **Genuine cost advantage:** When a buyer's needs are 10% of a bloated enterprise suite and an internal script handles them cleanly with low maintenance, building is strictly cheaper than buying.

### 7. Falsification conditions
An "irrational build-bias" or "hold-up fear" diagnosis is **falsified or weakened** if:
1. A full **3-year risk-adjusted TCO comparison** (including engineering opportunity cost, on-call support, compliance/security patching, and turnover handover) *still* shows internal build is cheaper and faster.
2. Offering verifiable data portability, open APIs, source-code escrow, or self-hosting removes no hold-up objections (meaning internal preference reflects core-IP strategy or engineering capacity, not vendor lock-in fear).
3. The firm readily **buys** commercial software for comparably specific workflows from other vendors (indicating the issue is focal-vendor trust/fit/price, not a build-vs-buy policy).

### 8. Practical decision rules (non-manipulative)
- **Compare full 3-year lifecycle TCO, not prototype hours:** count engineering opportunity cost (delayed core-product revenue), maintenance/on-call load, security patching, compliance audits, documentation, and employee-turnover handover against vendor fees + integration + exit costs.
- **Assess true asset specificity & IP sensitivity (`OB-42`, `OB-43`):** separate *core differentiating logic* (often build or own) from *undifferentiated plumbing* (often buy or hybrid).
- **Reduce legitimate hold-up risk structurally:** publish open schemas, documented APIs, data-export SLAs, and transparent pricing—rather than dismissing "we'll build it" as mere engineer hubris.
- **Recognize hybrid options (`OB-44`):** open-source core + paid managed hosting/support, or modular APIs, often dominate both pure build and pure monolithic buy.

### 9. Fictional positive example
**Vanguard Grid Analytics** (fictional commercial energy-software firm) considers buying a \$160,000/year customer-facing anomaly-detection engine. Despite the vendor passing technical benchmarks, Vanguard chooses to **build** in-house. Examination shows high asset specificity and residual-control criticality (`OB-42`, `OB-43`): Vanguard's core valuation depends on proprietary substation telemetry models, unique utility contracts require zero external data sharing, and Vanguard already employs a 7-person ML team whose entire competitive roadmap hinges on owning the model IP and iteration speed. Buying a black-box vendor would expose Vanguard to ex-post pricing hold-up and destroy its core differentiation. Building is economically sound.

### 10. Fictional counterexample
**Harbor & Co. Staffing** (fictional 85-person recruiting agency) rejects a \$28,000/year invoice-reconciliation SaaS tool because its lead developer estimates "we can build it in three weeks for \$12,000." Six months later, the internal script has absorbed 9 developer-weeks of initial build plus tax-rule patches, broke twice during quarter-end close, and stalled a candidate-matching feature worth \$90,000/year in incremental placements—all while lacking SOC-2 audit trails. The choice looked like rational cost saving based on *prototype hours*, but ignored **ongoing maintenance and engineering opportunity cost**, making "buy" strictly dominant ex-ante.

### 11. Applicability across industries
- **Software / tech / AI-native firms:** Very high (in-house engineers make build a constant substitute; AI tooling lowers v0 build cost further, though maintenance risk remains).
- **Financial services / quantitative trading:** High (latency, IP, and regulatory model governance favor selective build + buy for commodity infra).
- **Manufacturing:** High (classic vertical integration—machining/components/tooling vs. tier-1 suppliers; `OB-42`, `OB-44`).
- **Healthcare / regulated enterprise:** Moderate (usually **buy** core EHR/ERP due to compliance certification cost; selectively build analytics layers).
- **Public sector:** Mixed (low internal dev capacity drives outsourcing/buy, yet high hold-up risk can trigger painful legacy contract lock-in).
- **SMBs:** Low-to-moderate (scarce internal engineering tilts heavily toward buy or no-code hybrids).

### 12. Risks of misuse or double counting
- **Overlap with Workstream 4 (Opportunity Cost):** Engineering hours spent building internally carry a *shadow price* equal to the highest-value alternative product work delayed—never count both "developer salary" AND "lost roadmap revenue" without reconciling whether the developer would otherwise be idle (only incremental opportunity cost counts!).
- **Overlap with Workstream 1 (IKEA Effect / Endowment Effect):** Engineers sometimes overvalue internally built tools out of pride/ownership ("Not Invented Here"), inflating perceived value of build beyond objective TCO. Separate emotional attachment from real strategic asset specificity.
- **Overlap with Switching Costs (WS2 #4) and Free Alternatives (WS3):** Fear of future vendor hold-up drives build decisions; open-source "free" libraries still incur real build, hosting, patching, and switching costs.

---

## Cross-Workstream Double-Counting Matrix

Before aggregating scores or discounting probabilities in Business Foresight v1.3 evaluations, verify that correlated mechanisms are **not** stacked as independent penalties:

| WS2 Mechanism | Closely Coupled Mechanism (WS1 / WS2 / WS3 / WS4) | Rule to Prevent Double Counting |
|---|---|---|
| Principal-agent problems (#1) | Organizational incentives (#3), Career risk (#6), Status quo bias (WS1) | Identify the *single root cause* of divergence (pay formula vs. blame asymmetry vs. uncompensated effort vs. cognitive bias). |
| Budget ownership (#2) | Mental accounting (WS1), Opportunity cost (WS4) | Hard legal/corporate line-item wall = #2. Same fungible payer arbitrarily earmarking cash = Mental accounting. Competing NPV uses of one pool = Opportunity cost. |
| Organizational incentives (#3) | Present bias (WS1), Economic value of time savings (WS3) | Short bonus horizon = #3, not hyperbolic discounting. Verify if saved hours convert to billable/avoided cash before valuing time savings. |
| Switching costs (#4) | Status quo bias / Endowment / Sunk cost (WS1), Free alternatives (WS3) | Subtract *future* migration/training/exit costs first. Ignore *past* sunk spend unless replacement requires new future outlay. |
| Procurement friction (#5) | Buying committees (#7), Opportunity cost (WS4) | Count process/queue time & compliance cost under #5; count stakeholder veto/preference divergence under #7. |
| Career & reputational risk (#6) | Loss aversion / Sunk cost (WS1), Principal-agent (#1) | Asymmetric bonus/termination penalty mimics loss aversion (`λ > 1`) even for risk-neutral agents—do not apply both. |
| Buying committees (#7) | Choice overload (WS1), Internal politics (#8) | Multiple divergent utility functions = #7 even with 2 choices. Coalition power struggle = #8. |
| Internal political resistance (#8) | Loss aversion / Status quo bias (WS1), Principal-agent (#1) | Verify if resistance is *functional defect feedback* (`OB-39`) or *power/pay loss* (`OB-38`) before labeling it political or cognitive bias. |
| Build vs. buy (#9) | Opportunity cost (WS4), IKEA effect (WS1), Switching costs (#4), Free alternatives (WS3) | Compare full 3-year TCO including maintenance + incremental engineering opportunity cost; never count salary AND displaced value twice unless adjusting for capacity. |

---

## Structured Citation List (For Evidence Register)

| ID | Authors | Year | Title | Venue | Type | DOI / Verified URL | Verification Status | Access Notes |
|---|---|---|---|---|---|---|---|---|
| OB-01 | Jensen, M. C., & Meckling, W. H. | 1976 | Theory of the firm: Managerial behavior, agency costs and ownership structure | *Journal of Financial Economics*, 3(4), 305–360 | Theory | `https://doi.org/10.1016/0304-405X(76)90026-X` | `[METADATA-ONLY]` | Metadata, DOI, and agency-cost definition verified via search results (IDEAS/RePEc & library record); full text not inspected. |
| OB-02 | Eisenhardt, K. M. | 1989 | Agency theory: An assessment and review | *Academy of Management Review*, 14(1), 57–74 | Review / Theory | `https://doi.org/10.2307/258191` | `[METADATA-ONLY]` | Exact citation and JSTOR DOI verified via search results; full text not inspected. |
| OB-03 | Atkin, D., Chaudhry, A., Chaudry, S., Khandelwal, A. K., & Verhoogen, E. | 2017 | Organizational barriers to technology adoption: Evidence from soccer-ball producers in Pakistan | *The Quarterly Journal of Economics*, 132(3), 1101–1164 | Field Experiment (RCT) | `https://doi.org/10.1093/qje/qjx010` (NBER WP 21417: `https://doi.org/10.3386/w21417`) | `[ABSTRACT-ONLY]` | Published QJE DOI and verbatim NBER/IDEAS abstract verified; exact sample size N omitted as not present in retrieved excerpt. |
| OB-04 | Prendergast, C. | 1999 | The provision of incentives in firms | *Journal of Economic Literature*, 37(1), 7–63 | Review / Survey | `https://doi.org/10.1257/jel.37.1.7` | `[ABSTRACT-ONLY]` | AEA metadata, DOI, and main conclusions abstract verified; full text not inspected. |
| OB-05 | Donaldson, L., & Davis, J. H. | 1991 | Stewardship theory or agency theory: CEO governance and shareholder returns | *Australian Journal of Management*, 16(1), 49–64 | Theory / Empirical | `https://doi.org/10.1177/031289629101600103` | `[METADATA-ONLY]` | Exact citation and SAGE DOI verified; no empirical effect sizes claimed. |
| OB-06 | Dalton, D. R., Hitt, M. A., Certo, S. T., & Dalton, C. M. | 2007 | The fundamental agency problem and its mitigation: Independence, equity, and the market for corporate control | *The Academy of Management Annals*, 1(1), 1–64 | Systematic / Narrative Review | `https://doi.org/10.1080/078559806` | `[ABSTRACT-ONLY]` | Publisher Taylor & Francis abstract verified verbatim; 4th author also appears as Daily, C. M. in secondary indices. |
| OB-07 | Liebman, J. B., & Mahoney, N. | 2017 | Do expiring budgets lead to wasteful year-end spending? Evidence from federal procurement | *American Economic Review*, 107(11), 3510–3549 | Archival / Natural Experiment | `https://doi.org/10.1257/aer.20131296` | `[VERIFIED-LIVE]` | AEA article page browsed live + NBER WP 19481 / author abstract excerpts verified (4.9× spike, \$130B IT, 2.2–5.6× lower quality). |
| OB-08 | Scharfstein, D. S., & Stein, J. C. | 2000 | The dark side of internal capital markets: Divisional rent-seeking and inefficient investment | *The Journal of Finance*, 55(6), 2537–2564 | Theory | `https://doi.org/10.1111/0022-1082.00299` (NBER WP 5969: `https://doi.org/10.3386/w5969`) | `[ABSTRACT-ONLY]` | Wiley DOI via IDEAS/RePEc and verbatim abstract verified; full proofs not inspected. |
| OB-09 | Kuppuswamy, V., & Villalonga, B. | 2016 | Does diversification create value in the presence of external financing constraints? | *Management Science*, 62(4), 905–923 | Archival / Empirical | `https://doi.org/10.1287/mnsc.2015.2165` | `[ABSTRACT-ONLY]` | INFORMS DOI via IDEAS/RePEc and verbatim abstract verified (2007–2009 financial crisis evidence). |
| OB-10 | Xue, Y., Liang, H., & Boulton, W. R. | 2008 | Information technology governance in information technology investment decision processes: The impact of investment characteristics, external environment, and internal context | *MIS Quarterly*, 32(1), 67–96 | Empirical / Field | `https://doi.org/10.2307/25148829` | `[METADATA-ONLY]` | Exact MISQ publisher metadata (`misq.umn.edu`) and DOI verified; full text/abstract not retrieved. |
| OB-11 | Holmstrom, B., & Milgrom, P. | 1991 | Multitask principal–agent analyses: Incentive contracts, asset ownership, and job design | *The Journal of Law, Economics, and Organization*, 7(Special Issue), 24–52 | Theory | `https://doi.org/10.1093/jleo/7.special_issue.24` | `[METADATA-ONLY]` | Exact metadata and DOI verified; foundational multitasking construct cited without claiming unpublished stats. |
| OB-12 | Kerr, S. | 1975 | On the folly of rewarding A, while hoping for B | *Academy of Management Journal*, 18(4), 769ff. | Theory / Essay | `https://doi.org/10.5465/255378` | `[METADATA-ONLY]` | Exact AOM DOI and start page verified; end page truncated in retrieved snippet so omitted. |
| OB-13 | Jenkins, G. D., Jr., Mitra, A., Gupta, N., & Shaw, J. D. | 1998 | Are financial incentives related to performance? A meta-analytic review of empirical research | *Journal of Applied Psychology*, 83(5), 777–787 | Meta-analysis | `https://doi.org/10.1037/0021-9010.83.5.777` | `[ABSTRACT-ONLY]` | DOI and abstract verified via Deakin/PolyU repository (`k = 39` studies, 47 relationships, `ρ̂ = +.34` quantity, null quality). |
| OB-14 | Weibel, A., Rost, K., & Osterloh, M. | 2010 | Pay for performance in the public sector—Benefits and (hidden) costs | *Journal of Public Administration Research and Theory*, 20(2), 387ff. | Meta-analysis | `https://doi.org/10.1093/jopart/mup009` | `[METADATA-ONLY]` | Advance Access 2009 / print 2010 DOI verified; end page not in snippet; `δ = −.13` and non-reproduction cited via `OB-16`. |
| OB-15 | Cerasoli, C. P., Nicklin, J. M., & Ford, M. T. | 2014 | Intrinsic motivation and extrinsic incentives jointly predict performance: A 40-year meta-analysis | *Psychological Bulletin*, 140(4), 980–1008 | Meta-analysis | `https://doi.org/10.1037/a0035661` | `[METADATA-ONLY]` | Exact metadata and DOI verified; `r_obs = +.27 / +.21` quoted strictly as secondary-verified from `OB-16` Ovid excerpt. |
| OB-16 | Kim, J. H., Gerhart, B., & Fang, M. | 2022 | Do financial incentives help or harm performance in interesting tasks? | *Journal of Applied Psychology*, 107(1), 153–167 | Meta-analysis / Reproduction | `https://doi.org/10.1037/apl0000851` (PMID: `33705159`) | `[VERIFIED-LIVE]` | PubMed abstract browsed live + Ovid full-text excerpts verified (`K = 82`, `N = 7,987`, `δ = +.58` interesting / `+.52` non-interesting; corrected `OB-14` flip). |
| OB-17 | Klemperer, P. | 1995 | Competition when consumers have switching costs: An overview with applications to industrial organization, macroeconomics, and international trade | *The Review of Economic Studies*, 62(4), 515–539 | Review / Theory | `https://doi.org/10.2307/2298075` | `[ABSTRACT-ONLY]` | Exact Oxford/EconPapers metadata, DOI, and abstract verified. |
| OB-18 | Burnham, T. A., Frels, J. K., & Mahajan, V. | 2003 | Consumer switching costs: A typology, antecedents, and consequences | *Journal of the Academy of Marketing Science*, 31(2), 109–126 | Empirical / Typology | `https://doi.org/10.1177/0092070302250897` | `[METADATA-ONLY]` | Exact metadata and DOI verified via ResearchGate/Scilit; full stats not retrieved. |
| OB-19 | Pick, D., & Eisend, M. | 2014 | Buyers' perceived switching costs and switching: A meta-analytic assessment of their antecedents | *Journal of the Academy of Marketing Science*, 42(2), 186–204 | Meta-analysis | `https://doi.org/10.1007/s11747-013-0349-2` | `[ABSTRACT-ONLY]` | Springer DOI and full verbatim abstract verified (170 independent samples, 152 manuscripts; weak negative effect on switching). |
| OB-20 | Whitten, D., & Wakefield, R. L. | 2006 | Measuring switching costs in IT outsourcing services | *Journal of Strategic Information Systems*, 15, 219–248 | Empirical / Scale Dev | `https://mays.tamu.edu/wp-content/uploads/2023/08/CV-Dwayne-Whitten.pdf` (DOI unverified) | `[METADATA-ONLY]` | Metadata verified via author CV & citations; DOI omitted because ScienceDirect/DOI link was not retrieved live. |
| OB-21 | Bandiera, O., Prat, A., & Valletti, T. | 2009 | Active and passive waste in government spending: Evidence from a policy experiment | *American Economic Review*, 99(4), 1278–1308 | Archival / Natural Experiment | `https://doi.org/10.1257/aer.99.4.1278` | `[VERIFIED-LIVE]` | AEA article page browsed live (passive waste = 83% of total estimated waste in Italian public bodies). |
| OB-22 | Bosio, E., Djankov, S., Glaeser, E., & Shleifer, A. | 2022 | Public procurement in law and practice | *American Economic Review*, 112(4), 1091–1117 | Cross-Country Archival | `https://doi.org/10.1257/aer.20200738` | `[ABSTRACT-ONLY]` | AEA DOI and full verbatim abstract verified via search snippet (187 countries; laws help only low-capacity countries). |
| OB-23 | Coviello, D., Guglielmo, A., & Spagnolo, G. | 2018 | The effect of discretion on procurement performance | *Management Science*, 64(2), 715–738 | Archival / RDD | `https://doi.org/10.1287/mnsc.2016.2628` | `[ABSTRACT-ONLY]` | INFORMS DOI and verbatim abstract verified (Italian public works RDD; online 2017, print 2018). |
| OB-24 | Karjalainen, K., & van Raaij, E. M. | 2011 | An empirical test of contributing factors to different forms of maverick buying | *Journal of Purchasing and Supply Management*, 17(3), 185–197 | Empirical Survey | `https://doi.org/10.1016/j.pursup.2011.05.001` | `[ABSTRACT-ONLY]` | Elsevier DOI via Aalto Pure and verbatim abstract verified (Finnish government procurement; sanctions ineffective). |
| OB-25 | Brandon-Jones, A., & Carey, S. | 2011 | The impact of user-perceived e-procurement quality on system and contract compliance | *International Journal of Operations & Production Management*, 31, 274–296 | Empirical Survey | `https://doi.org/10.1108/01443571111111928` | `[VERIFIED-LIVE]` | Bath Pure accepted-version PDF excerpts verified (4 orgs; processing `β = .24`, spec `β = .13`, content `β = .28`). |
| OB-26 | Scharfstein, D. S., & Stein, J. C. | 1990 | Herd behavior and investment | *American Economic Review*, 80(3), 465–479 | Theory | `https://ideas.repec.org/a/aea/aecrev/v80y1990i3p465-79.html` (DOI unverified) | `[METADATA-ONLY]` | Verified via HBS & IDEAS/RePEc records; no DOI asserted as none returned live for original 1990 paper. |
| OB-27 | Holmstrom, B. | 1999 | Managerial incentive problems: A dynamic perspective | *The Review of Economic Studies*, 66(1), 169–182 | Theory | `https://doi.org/10.1111/1467-937X.00083` (NBER WP 6875: `https://doi.org/10.3386/w6875`) | `[ABSTRACT-ONLY]` | DOI and verbatim NBER abstract verified (originally published 1982). |
| OB-28 | Zwiebel, J. | 1995 | Corporate conservatism and relative compensation | *Journal of Political Economy*, 103(1), 1–25 | Theory | `https://doi.org/10.1086/261973` | `[ABSTRACT-ONLY]` | DOI and verbatim IDEAS/RePEc abstract verified. |
| OB-29 | Chevalier, J., & Ellison, G. | 1999 | Career concerns of mutual fund managers | *The Quarterly Journal of Economics*, 114(2), 389–432 | Archival / Empirical | `https://doi.org/10.1162/003355399556034` (NBER WP 6394: `https://doi.org/10.3386/w6394`) | `[ABSTRACT-ONLY]` | DOI and verbatim NBER abstract verified. |
| OB-30 | Prendergast, C., & Stole, L. | 1996 | Impetuous youngsters and jaded old-timers: Acquiring a reputation for learning | *Journal of Political Economy*, 104(6), 1105–1134 | Theory | `https://doi.org/10.1086/262055` | `[ABSTRACT-ONLY]` | DOI and verbatim IDEAS/RePEc abstract verified. |
| OB-31 | Webster, F. E., Jr., & Wind, Y. | 1972 | A general model for understanding organizational buying behavior | *Journal of Marketing*, 36(2), 12–19 | Theory / Framework | `https://doi.org/10.2307/1250972` | `[METADATA-ONLY]` | Exact citation and JSTOR DOI verified via search results. |
| OB-32 | Johnston, W. J., & Lewin, J. E. | 1996 | Organizational buying behavior: Toward an integrative framework | *Journal of Business Research*, 35(1), 1–15 | Review / Framework | `https://doi.org/10.1016/0148-2963(94)00077-8` | `[ABSTRACT-ONLY]` | DOI and abstract verified via Semantic Scholar / ResearchGate / IDEAS. |
| OB-33 | Cabanelas, P., Mora Cortez, R., & Charterina, J. | 2023 | The buying center concept as a milestone in industrial marketing: Review and research agenda | *Industrial Marketing Management*, 108, 65–78 | Systematic Review | `https://doi.org/10.1016/j.indmarman.2022.10.026` | `[ABSTRACT-ONLY]` | Exact SDU/UVigo repository metadata, DOI, and verbatim abstract verified. |
| OB-34 | Sah, R. K., & Stiglitz, J. E. | 1986 | The architecture of economic systems: Hierarchies and polyarchies | *American Economic Review*, 76(4), 716–727 | Theory | `https://www.jstor.org/stable/1806069` | `[METADATA-ONLY]` | Exact citation and JSTOR stable URL verified; no DOI asserted. |
| OB-35 | Markus, M. L. | 1983 | Power, politics, and MIS implementation | *Communications of the ACM*, 26(6), 430–444 | Case Study / Theory | `https://doi.org/10.1145/358141.358148` | `[METADATA-ONLY]` | Exact metadata, DOI, and interactionist definition verified via secondary peer-reviewed citations. |
| OB-36 | Lapointe, L., & Rivard, S. | 2005 | A multilevel model of resistance to information technology implementation | *MIS Quarterly*, 29(3), 461–492 | Longitudinal Multi-Case | `https://doi.org/10.2307/25148692` | `[ABSTRACT-ONLY]` | Exact MISQ publisher metadata (`misq.umn.edu`), DOI, and verbatim abstract excerpts verified. |
| OB-37 | Kim, H.-W., & Kankanhalli, A. | 2009 | Investigating user resistance to information systems implementation: A status quo bias perspective | *MIS Quarterly*, 33(3), 567–582 | Empirical Survey / Theory | `https://doi.org/10.2307/20650309` | `[METADATA-ONLY]` | Exact MISQ metadata and DOI verified; critique note derived from published IS research-note abstract in search results. |
| OB-38 | Dent, E. B., & Goldberg, S. G. | 1999 | Challenging "resistance to change" | *The Journal of Applied Behavioral Science*, 35, 25–41 | Theory / Critique | `https://www.semanticscholar.org/paper/Challenging-%E2%80%9CResistance-to-Change%E2%80%9D-Dent-Goldberg/48980d5b65ed04d0211418c37cf1cb2ad4c26964` (DOI unverified) | `[METADATA-ONLY]` | Verified exact title/venue/pages via Semantic Scholar & Emerald references; 1999 DOI omitted (not verified live). |
| OB-39 | Ford, J. D., Ford, L. W., & D'Amelio, A. | 2008 | Resistance to change: The rest of the story | *Academy of Management Review*, 33(2), 362–377 | Theory / Critique | `https://doi.org/10.5465/amr.2008.31193235` | `[ABSTRACT-ONLY]` | Exact AOM metadata, DOI, and verbatim abstract verified. |
| OB-40 | Milgrom, P. R. | 1988 | Employment contracts, influence activities, and efficient organization design | *Journal of Political Economy*, 96(1), 42–60 | Theory | `https://doi.org/10.1086/261523` | `[ABSTRACT-ONLY]` | DOI and verbatim IDEAS/RePEc abstract verified. |
| OB-41 | Oreg, S. | 2006 | Personality, context, and resistance to organizational change | *European Journal of Work and Organizational Psychology*, 15(1), 73–101 | Empirical Survey | `https://doi.org/10.1080/13594320500451247` | `[METADATA-ONLY]` | Exact citation and Taylor & Francis DOI verified via HUJI profile & publisher record. |
| OB-42 | Williamson, O. E. | 1979 | Transaction-cost economics: The governance of contractual relations | *The Journal of Law and Economics*, 22(2), 233–261 | Theory | `https://doi.org/10.1086/466942` | `[METADATA-ONLY]` | Exact metadata and DOI verified via University of Chicago / library records. |
| OB-43 | Grossman, S. J., & Hart, O. D. | 1986 | The costs and benefits of ownership: A theory of vertical and lateral integration | *Journal of Political Economy*, 94(4), 691–719 | Theory | `https://doi.org/10.1086/261404` | `[METADATA-ONLY]` | Exact metadata and DOI verified via Harvard Dash / IDEAS / library records. |
| OB-44 | Geyskens, I., Steenkamp, J.-B. E. M., & Kumar, N. | 2006 | Make, buy, or ally: A transaction cost theory meta-analysis | *Academy of Management Journal*, 49(3), 519–543 | Meta-analysis | `https://doi.org/10.5465/AMJ.2006.21794670` | `[VERIFIED-LIVE]` | SMU InK repository metadata + UIUC PDF excerpts verified (557 correlations, 200 studies, 209 independent samples). |
| OB-45 | David, R. J., & Han, S.-K. | 2004 | A systematic assessment of the empirical support for transaction cost economics | *Strategic Management Journal*, 25(1), 39–58 | Systematic Assessment | `https://doi.org/10.1002/smj.359` | `[VERIFIED-LIVE]` | McGill PDF excerpts verified (63 studies; 24% uncertainty tests supported / 16% opposite; 13/30 interaction; 45% direct TC). |
| OB-46 | Macher, J. T., & Richman, B. D. | 2008 | Transaction cost economics: An assessment of empirical research in the social sciences | *Business and Politics*, 10(1), 1–63 | Review / Assessment | `https://doi.org/10.2202/1469-3569.1210` | `[ABSTRACT-ONLY]` | Duke Law Scholarship / Cambridge Core metadata, DOI, and verbatim abstract verified. |
| OB-47 | Lacity, M. C., Khan, S., Yan, A., & Willcocks, L. P. | 2010 | A review of the IT outsourcing empirical literature and future research directions | *Journal of Information Technology*, 25(4), 395–433 | Systematic Review | `https://doi.org/10.1057/jit.2010.21` | `[METADATA-ONLY]` | Exact AIS eLibrary metadata and DOI verified; full text tables not inspected. |

### Verification Summary Counts
- **`[VERIFIED-LIVE]`**: **6** (`OB-07`, `OB-16`, `OB-21`, `OB-25`, `OB-44`, `OB-45`)
- **`[ABSTRACT-ONLY]`**: **21** (`OB-03`, `OB-04`, `OB-06`, `OB-08`, `OB-09`, `OB-13`, `OB-17`, `OB-19`, `OB-22`, `OB-23`, `OB-24`, `OB-27`, `OB-28`, `OB-29`, `OB-30`, `OB-32`, `OB-33`, `OB-36`, `OB-39`, `OB-40`, `OB-46`)
- **`[METADATA-ONLY]`**: **20** (`OB-01`, `OB-02`, `OB-05`, `OB-10`, `OB-11`, `OB-12`, `OB-14`, `OB-15`, `OB-18`, `OB-20`, `OB-26`, `OB-31`, `OB-34`, `OB-35`, `OB-37`, `OB-38`, `OB-41`, `OB-42`, `OB-43`, `OB-47`)
- **`[UNVERIFIED-DO-NOT-TRUST]` (excluded from register)**: **1** (legacy `buyer-decisions.md` DOI `10.1111/j.1540-5414.2006.00138.x`, not resolved live during this session).
- **Total unique verified sources in register**: **47**
