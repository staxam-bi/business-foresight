# BF-DMI-01 — Counterexamples, Contradictions & Excluded-Case Lessons (Public Cohort Only)

**Audit Date (UTC):** `2026-12-30`  
**Scope:** Strictly the **18 verified public cases** (`DMI-C1-01` through `DMI-C8-02`) and **14 excluded candidates** documented in `public-case-register.md`.  
**Integrity Constraint:** Facts and documented figures are strictly separated from inference. Every numerical claim reproduces only figures explicitly documented in the public register (with currency, period, and source caveats). Unverified narratives, private data, holdout identifiers, and repository runtime changes are excluded.

---

## 1. Purpose & Taxonomy

This catalogue stress-tests the public DMI-01 evidence base against **18 naive purchasing heuristics, oversimplified narratives, reversals, internal data discrepancies, and opposing public-case pairs**. It serves as a guardrail against deriving brittle, unconditional decision rules from curated success stories.

| Failure Pattern | Counterexample IDs | Core Lesson |
|---|---|---|
| **AI & Automation Overstatement** | `CE-01`, `CE-02`, `CE-12` | Deflection/throughput gains do not equal eliminated spend, unilateral scaling, or universally positive automation ROI. |
| **Opposing Platform / Sourcing Pairs** | `CE-04`, `CE-05`, `CE-06`, `CE-08`, `CE-09`, `CE-10` | For nearly every famous strategic choice (OSS, cloud exit, insourcing, COTS, consolidation, big-bang), the public cohort contains an explicit failure, reversal, or counter-case. |
| **Binary Framing & Reversals** | `CE-07`, `CE-17`, `CE-18` | Real organizational choices are frequently hybrid, multi-layered, staged, and subject to coalition or policy flip-flops. |
| **Procurement, Political & Hold-Up Overrides** | `CE-03`, `CE-11`, `CE-14` | Lowest price, sunk capex, and positive NPV do not deterministically dictate awards or launches. |
| **Measurement, Accounting & Attribution Traps** | `CE-13`, `CE-15`, `CE-16` | Headline savings, public trigger stories, and nominal outsourcing risk transfers routinely misstate audited reality. |

---

## 2. Counterexample Catalogue (`CE-01` to `CE-18`)

### `CE-01` — AI Customer-Service Substitution vs. Audited Total Function Cost & Enterprise SaaS Reality (`DMI-C7-01`)

- **Naive assumption challenged:** *"Generative AI customer-service automation eliminates support headcount and total support spend—and lets enterprises simply replace core SaaS systems like Salesforce and Workday with LLMs."*
- **Exact opposing case evidence (documented numbers only):**
  - **Klarna Group plc (`DMI-C7-01`, Tier 1 SEC Form F-1 Mar 14, 2025 & Form 20-F signed Feb 26, 2026):**
    - While Klarna's OpenAI assistant handled **80% of customer service chats** in FY2025 (`31M` cumulative conversations) and management claimed counterfactual savings rising from **`$40M` projected (Feb 2024 PR)** → **`~$39M` / `"over 800 full-time agents"` (F-1)** → **`~$59M` / `"over 850 full-time agents"` (FY2025 20-F)** (while also retaining `"over 700 full-time agents"` / `$39M` in a 2024-rebased passage), its **audited `Customer service and operations` expense actually rose `+2% YoY` in FY2025**: **`$240M` (FY2023) → `$203M` (FY2024, −$37M / −15.4% YoY) → `$207M` (FY2025, +$4M / +2% YoY)**.
    - Secondary analysis cited in the register notes that dollar reductions started *before* the Feb 2024 AI launch (`$287M` in 2022 → `$240M` in 2023).
    - In **May 2025**, Klarna launched a flexible remote human-agent pilot (`"Uber-type"` setup) and codified a **`"dual-track approach"`** in its FY2025 Form 20-F (*"certain consumers may nevertheless prefer to interact with human representatives"*).
    - Internal FTEs fell continuously from **`5,527` (Dec 2022) → `4,352` (Dec 2023) → `3,422` (Dec 2024) → `2,831` (Dec 2025)**—so the `"700–850 agents"` headline measured **counterfactual chat/call deflection equivalents**, not fired internal FTEs who were later mass-rehired.
    - **Salesforce / Workday claim:** **Zero mentions** of `Salesforce`, `Workday`, or `Deel` appear in either the March 2025 Form F-1 or the February 2026 Form 20-F. Secondary reporting (Mar 2025 *TechCrunch*) clarified Klarna built an internal data/interface layer (`Neo4j` + `Cursor`) while adopting *other SaaS* (reportedly `Deel` for HR).
- **Alternative rational explanation:** AI created genuine **operating leverage relative to revenue**—revenue rose `+25% YoY` (`$2,811M` FY2024 → `$3,509M` FY2025), cutting `Customer service and operations` from **`10.5%` of revenue (2023) → `7.2%` (2024) → `5.9%` (2025)**. Keeping a human dual-track while scaling AI optimizes **cost per transaction and trust on complex disputes**, rather than pursuing zero human spend.
- **What disconfirms overgeneralization:** Total audited support dollars still increased (`$203M → $207M`); LLM inference fees, BPO costs, and pilot agent costs are not disaggregated; and no SEC filing substantiates a pure-AI elimination of core systems of record (`Salesforce`/`Workday`).

---

### `CE-02` — "AI-First" Mandates & Usage Quotas vs. Partial Walk-Back, Margin Dip & Defect Rates (`DMI-C7-02`, paired with `DMI-C7-01`)

- **Naive assumption challenged:** *"Top-down 'AI-first' mandates and performance-review AI-usage quotas scale unilaterally across organizations, cut total headcount, and expand gross margins immediately."*
- **Exact opposing case evidence (documented numbers only):**
  - **Duolingo, Inc. (`DMI-C7-02`, Tier 1 FY2025 Form 10-K signed Feb 26, 2026 & Q1 2026 Shareholder Letter):**
    - Output surged **11.4×**: `148` new CEFR A1–A2 courses in `<1 yr`; quarterly course units jumped from **`1,800` (2024) → `7,100` (2025) → `20,500` (Q1 2026)**.
    - **Yet full-time headcount *grew***, from **`~830` (2024) → `>900` FTEs (Dec 31, 2025)**—the substitution targeted variable *external contractors*, not FTE layoffs.
    - **Gross margin slightly *compressed*** in FY2025: **`72.8%` (FY2024) → `72.2%` (FY2025)** (`$544,379K / $748,024K` vs. `$749,457K / $1,037,589K`), with the 10-K explicitly citing AI/hosting costs inside cost of revenues.
    - **Dollar contractor-spend savings:** **`Not publicly disclosed`** anywhere in the Form 10-K, Q1 2026 letter, or IR releases.
    - **Defect/quality reality:** CEO Luis von Ahn publicly acknowledged (Oct 2026 reporting) that roughly **`~20%` of `~1,000` AI-generated short stories per language** can be unusable / `"pure slop"`, requiring expert QA filtering.
    - **Policy walk-back (April 2026):** After internal employee feedback (*"use AI for AI's sake"*) and consumer backlash, Duolingo **dropped AI usage from formal employee performance reviews** (while retaining contractor substitution and AI fluency in hiring).
  - *Echoed in `DMI-C7-01` (Klarna):* CEO acknowledged cost had become *"a too predominant evaluation factor"*, triggering the May 2025 dual-track human correction.
- **Alternative rational explanation:** Retaining FTEs and paying AI inference costs while automating base-tier A1–A2 content was a **throughput-expansion play** (addressing a multi-decade content bottleneck toward 100M DAUs), not a pure headcount-cutting exercise. Removing the review metric corrected Goodhart's Law gaming while preserving actual productive AI adoption.
- **What disconfirms overgeneralization:** Missing audited contractor-spend deltas, gross-margin compression (`−0.6 pp`), confounding `"shared content"` template architecture, `~20%` unusable-draft rates, and the formal April 2026 rollback of AI-usage performance scoring.

---

### `CE-03` — "Lowest Price Always Wins Public Tenders" vs. Documented Higher-Priced Awards (`DMI-C3-01`, `DMI-C3-02`, vs. excluded negative control `EX-B-03`)

- **Naive assumption challenged:** *"Public-sector procurement rules force buyers to award contracts solely to the lowest headline bidder."*
- **Exact opposing case evidence (documented numbers only):**
  - **State of Maine, Dept. of Marine Resources (`DMI-C3-01`, Tier 1 32-page Selection Package PDF, `RFP# 202005084`, Sep 3, 2020):**
    - `6` engineering bids (`$158,994`–`$392,916` USD). Evaluators gave non-price criteria **`75%` weight** vs. **`25%` for price**.
    - Lowest bidder Acadia Civil Works (`ACW`) bid **`$148,994` base**, omitting mandatory Farwell Dam technical fishway design; evaluators normalized scope by adding `$10,000` (item 1.4.1B) → **`$158,994`** (`93/100` total: 23+45+25).
    - DMR **split the award** and assigned the two critical-path Lisbon dams (Farwell and Upper/Town) to **2nd-lowest bidder Inter-Fluve (`$198,835`, `+$39,841` or `+25.06%` above normalized ACW)**, scoring **`92/100`** (`49/50` Proposed Services vs. ACW's `45/50`). ACW had proposed delivering Farwell final designs in June/July 2021 instead of January 2021 (**`5–6 month` schedule slip**).
  - **City of Newark, Delaware (`DMI-C3-02`, Tier 1 signed memo & 4–0 Council vote minutes, `RFP 17-05`, Oct 31 / Nov 13, 2017):**
    - `6` sealed two-envelope bids (technical proposals scored *blinded* before opening price envelopes).
    - Awarded to **CliftonLarsonAllen (`$57,650/yr`: `$53,900` fin. audit + `$3,750` Single Audit; `457` tech pts / `91` avg)** — **`+$1,775/yr` (`+3.18%`; `+$5,325` over 3-yr base)** above lowest combined bidder **Zelenkofske Axelrod (`$55,875/yr`; `387` pts / `77` avg)**, and **`+$2,900/yr` (`+5.69%`)** above lowest financial-audit bidder **SB & Company (`$51,000/yr` fin. audit)**.
    - Crucially, headline low-bidder SB & Company priced its A-133 Single Audit at **`$9,273/yr`** (`2.5×` CLA's `$3,750`), making SB **`$60,273/yr` combined (`+$2,623/yr` *more expensive* than CLA)**.
  - *Boundary check from excluded negative control `EX-B-03` (USACE `Facility Services Management, Inc.`, GAO `B-420102.3`):* Public agencies do **not** pay arbitrarily large premiums either — USACE *declined* a **`$12M`** premium for a higher-rated proposal and awarded to the lower-priced bidder.
- **Alternative rational explanation:** In asymmetric-consequence work (dam-permitting deadlines; municipal bond/audit compliance with `$31.5M` cash balance where `$1,775/yr` = `0.0056%`), normalizing omitted scope items and paying a bounded premium to avoid delay/compliance failure is expected-value minimizing.
- **What disconfirms overgeneralization:** Both `DMI-C3-01` and `DMI-C3-02` stayed inside budget expectations (`~$200K` implied ceiling in Maine; `$60,000` FY2018 budget line in Newark), split/bounded the premium, and coexist with negative controls (`EX-B-03`) where large premiums are rejected.

---

### `CE-04` — "Free / Open-Source Software Always Beats Microsoft" vs. Munich Reversal & Incomplete Exits (`DMI-C6-03` vs. `DMI-C2-02`, `DMI-C4-02`, `DMI-C2-01`)

- **Naive assumption challenged:** *"Eliminating proprietary license fees by switching an enterprise desktop fleet to Linux and LibreOffice universally lowers TCO and achieves clean, permanent Microsoft exit."*
- **Exact opposing case evidence (documented numbers only):**
  - **Pro-OSS side (`DMI-C2-02` French Gendarmerie Nationale, Tier 2 EC OSOR 2009–2019 + 2026 press):** Sustained `GendBuntu` for **18+ years** across **`103,164` PCs (`97%` of estate, Jun 2024)**; reported **`EUR €0`** dedicated 2008 migration budget, **`40%` lower TCO** (2013), and **`35%` less IT management time** (2019). *Yet* early 2009 savings estimates (`~€7M/yr`) diverged `3.5×` from later licensing-savings reports (`~€2M/yr`), with **zero independent *Cour des Comptes* audit**, and **`~3%` of workstations** remain non-Linux.
  - **Partial/costly OSS exit (`DMI-C4-02` State of Schleswig-Holstein, Tier 1 releases + Tier 4 `l0g.fr` transcription of Landtag PDFs):** Completed **`>40,000` / `"fast 44.000"`** admin mailboxes (Oct 2025) + **`36,340` teacher accounts** (Dec 2026) + **`~80%` LibreOffice** (Dec 2025). *Yet*: **`~20%` of non-tax admin seats still retain MS Office** for specialist apps (*Fachverfahren*, even buying `5` extra Excel licenses for `SIB-Bauwerke` per `20/3911` snippet); `>€15M` avoided renewal (period unstated!) came alongside **`~€20.00M`** in actual 2024–Sep 2026 spending on *just two projects* (`LibreOffice` `€2.748M` + `Open-Xchange` `€17.2513M`), plus `€9M` planned 2026 investment and unrecorded internal staff hours; forecast **`>€5M/yr` recurring net savings** is deferred to **no later than 2030**.
  - **Hybrid pivot (`DMI-C2-01` CERN MAlt, Tier 2 CERN & EC OSOR):** Facing a **`>10×` Microsoft license hike** (revoked academic status, Mar 2019) across `~40,000` mail accounts (`~60 TB`), CERN hired `6` fellows to evaluate `37` products and dropped non-core Facebook Workplace (`~150` WAU) to Mattermost. *Yet* by Jan 2022 closeout, CERN explicitly reframed MAlt away from wholesale Microsoft replacement toward *"rationalise licenses, identify alternative software where appropriate and negotiate improved licensing deals."*
  - **Direct reversal (`DMI-C6-03` City of Munich, Tier 2 EU OSOR 2024 + Tier 3 2017 reports):** After running custom `LiMux` from 2006 (`>14,800` PCs by Dec 2013), Munich **voted in 2017 to return `~29,000` PCs to Windows 10** at an approved budget of **`€49.3M` (`~$58.8M` USD)**, stretching past its 2020 target into 2022–2023. (City council claimed `€11M–€11.7M` 2004–2013 savings vs. HP/Microsoft's competing `€60.6M` LiMux cost study.)
- **Alternative rational explanation:** Context explains divergence without assuming ideology: **GendBuntu** expanded from **`10K`→`103K` greenfield seats** under centralized military-police command and moved web/app layer *first* (2004–2007). **Schleswig-Holstein** prioritizes digital sovereignty with a public IT operator (`Dataport`). **Munich** built a *custom* distro, stayed stuck in a **permanent dual-OS state** (mandatory Windows-only federal apps), and experienced `it@M` organizational defects (2016 Accenture finding) plus electoral turnover.
- **What disconfirms overgeneralization:** Unaudited self-reported TCO in GendBuntu, unrecorded internal labor hours in Schleswig-Holstein, undisclosed Kopano-vs-Exchange outcome at CERN, and Munich's **own 2020 Green–SPD pivot back toward OS-neutral web apps** (without re-attempting desktop Linux).

---

### `CE-05` — "Cloud/SaaS Always Beats Owning Infrastructure" — and Its Inverse, "Cloud Exit Always Saves Money" (`DMI-C1-03`, `DMI-C4-01` vs. `DMI-C1-02`, `DMI-C6-01`)

- **Naive assumption challenged:** *"Hyperscaler cloud/SaaS is universally cheaper and simpler than owning hardware"* — OR the symmetric hype: *"Repatriating off AWS universally delivers massive net savings."*
- **Exact opposing case evidence (documented numbers only):**
  - **Cases refuting "always stay in cloud/SaaS":**
    - **Dropbox (`DMI-C1-03`, Tier 1 SEC Form S-1 2018):** Migrated **`>90%`** of user data (`500PB+` → `>1EB`) from Amazon S3 to custom `Magic Pocket`. 2016 AWS bill fell **`−$92.5M`**, yielding **`$39.5M` net 2016** + **`$35.1M` net 2017** = **`$74.6M` two-year net Infrastructure Optimization savings**; gross margin climbed **`32.5%` (2015) → `53.8%` (2016) → `66.7%` (2017)** (`rev $603.8M → $1,106.8M`).
    - **37signals (`DMI-C4-01`, Tier 2 CTO disclosures — *high bias flagged*):** Reported cloud spend dropping **`~$3.2M/yr` (2022) → `~$1.3M/yr` (2024, S3 only)** after `~$700K` Dell capex; scheduled June 30, 2025 S3 exit onto `~$1.5M` Pure Storage (`+ <$1M` 5-yr support) to avoid a **`$5,000/day`** overrun cliff, claiming **`"well over $10M"` over 5 years**.
  - **Counter-evidence *inside* those same cloud exits:**
    - Dropbox **kept `~10%` on AWS** (Europe/edge), bundled **inactive-user data deletion** into the `$74.6M` line, omitted standalone R&D payroll, and still faces day-two custom-storage debt **10+ years later** (2025–2026 fragmentation incident forcing an Apr 2026 compaction rewrite).
    - 37signals **already paid `~$60K/mo` (`~$720K/yr`)** for `8` over-provisioned Deft colocation racks and an existing ops team, benefited from AWS's March 2024 **`$0` exit-egress** policy, omitted CTO/ops labor hours (`6` weeks Kamal v1 + `6` months migration), compared against **unoptimized managed services** (no EDP/Graviton counterfactual), carries **high Kamal-promotion bias**, and lacked a post-June-30-2025 primary AWS-deletion confirmation receipt as of Dec 30, 2026.
  - **Opposing cases leaning *toward* cloud/managed/SaaS:**
    - **Monzo (`DMI-C1-02`):** Runs applications **solely in AWS**, carving out *only* its accredited Faster Payments Gateway onto `2` physical DCs (`4` HSMs, `6` SSDs/DC) — explicitly noting *"current deployment process for the data centre is also a bit cumbersome."*
    - **UW System (`DMI-C6-01`):** Consolidated *away* from legacy on-prem/fragmented PeopleSoft *onto* cloud SaaS **Workday** (`$59M` 10-yr MSA + `$2.3M` amendment).
- **Alternative rational explanation:** Workload shape and existing assets govern equilibrium. Predictable, single-workload exabyte storage (Dropbox) or stable Rails apps with spare pre-paid racks (37signals) capture hyperscaler margin; bursty, regulated, multi-region, or non-ops-heavy organizations (Monzo core; UW System ERP) capture agility or standardization from cloud/SaaS.
- **What disconfirms overgeneralization:** Hybrid boundaries persist (`90/10` at Dropbox; AWS-plus-FPS-DC at Monzo), cloud-exit savings lack clean in-cloud optimization counterfactuals, and `37signals` figures remain unaudited.

---

### `CE-06` — "Bundled IT Outsourcing Always Controls Cost" vs. Insourcing — Bounded by Unaudited Insourcing Failure (`DMI-C1-01` vs. `DMI-C5-02`)

- **Naive assumption challenged:** *"Large agencies must stay inside bundled prime-contractor IT outsourcing contracts because insourcing always fails and blows budgets."* (And the inverse: *"Exiting a vendor to build in-house automatically succeeds."*)
- **Exact opposing case evidence (documented numbers only):**
  - **Successful insourcing (`DMI-C1-01` UK DVLA, Tier 1 GOV.UK Annual Reports 2015–16 & 2016–17):** Exited a **`~£230M/yr`** bundled `PACT` outsourcing contract (`IBM/Concentrix` & `Fujitsu`) at natural expiry (Sep 2015), taking **`400+` IT roles**, **`300` contracts** (`>60%` hardware/software contracts later eliminated), and **`600` tools** in-house. Statutory total expenditure fell **`£34M YoY`** (`£485M` FY15–16 → `£451M` FY16–17), digital take-up rose **`74.8%` (Mar 2014) → `96.2%` (Mar 2017)**, and core uptime hit **`99.9%`** (vs. `99.5%` target).
  - **Disastrous insourcing (`DMI-C5-02` BBC `DMI`, Tier 1 NAO 2014/2016 & UK Parliament PAC `HC 985`):** After terminating Siemens (Jul 2009), the BBC took `DMI` **in-house in Sep 2009 *without assessing value for money or risks against alternatives***. By Oct 2012, **`506` of `590` SIT tests** were incomplete (`11%` passed). Cancelled May 2013 with **`£125.9M` gross spend − `£27.5M` Siemens settlement = `£98.4M` net write-off**.
- **Alternative rational explanation:** DVLA insourced **mature, running operations** at contract expiry using a **co-located Swansea TUPE workforce (`>300` transferred)**, 2-year lead time, and emergency standby team. BBC insourced an **incomplete, poorly specified greenfield build** lacking a single Senior Responsible Owner (`SRO`).
- **What disconfirms overgeneralization:** DVLA lacks an independent NAO audit isolating `PACT` exit savings from concurrent policy reforms (paper tax-disc abolition in Oct 2014) or a counterfactual `SIAM`/tower re-bid, and its one-time exit budget is undisclosed.

---

### `CE-07` — "Buy vs. Build Is a One-Time, Permanent Binary Choice" (`DMI-C1-02`, `DMI-C6-02`)

- **Naive assumption challenged:** *"An organization picks either 'Buy' or 'Build' once at design time, and that choice permanently defines its architecture."*
- **Exact opposing case evidence (documented numbers only):**
  - **Monzo Bank (`DMI-C1-02`, Tier 2 engineering/incident posts):** Deliberately **split and sequenced** the stack: in **2017**, it *built* its FPS Processor and Mastercard processor while *buying/outsourcing* the FPS Gateway; in **2018–2019**, after outgrowing active-standby operational limits (`~15-min` manual failover) and raising `£218M` (`£105M` FY19 + `£113M` post-year-end), it *built* an in-house active-active Go-monolith gateway (cutover Nov 2, 2019). Customer count grew **`1.6M` (FY19) → `3.9M` (FY20)** with `713` employees FY19.
  - **Southwest Airlines (`DMI-C6-02`, Tier 1 SEC 10-Ks):** Built domestic growth on incumbent **Sabre** PSS, launched international flights on **Amadeus Altéa** (2014), replaced Sabre PSS across `101` airports / `9` countries (May 9, 2017), and *later re-entered* Sabre's **GDS** corporate booking channel in **July 2021**—decoupling *system-of-record* from *distribution channel*.
- **Alternative rational explanation:** Optimal sourcing shifts along the **scale-and-capability curve**: buying the accredited boundary layer initially accelerates time to market and safe domain learning; building later removes black-box operational ceilings once scale, capital, and internal expertise cross threshold.
- **What disconfirms overgeneralization:** Monzo discloses **zero direct financial figures** (vendor fees vs. build/HSM/DC TCO) and documents no RFP against alternative active-active third-party gateways—so this case proves operational sequencing, not universal TCO superiority of building.

---

### `CE-08` — "A Failed Internal Build Proves Buying a COTS Platform Works Smoothly" (`DMI-C5-01`, contrasted with `DMI-C5-02`)

- **Naive assumption challenged:** *"Once custom internal development fails, purchasing an established commercial off-the-shelf (COTS) platform guarantees predictable cost, schedule, and smooth adoption."*
- **Exact opposing case evidence (documented numbers only):**
  - **U.S. Dept. of Veterans Affairs (`DMI-C5-01`, Tier 1 GAO-18-208, GAO-25-106874, GAO-27-109529):**
    - Prior internal modernization obligations (`FY2011–FY2016`): **`$1.1B`** (`$224M` `iEHR` + `$880M` `VistA Evolution` across `783` contract actions / `138` contractors).
    - Pivoted via sole-source `FAR 6.302-7` exception to commercial **Cerner Millennium (`Oracle Health`)** (`May 2018` initial **10-year `$10B` contract ceiling**; `$782M` initial appropriation).
    - **Post-purchase escalation:** Lifecycle cost estimates surged to **`$49.8B` (2022 IDA estimate: `$32.7B` impl. + `$17.1B` sustain.)** and **`$56.5B` (Feb 2026 VA estimate: `$37.2B` impl. through 2031 + `$11.3B` 10-yr sustain. + `$8B` additional)**, with average **`~$65M/site`** implementation cost and the contract ceiling raised to **nearly `$27B` (Aug 2026)**.
    - **Pause & rework:** Rolled out to `5` sites, **paused April 2023** (~20+ months until Dec 20, 2024 restart; `13` sites deployed in 2026), required **`1,500+` configuration changes** (by Jun 2024) with **`~1,800` unresolved CRs** (Feb 2025). As of Sep 2024, **`75%` (`1,247` of `1,670`)** of surveyed users disagreed or strongly disagreed the COTS EHR made them as efficient as possible. **`11` of `18` GAO recommendations** remained not fully implemented (Nov 2026).
  - **BBC (`DMI-C5-02`, Tier 1 NAO May 2016):** After cancelling monolithic `DMI` (`£98.4M` write-off), the BBC chose **modular mixed procurement + in-house** (`End-to-End Digital`, plus divisional tools like BBC Wales `Dalet Galaxy`; Accenture estimated archive DB replacement alone at **`$6.8M–$10.4M` / `£4.3M–£6.5M`**). *Yet* even modularization was flagged by NAO (May 2016): *"it was not clear from the documentation what the overall accountability for the project encompassed."*
- **Alternative rational explanation:** VA prioritized **cross-agency interoperability with DoD (`MHS GENESIS`)** over competitive vetting of VA clinical fit (e.g., Epic vs. Cerner vs. cloud-modernized `VistA`). Bypassing competition eliminated price tension and upfront requirements scoping—so COTS *transferred* risk from bespoke coding to mega-vendor lock-in and enterprise change management.
- **What disconfirms overgeneralization:** News media routinely conflate VA's `$10B` 10-year contract ceiling with `$49.8B–$56.5B` 13–28-year lifecycle estimates (including internal VA costs and sustainment), and post-2026 satisfaction data for the 13 newly deployed sites is not yet complete.

---

### `CE-09` — "Consolidating onto Modern Cloud ERP Automatically Eliminates Legacy Friction" (`DMI-C6-01`, plus internal cancellation control)

- **Naive assumption challenged:** *"Moving fragmented legacy on-premises systems onto a single leading cloud ERP platform executes cleanly on schedule and quickly yields measurable TCO savings."*
- **Exact opposing case evidence (documented numbers only):**
  - **University of Wisconsin System (`DMI-C6-01`, Tier 1 Board of Regents records 2021–2025):**
    - Consolidated `13` universities (`>164,000` students; `$6.564B` FY21–22 budget; **`10` of `13` campuses** in structural FY2024 deficit) from PeopleSoft/legacy campus apps onto **Workday** (`ATP` authorized budget **`$212M`**, Oct 8, 2020; **`$59M`** 10-yr Workday MSA, Jul 8, 2021; **`+$2.3M`** amendment, Jul 6, 2023).
    - **Friction & rework:** Go-live slipped **12 months** (Jul 2024 → Jul 2025), driving **`+$8,772,439`** (`50,349` extra billable hours) on Huron's implementation contract (NTE **`$47,194,351.70`**), plus two supplemental staff-augmentation ceilings (**`$5M` each** for Avaap USA & Strata). Pre-planning hit **`$10.6M+`** prior to Board approval (2020 LAB audit cited via *Tone Madison*). As of Jan 24, 2025, **`832` Critical/High defects** were logged (`783` / `94%` resolved ahead of launch).
    - **Selectivity control inside UW itself:** In 2022, UW *cancelled* a separate **Unified Identity and Collaboration** consolidation project after pre-planning showed *"significantly more disruption and higher costs than anticipated."*
- **Alternative rational explanation:** Under structural deficits and public-sector hiring bottlenecks, central leadership traded internal staffing deficits for external SI consulting hours and standardized onto a cooperative NASPO ValuePoint contract to force multi-campus administrative reform.
- **What disconfirms overgeneralization:** Baseline legacy IT spend (`$11.4M–$21.1M/yr`) was a consultant-supplied estimate lacking documentation (per LAB), reassigned internal staff labor is excluded from RPD 25-4 project budgets, and post-July-2025 audited TCO savings are not yet available.

---

### `CE-10` — "Simultaneous 'Big-Bang' Cutover Is Better Than Perimeter-First / Phased Migration" (`DMI-C6-01` vs. `DMI-C6-02`, `DMI-C2-02`, `DMI-C4-02`)

- **Naive assumption challenged:** *"Launching a new enterprise platform everywhere at once delivers faster, cleaner systemwide value than staged or perimeter-first migration."*
- **Exact opposing case evidence (documented numbers only):**
  - **Simultaneous big-bang (`DMI-C6-01` UW System):** Originally contemplated UW–Madison first, then revised in mid-2021 to **simultaneous 13-campus go-live** → coincided with a **12-month slip** (Jul 2024 → Jul 2025), **`+$8.77M`** Huron change order, **`832` Critical/High defects** pre-launch, and temporary reporting disruption post-launch.
  - **Perimeter-first / phased (`DMI-C6-02` Southwest Airlines & `DMI-C2-02` GendBuntu):**
    - Southwest deployed **Amadeus Altéa** on its *small international perimeter* first (**`$226M`** foreign revenue vs. **`$18.4B`** domestic in FY2014) in Jan/Jul 2014 *before* selecting Altéa in May 2014 to replace domestic Sabre across **`101` airports / `9` countries** over **3 years** (`>1,500` joint team, clean May 9, 2017 cutover).
    - GendBuntu spent **4 years (`2004–2007`)** swapping apps *before* touching the desktop OS in **2008**, riding hardware refresh cycles to reach **`97%`** (`103,164` PCs) with zero catastrophic cutover documented.
  - *Nuance — when a fast cutover DOES work:* Schleswig-Holstein (`DMI-C4-02`) migrated **`36,340` teacher email accounts** (`9 TB`, `28M` emails) in **`<24 hours`** (Dec 14, 2026; only `255` accounts / `~0.7%` needing minor follow-up) — but **only** after years of backend preparation and an earlier **`>40,000`–`44,000` admin mailbox cutover** had already proven the exact Open-Xchange target.
- **Alternative rational explanation:** Simultaneous cutover may still be defensible when cross-unit interdependencies (like shared chart-of-accounts / consolidated payroll across 13 campuses in one legal system) make prolonged dual-ERP interfaces prohibitively complex or politically unfair to smaller units.
- **What disconfirms overgeneralization:** No controlled counterfactual proves UW's staggered alternative would have cost less overall, and Southwest's `$500M` EBIT target cannot be isolated post-2017 due to COVID-19.

---

### `CE-11` — "Positive NPV, Legal Approval, and Massive Sunk Investment Force Launch" (`DMI-C8-02`)

- **Naive assumption challenged:** *"Once a project clears statutory approval, installs over half a billion dollars of infrastructure, and demonstrates large fiscal and economic value, decision-makers cannot—and will not—halt it before launch."*
- **Exact opposing case evidence (documented numbers only):**
  - **New York State / MTA Congestion Pricing (`DMI-C8-02`, Tier 1 `governor.ny.gov`, `mta.info`, `osc.ny.gov`):**
    - On **June 5, 2024** — **`25` days before** the scheduled June 30, 2024 launch — Governor Kathy Hochul unilaterally ordered an **"indefinite pause"** despite the 2019 Traffic Mobility Act, June 2023 FHWA approval, and **`$500M–$507M`** in sunk roadside hardware (later *WSJ* cited up to `$700M` delay-period total incl. `$33M` hiring).
    - The pause left **`$15B`** in the MTA 2020–2024 Capital Plan unfunded (`~$1B/yr` target revenue) and risked lifting debt service to **`25.3%` of operating budget in 2033** without dedicated lockbox revenue (vs. `~15%` with lockbox, per NY Comptroller June 26, 2025).
    - **Natural-experiment counterfactual:** Revived **9 days post-election (Nov 14, 2024)** at **`$9` peak (`−40%`, phasing to `$12` in 2028–30 and `$15` in 2031)** and launched Jan 5, 2025. Year 1 delivered **`>$550M` net revenue** (above `$500M` target; `$518M` through Nov 2025), **`27M` fewer vehicles (`−11%`)**, morning crossing speeds **`+23%` avg** (Holland Tunnel **`+51%`**, Queensboro **`+29.3%`**, Williamsburg **`+28.3%`**, Lincoln Tunnel **`+24.7%`**), CRZ crashes **`−7%`**, injuries **`−8%`**, Cornell PM2.5 **`−22%`**, NYC sales tax **`+6.3%`**, and Broadway **`+23%` to `$1.9B`**.
- **Alternative rational explanation:** Under concentrated-payer vs. diffuse-beneficiary political asymmetry (suburban/outer-borough car commuters facing a salient `$15` fee vs. `6M+` daily transit riders), pausing pre-election and redesigning a **`$9` entry price** (`−40%`) may have acted as political **price-discovery / phasing** that preserved long-term durability—plus June 2024 carried genuine uncertainty around `>20%` Manhattan office vacancy and `10` pending anti-toll lawsuits.
- **What disconfirms overgeneralization:** Some Year-1 economic indicators (sales tax, Broadway, office leasing) are correlational rather than causal diff-in-diff estimates; federal revocation litigation (`MTA v. Duffy`) keeps post-2025 policy risk alive; and the `$9` vs. `$15` cut deferred roughly **`~$450M–$500M/yr`** in 2025–2027 relative to the original `$1B/yr` target.

---

### `CE-12` — "Full Automation Always Has Positive ROI and Is Blocked Only by Irrational Labor" (`DMI-C8-01`)

- **Naive assumption challenged:** *"Port/industrial automation always maximizes throughput and NPV—so blocking it through union contracts represents pure value destruction."*
- **Exact opposing case evidence (documented numbers only):**
  - **USMX & U.S. East/Gulf Coast Terminals / ILA (`DMI-C8-01`, Tier 1 `GAO-24-106498` + Tier 2 `2024 USMX Annual Report`):**
    - *Lockout evidence:* After a 3-day Oct 2024 strike (industry est. **`~$5B/day`** disruption), USMX accepted a 6-year Master Contract (through **Sep 30, 2030**) **banning fully automated terminals**, requiring **`≥1` human operator per machine**, and raising top straight-time wages **`62%` (`$39/hr` → `$63/hr`**, progression `6→4 yrs`). U.S. ports lag foreign peers: **`4` of `10` largest U.S. ports** vs. **`9` of `10` sampled foreign ports** deploy automated cargo-handling equipment.
    - *Contradicting the naive automation-ROI assumption inside the exact same GAO audit:* `GAO-24-106498` explicitly found **mixed empirical move productivity**—**two interviewed terminal operators (one domestic, one international)** reported that after several years, *"the automated equipment was still slower and less productive than the conventional equipment."* Moreover, stakeholders cited a **`2.5–3 million TEU`** annual minimum scale threshold for potential ROI, and many U.S. ports are import-gateway (ship-to-truck/rail) rather than transshipment hubs.
    - *Balanced upside noted:* Port of Virginia automated gates cut emissions **`≥20%` (2017–2022)**, and one USMX-highlighted RMG terminal doubled volume while *increasing* daily labor (`~600` → `~1,200` workers) and eliminating fatal crane-yard injuries (`2–3/mo` → `0`).
- **Alternative rational explanation:** Bargaining hold-up dominates the contract: with bipartisan political backing for a deal and `$5B/day` strike leverage, **short-run shutdown loss swamps discounted multi-year automation NPV**. Simultaneously, genuine brownfield/volume-threshold uncertainty means full automation is *not* unconditionally positive-NPV across all 36 East/Gulf Coast ports.
- **What disconfirms overgeneralization:** Comparable terminal-level audited ROI / cost-per-TEU data *"were not available"* to GAO; operators *did* retain a Technology Committee pathway for `"Operator Assisted Technology"` (semi-automation/OCR gates) rather than banning *all* technology.

---

### `CE-13` — "Headline Savings Equal Audited Net Realized Cash Savings" (Cross-Cohort Discrepancy Table)

- **Naive assumption challenged:** *"Reported 'savings' headlines in trade press, press releases, and blogs can be summed directly as verified net ROI."*
- **Exact opposing case evidence (documented numbers only — `8` distinct cases):**

| Case ID | Organization | Headline / Claimed Figure | Conflicting / Audited / Reconciled Baseline | Nature of Discrepancy |
|---|---|---|---|---|
| `DMI-C1-01` | UK DVLA | *Computer Weekly*: **`"about £300m in savings"`** | Inside DVLA: **`~£70M`** re-tender + **`~£22.5M/yr`**; Statutory FY15–16 **`−£78M`** (bundles 5 initiatives incl. tax-disc abolition); Statutory FY16–17 **`−£34M YoY`** (`£485M→£451M`) | Missing period/baseline; confounding non-IT policy savings; undisclosed one-time exit cost. |
| `DMI-C1-03` | Dropbox | **`$74.6M`** 2-yr net infra savings (`2016–17`, often rounded `$75M`) | Commingles **`−$92.5M`** 2016 AWS bill drop **plus** **inactive-user data deletion**; omits isolated 2013–15 R&D labor | Demand cleanup bundled inside infrastructure-build accounting line. |
| `DMI-C2-02` | GendBuntu | **`~€7M/yr`** (2009 OSOR pre-scale est. at 5K PCs) | **`~€2M/yr`** widely reported licensing savings (2010–2026) | **`3.5×` gap**; no *Cour des Comptes* audit reconciling full-stack Vista vs. license-only delta. |
| `DMI-C4-02` | Schleswig-Holstein | Blogs: **`€15M/yr`** savings | Official Dec 4, 2025 release: **`>€15M`** avoided renewal (**period NOT annual**); Landtag-transcribed actual spend **`~€20.00M`** (2024–Sep 2026, 2 projects) vs. forecast **`>€5M/yr`** by 2030 | Secondary media misread a multi-year avoided renewal as an *annual* recurring cash gain. |
| `DMI-C5-01` | U.S. VA | **`$10B`** initial Cerner contract framing (May 2018) | **`$49.8B`** (2022 IDA) / **`$56.5B`** (Feb 2026 VA) total lifecycle cost estimate; **`~$27B`** max ceiling (Aug 2026) | 10-yr contract ceiling conflated with 13–28-yr full lifecycle + internal VA + sustainment costs. |
| `DMI-C6-02` | Southwest | **`$500M`** incremental annual EBIT by 2020 (May 2017 joint PR) | **`Not publicly disclosed`** realized EBIT; target year **2020 collided with COVID-19** | Forward-looking joint buyer/vendor PR target rendered untestable by macro shock. |
| `DMI-C6-03` | Munich | Council: **`€11M–€11.7M` saved** (2004–2013) | HP/Microsoft 2013 study: LiMux cost **`€60.6M`** vs. `€17M` XP upgrade; 2017 Win10 rollout **`€49.3M`** | Competing political and vendor-commissioned baselines with unpublished 2016 Accenture report. |
| `DMI-C7-01` | Klarna | **`$40M`** PR (2024) → **`~$39M`** (`F-1`) → **`~$59M`** (`20-F` FY25) | Audited `Customer service and operations`: **`$240M` (2023) → `$203M` (2024) → `$207M` (2025, `+2% YoY`)** | Counterfactual deflection estimate ≠ audited P&L dollar reduction; inference cost bundled. |

- **Alternative rational explanation:** Different audiences legitimately measure different constructs (marginal avoided renewal vs. full lifecycle TCO vs. revenue-normalized operating leverage vs. unit-volume counterfactuals). Distortion occurs only when incomparable denominators are treated as equivalent cash flow.
- **What disconfirms overgeneralization:** Demanding explicit **period, scope, counterfactual baseline, one-time transition spend, and unrecorded internal FTE hours** immediately collapses inflated headline ROI ratios.

---

### `CE-14` — "Formal Procurement Rubrics Eliminate Discretion, Incumbency, and Advisory Bias" (`DMI-C3-01`, `DMI-C3-02`, `DMI-C6-03`)

- **Naive assumption challenged:** *"Using a scoring rubric, blinded evaluation, or third-party consultancy removes subjectivity and stakeholder bias from vendor selection."*
- **Exact opposing case evidence (documented numbers only):**
  - **Maine DMR (`DMI-C3-01`):** Section II (`50 pts`) had **no published sub-criterion point weights** — ACW lost `5` points (`45/50`) for a 5–6 month schedule delay, while Inter-Fluve lost only `1` point (`49/50`) for a *"missing technical component."* Inter-Fluve also partnered with **Kleinschmidt** (familiar Maine track record), whereas three ACW subcontractors were unfamiliar to DMR.
  - **Newark DE (`DMI-C3-02`):** Blinded technical scoring prevented price anchoring, *yet* lacked a pre-declared numeric price-vs-technical formula (`"reasonable and not an outlier"`), did **not** disclose which firm was the incumbent auditor (despite Council questioning), and passed `4–0` with **`3` of `7` Council members absent**.
  - **Munich (`DMI-C6-03`):** The pivotal **2016 Accenture study** remained **unpublished (prepared in camera)**; critics flagged Accenture's major Microsoft partnership (*Microsoft 2016 Alliance Partner of the Year*) and timing correlation with Microsoft Germany's **2016 HQ move into Munich** (Mayor Reiter denied any quid pro quo; public record shows timing correlation, not proof).
- **Alternative rational explanation:** Professional judgment is unavoidable when evaluating qualitative risks (team resilience, schedule credibility, peer-review quality) — rubric discretion can legitimately protect delivery against brittle low bids.
- **What disconfirms overgeneralization:** None of these three records proves corruption or improper collusion; rather, they expose *structural opacity* (missing sub-weights, undisclosed incumbents, unpublished consultant reports) that prevents independent post-hoc verification.

---

### `CE-15` — "Outsourcing Critical Layers Transfers Accountability and Risk to the Vendor" (`DMI-C1-01`, `DMI-C1-02`, `DMI-C5-01`, `DMI-C7-01`)

- **Naive assumption challenged:** *"Hiring an external supplier or AI vendor offloads operational, reputational, and regulatory failure risk via SLAs and penalties."*
- **Exact opposing case evidence (documented numbers only):**
  - **UK DVLA (`DMI-C1-01`, Tier 2 GDS primary record):** Explicitly diagnosed the fallacy: *"it's government you blame and not a company off the M4 corridor. Government always carries the risk"* (managing **`45M+` driver records**, **`~38M` vehicle records**, **`£6B+/yr`** VED).
  - **Monzo (`DMI-C1-02`, Tier 2 incident postmortem):** On **May 30, 2019** (`09:54–19:20 BST`), an unnamed third-party FPS gateway bug corrupted **`~25%` of payment messages** (delaying `25%` outbound; crediting then reversing **`44%` inbound**). Monzo had to wait while the vendor initially restarted only *one* of two server sets—and **Monzo** bore customer trust damage, fee coverage, and PRA/FCA accountability.
  - **Klarna (`DMI-C7-01`, Tier 1 Form 20-F):** Risk factors explicitly warn that third-party/outsourcing arrangements remain subject to European financial-services outsourcing rules (potential sanctions and reputational damage for noncompliance).
  - **U.S. VA (`DMI-C5-01`, Tier 1 GAO):** Patient safety and clinician complaints triggered **VA's** April 2023 pause and federal **High-Risk** designation regardless of Cerner/Oracle Health contract structure.
- **Alternative rational explanation:** Vendors *can* transfer narrow financial damages (e.g., BBC recovered **`£27.5M`** settlement assets/cash/credits from Siemens in `DMI-C5-02` against `£125.9M` gross spend = **`21.8%` recovery**), insurance exposure, or specialized execution capacity—they just rarely absorb tail reputational/regulatory harm.
- **What disconfirms overgeneralization:** Partial financial indemnification does occur (BBC's `£27.5M` recovery), meaning outsourcing shifts *expected routine risk* even while leaving *catastrophic residual accountability* with the buyer.

---

### `CE-16` — "Public Trigger Stories Always Reveal When and Why a Decision Actually Started" (`DMI-C1-02`, `DMI-C2-01`, `DMI-C8-02`)

- **Naive assumption challenged:** *"Executive announcements stating 'event X forced us to switch' accurately identify the true origin and sole motive of a purchasing decision."*
- **Exact opposing case evidence (documented numbers only):**
  - **Monzo (`DMI-C1-02`):** Its **June 19, 2019** postmortem framed replacing the third-party FPS gateway as a response to the May 30, 2019 outage (*"we're committing to replacing this third party"*). *Yet* its **December 15, 2019** post explicitly revealed the replacement project **`"started over a year ago"`** — i.e., **late 2018, ~6 months *before* the outage**. Also, Monzo's 2017 annual report flagged unit-economics gains (`"will improve dramatically"`), muted in the 2019–2020 reliability framing.
  - **NY State / MTA (`DMI-C8-02`):** The **June 5, 2024** pause cited household inflation (`"groceries alone... 23 percent"`) and office recovery (`>20%` vacancy), yet occurred **5 months before competitive Nov 2024 NY/NJ U.S. House elections**, with revival announced **9 days *after* Election Day (Nov 14, 2024)**.
  - **CERN (`DMI-C2-01`):** Publicly framed `MAlt` (Jun 2019) as escaping Microsoft lock-in via open source; its **Jan 2022 closeout** explicitly recorded *"negotiate improved licensing deals"*, consistent with a **BATNA procurement-leverage strategy** alongside genuine OSS pilots.
- **Alternative rational explanation:** Outages, price shocks, and political calendars serve as **legitimizing windows** that accelerate pre-existing internal business cases (Monzo), protect coalition durability (NY MTA), or create public negotiating leverage (CERN).
- **What disconfirms overgeneralization:** Exact internal decision-maker minutes (Monzo Board Risk Committee; Governor's late-May 2024 polling memos; CERN's Microsoft renewal terms) are undisclosed—so latent motives remain analytical inferences rather than directly proven intent.

---

### `CE-17` — "Switching Vendors Means Severing the Entire Incumbent Relationship" (`DMI-C1-03`, `DMI-C2-02`, `DMI-C4-02`, `DMI-C6-02`)

- **Naive assumption challenged:** *"A 'cloud exit', 'Microsoft exit', or 'vendor replacement' means going to 0% usage of the incumbent vendor."*
- **Exact opposing case evidence (documented numbers only):**
  - **Dropbox (`DMI-C1-03`):** Retained **`~10%` of user data on AWS** (European residency in Germany / edge regions).
  - **French Gendarmerie (`DMI-C2-02`):** **`~3%` non-`GendBuntu` workstations** remained after 18+ years (Jun 2024).
  - **Schleswig-Holstein (`DMI-C4-02`):** **`~20%` of non-tax admin workstations** retained MS Office for *Fachverfahren* (Dec 2025), and roads agency LBV reportedly had to buy **`5` extra Excel licenses** (`20/3911`, Jan 2026) for legacy app `SIB-Bauwerke`.
  - **Southwest Airlines (`DMI-C6-02`):** Replaced Sabre **PSS** (May 2017) yet *re-entered* Sabre **GDS** (July 2021) — keeping the incumbent alive in a different product layer.
- **Alternative rational explanation:** **Hybrid boundary optimization** is strictly rational whenever the marginal cost of eliminating the last `3%–20%` tail (regional DCs, legacy specialized integrations, regulatory codecs) exceeds the residual licensing or vendor fee.
- **What disconfirms overgeneralization:** The last `10%–20%` tail *does* carry strategic risk — as shown in **Munich (`DMI-C6-03`)**, where failing to eliminate mandatory Windows apps kept a dual-OS estate alive that ultimately pulled the entire city back to Windows 10.

---

### `CE-18` — "A Decisive Switch Locks In Permanent Equilibrium" (Multi-Cycle Reversals Across `5` Cases)

- **Naive assumption challenged:** *"Once an organization commits publicly and spends millions on a new strategic direction, the decision is settled."*
- **Exact opposing case evidence (documented numbers only):**
  - **Munich (`DMI-C6-03`):** `2003` LiMux decision (`€31.3M` est.) → **`2017` Windows 10 reversal (`€49.3M`)** → **`2020` Green–SPD coalition pivot back to open-source default** for *new* software (Open Source Hub Oct 2020; OSPO 2024).
  - **NY State / MTA (`DMI-C8-02`):** `2019` statute → **`Jun 5, 2024` indefinite pause** → **`Nov 14, 2024` `$9` revival** → `2025` federal revocation attempt (`MTA v. Duffy`, enjoined May 2025).
  - **U.S. VA (`DMI-C5-01`):** `HealtheVet` (terminated Aug 2010) → `iEHR` (`$224M`) → `VistA Evolution` (`$880M`) → **`May 2018` Cerner** → **`Apr 2023` pause** → **`Dec 20, 2024` restart** (`13` sites in 2026).
  - **Klarna (`DMI-C7-01`):** `Feb 2024` AI-first CS launch → **`May 2025` dual-track human pilot**.
  - **Duolingo (`DMI-C7-02`):** `Apr 28, 2025` AI-first memo + review metric → **`Apr 2026` removal of AI usage from formal performance reviews**.
- **Alternative rational explanation:** Iterative recalibration (Klarna, Duolingo, MTA `$9` tier) can be **adaptive learning** rather than organizational dysfunction—correcting overshoot on quality, metric gaming, or price elasticity. Only *politically driven wholesale reversals* (Munich desktop churn; repeated VA resets) systematically destroy sunk capital.
- **What disconfirms overgeneralization:** Contrast with durable multi-decade trajectories inside the same cohort — **GendBuntu (`DMI-C2-02`, 18+ years)** and **Dropbox Magic Pocket (`DMI-C1-03`, 11+ years)** — showing durability correlates with **centralized governance, isolated core architecture, and absence of electoral veto points**.

---

## 3. Summary Matrix: Direct Opposing Public-Case Pairs

| Strategic Question | Case Pushing One Direction | Opposing / Qualifying Public Case | Decisive Discriminating Variable |
|---|---|---|---|
| **Build/Insource vs. Buy/Outsource** | `DMI-C1-01` UK DVLA (`−£34M YoY`, `99.9%` uptime) | `DMI-C5-02` BBC DMI (`£98.4M` write-off) | Mature running ops + transferable TUPE team vs. ill-specified greenfield build lacking SRO. |
| **OSS Desktop vs. Microsoft** | `DMI-C2-02` GendBuntu (`97%`, 18+ yrs) & `DMI-C4-02` Schleswig-Holstein (`~80%` LibreOffice) | `DMI-C6-03` Munich (`€49.3M` Win10 return) & `DMI-C2-01` CERN (hybrid pivot) | Greenfield seat expansion + centralized command + web-first apps vs. dual-OS trap + electoral turnover. |
| **Exit Cloud vs. Stay/Adopt Cloud** | `DMI-C1-03` Dropbox (`$74.6M` 2-yr net) & `DMI-C4-01` 37signals (`~$3.2M→~$1.3M/yr`) | `DMI-C1-02` Monzo (AWS core) & `DMI-C6-01` UW System (Workday cloud ERP) | Predictable single workload / spare pre-paid racks vs. bursty/regulated/ERP standardization. |
| **Lowest Bid vs. Higher-Priced Award** | *(Excluded control `EX-B-03` USACE declined `$12M` premium)* | `DMI-C3-01` Maine DMR (`+25.06%`) & `DMI-C3-02` Newark DE (`+3.18%`) | Bounded premium inside budget on asymmetric-failure critical-path/audit work vs. oversized premium. |
| **COTS After Failed Build** | `DMI-C5-02` BBC modular tools + `End-to-End Digital` | `DMI-C5-01` VA sole-source Cerner (`$10B → $56.5B` lifecycle) | Modular decomposition & market-mature tools vs. sole-source monolithic peer-matching. |
| **Big-Bang vs. Phased/Perimeter-First** | `DMI-C6-01` UW System simultaneous 13-campus (`+12 mo`, `832` defects) | `DMI-C6-02` Southwest int'l beachhead & `DMI-C2-02` app-first 4-yr prep | Coupled single-ledger system needs vs. separable perimeter proof-point / refresh cycles. |
| **AI Substitution Hype vs. Reality** | `DMI-C7-02` Duolingo (`11.4×` course-unit output) & `DMI-C7-01` Klarna (`80%` chats) | Same cases: Klarna `+2%` audited expense + dual-track; Duolingo `~20%` slop + Apr 2026 walk-back | Operating leverage & throughput on routine Tier-1 tasks vs. quality/trust/inference-cost limits. |
| **Sunk Cost / Positive NPV vs. Veto** | `DMI-C8-02` Year-1 launch (`>$550M` rev, `+51%` Holland Tunnel) | `DMI-C8-02` Jun 2024 pause (`$500M+` idle) & `DMI-C8-01` ILA ban (`+62%` wage) | Insulated governance / phased `$9` pricing vs. concentrated-cost electoral/strike hold-up. |

---

## 4. Excluded-Case Lessons (`14` Rejected Candidates)

Reviewing why appealing, widely cited viral stories **failed verification** reveals the exact bias patterns polluting mainstream business case studies.

### A. Vendor Marketing, Reseller Collateral & Self-Dealing Conflicts (`4` Excluded)

| ID | Candidate | Viral Claim / Appeal | Fatal Disqualifier & Documented Numbers |
|---|---|---|---|
| `EXC-01` | **Loughborough University (VMware → Proxmox VE)** | Headline **`"84% cost reduction"`** | Published solely by **Novatech** (Proxmox Gold Partner selling migration/training). No independent university disclosure. The `84%` figure uses an *unverified proposed `5×` renewal hike*; actual historical vs. new paid Proxmox subscription was **`£35,000/yr → £28,000/yr` (`−20%`)**, omitting internal migration labor—and Proxmox remained a *paid subscription*, not free OSS. |
| `EXC-02` | **Trusted Health (Custom Nurse Payroll)** | Quote inside Retool build-vs-buy guide | Two-sentence pull quote in **Retool's marketing blog** (Jun 5, 2025). Zero financials, zero decision date, zero authority, zero comparison of commercial payroll options, no primary buyer disclosure. |
| `EX-B-01` | **Bombas & Rainbow Shops (→ Shopify Plus)** | **`"cut platform fees by 80%"`**, **`"$108,000"`** annual savings | Appears solely on direct competitor **Shopify's** enterprise migration blog (Nov 8, 2026). No independent buyer filings, audited totals, switching/implementation costs, contract terms, or named decision authority. |
| `EX-D-01` | **IBM (`AskHR` / `"Client Zero"`)** | **`"94%"`** inquiries resolved, **`"$4.5B→$5.5B"`** productivity gains, **`"40%"`** lower HR budget | **Extreme self-dealing bias:** IBM *sells* `watsonx Orchestrate` commercially. Figures are company-claimed and unaudited (cited analyst study co-produced with IBM; trade media partner noted). Displaced HR SaaS price undisclosed. CEO's claim that *"total employment has actually gone up"* conflicts with IBM's 10-K year-end headcount (**`288,300` FY2022 → `264,300` FY2025**). |

**Lesson:** Whenever the source **sells the winning product, migration service, or platform**—even when quoting real enterprise logos or `"Client Zero"` internal stats—exclude it as sole evidence and check the baseline denominator (`£35K→£28K` vs. `"84% off imaginary 5× quote"`).

### B. Unaudited Founder Social-Media PR & AI-Aggregated Q&A (`2` Excluded)

| ID | Candidate | Viral Claim / Appeal | Fatal Disqualifier & Documented Numbers |
|---|---|---|---|
| `EX-D-02` | **Dukaan (`Lina` AI Chatbot, Jul 2023)** | **`"90%"`** support staff replaced, **`"85%"`** cost cut, **`<2 min`** resolution | Private Indian startup (**`~23–26`** support staff affected); claims rest solely on CEO Suumit Shah's **X/Twitter thread**. Zero regulatory filings, audited financials, quality/churn audit, re-hiring check, or replaced SaaS/BPO contract. |
| `EXC-04` | **Itabus & Medicai (`ctosync.com` Q&A)** | 8-month custom Salesforce booking engine for **`"roughly $7,500"`** | **AI-assembled contributor Q&A** (Connectively). *Medicai* quote came from a co-founder who also co-founded the contracted dev firm (`Atta Systems`, equity-paid — direct COI, zero financials). *Itabus*'s `"$7,500"` figure is implausible without scope limits and wholly uncorroborated. |

**Lesson:** Viral X/Twitter layoff threads and AI-curated Q&A sites reward extreme, unverified headline ratios and hide equity/agency conflicts of interest.

### C. Wrong Direction / Category Mismatch / Misreported Pilots (`6` Excluded)

| ID | Candidate | Why Initially Attractive | Fatal Disqualifier & Documented Numbers |
|---|---|---|---|
| `EX-B-02` | **Danish Ministry of Digital Affairs** | *"Denmark dumps Microsoft Office & Windows for Linux"* | **Misreported & aborted pilot.** Original *Politiken* Linux claim was corrected. Actual June 19, 2025 test covered only **`~38` staff** testing Collabora Online inside cBrain F2; hit formatting bugs, skipped its Oct 2025 evaluation workshop, halted around 2026 election/reorg with **zero M365 license cancellations**. |
| `EX-B-03` | **U.S. Army / USACE (`Facility Services Mgmt.`, GAO `B-420102.3`)** | Classic federal best-value protest | **Inverted direction + WAF block:** Agency *declined* a **`$12M`** premium and awarded to the **lowest-priced bidder** (Valiant). Useful only as a negative control for `CE-03`, not a Cat 3 award. |
| `Excluded 1` (`ws-c`) | **Lidl / Schwarz Group (`eLWIS` / SAP for Retail, 2011–2018)** | Famous **`"€500M"`** retail ERP failure | **Inverted direction + unconfirmed private financials:** Attempted to replace *in-house* `Wawi` with commercial *SAP*, failed over 7 years, and **reverted back to in-house `Wawi`** (opposite of Cat 5). `€500M` came solely from secondary *Handelsblatt* estimates, unconfirmed by Lidl or SAP. |
| `Excluded 2` (`ws-c`) | **U.S. Air Force (`ECSS`, 2004–2012)** | **`$1.0B–$1.1B`** defense IT cancellation | **Wrong build & outcome direction:** Outsourced to **two private systems integrators** (not purely internal dev); when cancelled in 2012, Air Force **reverted to legacy logistics systems** (no COTS replacement purchase). |
| `Excluded 3` (`ws-c`) | **Oregon Health Authority / Cover Oregon (`Oracle`, 2011–2014)** | **`$226M`** funding / **`~$90M`** IT failure | **Contractor-led + non-commercial replacement:** **Oracle** was prime contractor (not internal dev), and Oregon migrated to federal **`HealthCare.gov`** (intergovernmental transfer, not COTS purchase). |
| `EX-D-03` | **Retail Self-Checkout Rollbacks (Target, Dollar General, Booths, Wegmans)** | High-profile tech pullback despite labor-saving appeal | **Not positive NPV:** Rollbacks (Target 10-item cap; Dollar General pulling **`300` of `~19,000` stores**; Booths **`26` of `28` stores**; Wegmans SCAN app) reflected **negative/contested *net* ROI** — University of Leicester study found **`~4%`** sales shrink vs. **`1%–1.5%`** average; Target warned of a **`$500M`** FY shrink hit. Rational risk adjustment, not rejection of proven positive NPV. |

**Lesson:** Half of all viral "case studies" collapse on **directionality alone** (reverted to legacy, kept Microsoft, contractor failed rather than internal dev, or net ROI was actually negative once shrink/errors were counted).

### D. Missing Counterfactual Alternative or Access-Blocked Price Reconciliation (`2` Excluded + `1` Skipped)

| ID | Candidate | Why Initially Attractive | Fatal Disqualifier & Documented Numbers |
|---|---|---|---|
| `EXC-03` | **UPS (`ORION` Route Optimization)** | Tier 3 *Interfaces* (2017) peer-reviewed **`$320M`** cumulative savings (`$300–400M/yr` expected) | **Missing "Buy" alternative evaluation** (sources say only *"off-the-shelf maps were not accurate enough"* without comparing commercial routing vendors) + internal cost discrepancy across primary INFORMS sources (**`$295M`** in *Interfaces* 2017 vs. **`$250M`** in *ORMS Today* Jun 2016). |
| `EX-B-04` | **Australian Dept. of Defence (`Land 400 Phase 3`, ANAO 2025–26 No. 26)** | Tier 1 audit flagging risk/price adjustment inconsistencies | **Opaque comparative pricing + PDF timeout:** Losing tender price and exact score matrix were unavailable in accessible snippets, and direct PDF retrieval timed out. |
| *(Skipped note)* | **U.S. Federal Bureau of Prisons (`CORE O'Ahu`, GAO `B-421714`)** | Text cited **`"34 percent price premium"`** to Dismas Charities | **Unreconciled table vs. text + HTTP 403 block:** Headline prices (**`$9,801,210`** vs. **`$14,908,899`**) did not reconcile directly to `"34 percent"`, and WAF blocked full verification. |

**Lesson:** Even Tier 1/Tier 3 sources must be excluded when **alternatives are omitted**, **primary numbers disagree internally**, or **full tables cannot be verified** (preventing invented reconciliations).

---

## 5. Verification Checklist Derived from These Counterexamples

Before promoting *any* organizational purchasing claim into a predictive rule, verify all six questions:

1. **P&L vs. Counterfactual Check (`CE-01`, `CE-13`):** Does the claimed saving appear on an audited expense line item—or is it a counterfactual deflection/avoided-hike estimate (`£35K→£28K` vs. `"84%"`, `$59M` vs. `+2% YoY` audited spend)?
2. **Horizon & Denominator Check (`CE-08`, `CE-13`):** Are contract period, currency, one-time transition outlays, internal labor hours, and concurrent confounding reforms (e.g., tax-disc abolition, inactive-data deletion, template reuse) separated cleanly?
3. **Directionality & Hybrid Tail Check (`CE-07`, `CE-17`, `EX-D-03`):** Did the buyer actually exit `100%`, or retain a `3%–20%` tail? And was the abandoned option genuinely positive-NPV net of shrink, rework, and defect rates (`~20%` slop, `~4%` shrink)?
4. **Source-Incentive Check (`EXC-01`, `EX-B-01`, `EX-D-01`, `CE-05`):** Does the author sell the winning software, deployment tool (`Kamal`), migration service, or pre-IPO equity narrative?
5. **Counter-Case Pairing Check (`CE-04`, `CE-05`, `CE-06`, `CE-08`, `CE-10`):** Have we explicitly paired the case with the nearest opposing public case in the same category before stating any "when X, do Y" rule?
6. **Political / Hold-Up / Reversal Check (`CE-11`, `CE-12`, `CE-16`, `CE-18`):** Could electoral timing, concentrated-cost backlash, strike hold-up, or coalition turnover override standalone engineering NPV—or reverse the decision within 1–3 years?
