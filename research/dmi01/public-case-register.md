# BF-DMI-01 — Public Case Register (18 Verified Public Cases)

**Audit Date (UTC):** `2026-12-30`  
**Repository Base Commit:** `db9d1d7afb362882824a2e977648b5e9e19bae7c` (`main`)  
**Branch:** `research/decision-maker-intelligence-01`  
**Total Eligible Cohort:** `24` documented organizational purchasing decisions (`18` public cases published below + `6` private holdout cases [`25.0%`] stored separately outside this repository and **never** referenced here or used to derive decision rules).  
**Excluded Candidates Logged:** `14` investigated and rejected candidates across the 4 public research streams.

> **Verification & Integrity Policy:** All facts below are separated from inference. Financial figures include **only** explicitly documented numbers with currency/period (`Not publicly disclosed` otherwise). Repeated coverage of a single decision counts **once**. Two early cross-worker overlaps caught during coordination — **U.S. Dept. of Veterans Affairs** (kept strictly as `DMI-C5-01`) and **State of Schleswig-Holstein** (kept strictly as `DMI-C4-02`) — were deduplicated and replaced in `dmi-ws-a` (`DMI-C1-01` → UK DVLA; `DMI-C2-02` → French Gendarmerie Nationale). One secondary link in `DMI-C6-03` (`zdnet.com` Munich Windows 10 article) returned HTTP 404 during the automated coordinator sweep (`2026-12-30`) and is flagged explicitly inside the audit notes.

---

## 1. Public Cohort Summary Matrix (`18` Cases, `8` Categories)

| Case ID | Category | Organization | Decision Summary | Industry / Type | Country / Scope | Primary Source Tier | Evidence Strength |
|---|---|---|---|---|---|---|---|
| `DMI-C1-01` | 1. Buy vs. internal dev | UK Driver and Vehicle Licensing Agency (DVLA) | Exited bundled `PACT` IT contract to insource 400+ roles | Transport / Public Agency | UK | Tier 1 (GOV.UK Statutory Reports) | Strong |
| `DMI-C1-02` | 1. Buy vs. internal dev | Monzo Bank Limited | Outsourced FPS Gateway (2017) → in-house Go monolith (2018–19) | Digital Banking | UK | Tier 2 (Primary Engineering + FY19) | Moderate |
| `DMI-C1-03` | 1. Buy vs. internal dev | Dropbox, Inc. | Amazon S3 vs. custom Magic Pocket (>90% migrated) | Cloud Storage | USA / Global | Tier 1 (SEC Form S-1 2018) | Strong |
| `DMI-C2-01` | 2. Paid vs. free | CERN | MAlt project + Workplace → Mattermost / OSS rationalization | Scientific Research | Intergovernmental (CH) | Tier 2 (CERN / EC OSOR) | Moderate |
| `DMI-C2-02` | 2. Paid vs. free | French Gendarmerie Nationale (`GendBuntu`) | Microsoft desktop/OS → OSS / Ubuntu (103,164 PCs) | Law Enforcement / Public | France | Tier 2 (EC OSOR Primary Interviews) | Strong |
| `DMI-C3-01` | 3. Higher-priced vendor | State of Maine, Dept. of Marine Resources | Split dam RFP award to 2nd-lowest bid (+25.06%) | Environmental / Engineering | USA | Tier 1 (32-p. Selection Package PDF) | Strong |
| `DMI-C3-02` | 3. Higher-priced vendor | City of Newark, Delaware | Municipal audit RFP awarded to higher-priced bid (+3.18%) | Municipal Finance / Audit | USA | Tier 1 (Signed Memo + Council Vote) | Strong |
| `DMI-C4-01` | 4. Subscription cancellation | 37signals LLC (Basecamp & HEY) | Cloud exit from AWS compute/DB/search (+ S3 target) | Private Mid-Market SaaS | USA | Tier 2 (Primary CTO Disclosures*) | Moderate |
| `DMI-C4-02` | 4. Subscription cancellation | State Gov. of Schleswig-Holstein | Exited Exchange/Outlook/Access & MS stack for OSS | Regional Gov / Education | Germany | Tier 1 (Official Releases) + Tier 4 | Moderate–Strong |
| `DMI-C5-01` | 5. Failed internal → buy | U.S. Dept. of Veterans Affairs (VA) | `VistA Evolution` → Cerner Millennium / Oracle Health EHRM | Federal Healthcare | USA | Tier 1 (GAO-18/25/27 Reports) | Strong |
| `DMI-C5-02` | 5. Failed internal → buy | British Broadcasting Corporation (BBC) | `DMI` (£98.4M write-off) → modular commercial tools | Public Media / Broadcast | UK | Tier 1 (NAO + PAC Reports) | Moderate–Strong |
| `DMI-C6-01` | 6. Replacement / consolidation | University of Wisconsin System | PeopleSoft / legacy ERP → Workday + Huron | Higher Education | USA | Tier 1 (Board of Regents Records) | Strong |
| `DMI-C6-02` | 6. Replacement / consolidation | Southwest Airlines Co. | Sabre domestic PSS → unified Amadeus Altéa PSS | Commercial Aviation | USA / Global | Tier 1 (SEC 10-K, EU M.7802) | Strong |
| `DMI-C6-03` | 6. Replacement / consolidation | City of Munich | `LiMux` (Linux/LibreOffice) → Windows 10 (€49.3M) | Municipal Gov | Germany | Tier 2 (EU OSOR / RIS München) | Moderate |
| `DMI-C7-01` | 7. AI product substitution | Klarna Group plc | OpenAI CS assistant (dual-track human pilot 2025) | Fintech / Digital Banking | Sweden / UK / Global | Tier 1 (SEC F-1 2025, 20-F 2026) | Strong (CS) / Limited (SaaS) |
| `DMI-C7-02` | 7. AI product substitution | Duolingo, Inc. | GenAI replacing external content contractors (Apr 2026 walk-back) | EdTech / Consumer Apps | USA | Tier 1 (SEC FY25 10-K, Q1 26 Letter) | Moderate–Strong |
| `DMI-C8-01` | 8. Rejection despite value | USMX & East/Gulf Coast Terminals (ILA) | 2025–2030 contract barring full port automation | Maritime Logistics | USA | Tier 1 (`GAO-24-106498`) + Tier 2 | Moderate–Strong |
| `DMI-C8-02` | 8. Rejection despite value | NY State / MTA (Congestion Pricing) | Jun 2024 pause 25 days pre-launch ($500M+ sunk); Nov 2024 revival | Urban Public Transit | USA | Tier 1 (Gov / MTA / Comptroller) | Strong |

*\*Explicit vendor/tool-promotion bias noted on `DMI-C4-01` (founder promotes self-hosted Kamal tooling).*

---

## 2. Source Quality & Diversity Distribution (`18` Public Cases)

| Highest Primary Source Tier | Count | Share | Case IDs |
|---|---:|---:|---|
| **Tier 1** — Official procurement, audit, statutory/SEC filing, gov/regents record | **13** | 72.2% | `C1-01`, `C1-03`, `C3-01`, `C3-02`, `C4-02`, `C5-01`, `C5-02`, `C6-01`, `C6-02`, `C7-01`, `C7-02`, `C8-01`, `C8-02` |
| **Tier 2** — Primary engineering/postmortem, intergovernmental/EC OSOR primary record | **5** | 27.8% | `C1-02`, `C2-01`, `C2-02`, `C4-01`, `C6-03` |
| **Tier 3** — Peer-reviewed case study as highest source | **0** | 0.0% | *(used as corroborating material only where applicable)* |
| **Tier 4** — Journalism as sole source | **0** | 0.0% | *(strictly excluded as sole evidence)* |

- **Evidence strength:** `10` Strong · `4` Moderate–Strong (incl. `C7-01` Strong on CS / Limited on SaaS) · `4` Moderate.
- **Automated URL audit (`2026-12-30`):** Across `139` unique URLs extracted from the 4 public workstream drafts (including excluded candidates), `104` returned live `HTTP 2xx/3xx` (including all 4 re-tested `sec.gov` filings with compliant User-Agent, `newarkde.gov`, and `thenextweb.com`), `33` encountered automated WAF/bot-gate responses (`401`/`403`/`429`, such as `gao.gov`, `parliament.uk`, `governor.ny.gov`, `mta.info`, `osc.ny.gov` — browsed directly by researchers), `1` excluded-case PDF timed out (`anao.gov.au`), and `1` secondary URL in `DMI-C6-03` (`zdnet.com`) returned HTTP 404 (retained only with explicit dead-link warning; primary EU OSOR / RIS München links remain live).
- **Industry & geography spread:** Only **2 / 18** (`11%`) are software/cloud companies (`Dropbox`, `37signals`); the remaining `16 / 18` span public agencies/municipalities (`6`), healthcare (`1`), banking/fintech (`2`), aviation/maritime/transit (`3`), higher education/EdTech (`2`), scientific research (`1`), and public media (`1`) across the **USA, UK, Germany, France, Switzerland, and Sweden/Global**.

---

## 3. Detailed Public Case Records (`18` Cases × `19` Fields) & Consolidated Excluded Cases

*(All 4 worker modules compiled below verbatim with local scratch paths stripped and `DMI-C6-03` secondary link audit tag appended.)*



---

### Module A — Categories 1 & 2 (`DMI-C1-01`–`03`, `DMI-C2-01`–`02` + `4` Excluded)

#### DMI-01 Public Research — Worker A (Categories 1 & 2)

- **Worker:** `dmi-ws-a`
- **Scope:** Category 1 (Buy versus internal development: 3 verified cases) & Category 2 (Paid versus free alternatives: 2 verified cases) + 4 excluded candidate cases.
- **Verification note:** Outbound `curl` from the VM sandbox is restricted (`curl failed`). Every cited URL was verified live on **2026-12-30** via `google:browse` and/or `google_search` (live page retrieval confirmed actual content; any URL that returned a tool-level access restriction or truncation is explicitly marked below). All financial figures reflect **only** explicitly documented numbers with currency and period; unstated figures are marked `Not publicly disclosed`.
- **Cross-category / de-duplication note:** Zero org overlap with `dmi-ws-b`, `dmi-ws-c`, or `dmi-ws-d`. Per coordinator instructions `#25` and `#27`: **U.S. VA** was removed from `DMI-C1-01` (kept strictly in `dmi-ws-c` as `DMI-C5-01`) and replaced with **UK DVLA (`PACT` exit → in-house IT/digital build)**; **State of Schleswig-Holstein** was removed from `DMI-C2-02` (kept strictly in `dmi-ws-b` as `DMI-C4-02`) and replaced with **French Gendarmerie Nationale (`GendBuntu`)**. `37signals` (Basecamp/HEY) is in `dmi-ws-b` (`DMI-C4-01`). `DMI-C1-03` (Dropbox Magic Pocket) is retained in Cat 1 (infrastructure Buy-vs-Build, keeping ~10% on AWS).

---

#### Summary Index

| Case ID | Category | Organization | Sector / Size / Geography | Decision Direction | Primary Source Tier | Evidence Strength |
|---|---|---|---|---|---|---|
| `DMI-C1-01` | Cat 1: Buy vs. Internal Dev | **UK Driver and Vehicle Licensing Agency (DVLA)** | Transport / Motorist licensing & tax agency; 45M+ driver & ~38M vehicle records, 5,430 FTE (UK) | **BUILD / INSOURCE** internal IT & agile digital capability (exiting ~£230M/yr bundled PACT outsourcing contract) | Tier 1 (GOV.UK statutory Annual Reports 2015–16 & 2016–17) + Tier 2 (GDS & Inside DVLA) + Tier 4 (Computer Weekly) | **Strong** |
| `DMI-C1-02` | Cat 1: Buy vs. Internal Dev | **Monzo Bank Limited** | Regulated digital retail bank; 1.6M→3.9M customers (FY19–FY20), 713 employees FY19 (UK) | **BUY-THEN-BUILD** (2017 outsourced FPS Gateway → 2018–2019 in-house Go monolith) | Tier 2 (primary engineering & incident posts, annual reports) + Tier 4 (Guardian) | **Moderate** |
| `DMI-C1-03` | Cat 1: Buy vs. Internal Dev | **Dropbox, Inc.** | Cloud file storage & collaboration; 500M+ registered / 11M paying users, $1.11B FY17 rev (USA/Global) | **BUILD** custom storage ("Magic Pocket") for ~90% of user data (retaining ~10% AWS) | Tier 1 (SEC Form S-1) + Tier 2 (Dropbox Tech Blog) + Tier 4 (Data Center Knowledge) | **Strong** |
| `DMI-C2-01` | Cat 2: Paid vs. Free Alternatives | **CERN** | Intergovernmental particle physics research org; 25 Member States (2026), ~40,000 mail accounts (Switzerland/Intl) | **FREE/OSS** (MAlt project; Mattermost replacing Facebook Workplace trial; Kopano mail pilot; license rationalization) | Tier 2 (CERN official posts) + Tier 1/2 (EC OSOR) + Tier 4 (TechCentral.ie / IDG) | **Moderate** |
| `DMI-C2-02` | Cat 2: Paid vs. Free Alternatives | **French Gendarmerie Nationale** | National law enforcement / military police; 100K+ active + 30K reservists, 103,164 PCs (France/EU) | **FREE/OSS** (OpenOffice/LibreOffice, Firefox/Thunderbird → `GendBuntu` Ubuntu Linux across 97% of estate) | Tier 2 (EC OSOR 2009/2013/2019 primary interviews) + Tier 4 (TechHQ / TNW 2026) | **Strong** |

---

#### Category 1 — Buy Versus Internal Development

### `DMI-C1-01` — UK Driver and Vehicle Licensing Agency (DVLA): Insourcing IT & Internal Digital Delivery vs. Renewing Bundled Outsourced Contract (`PACT`)

1. **Public source URL(s) and publication date (verified live):**
   - UK Government Digital Service (GDS) official blog, *It's all about people: DVLA delivers real transformation* by Stephen Foreshew-Cain, Executive Director GDS (Oct 2, 2015): <https://gds.blog.gov.uk/2015/10/02/its-all-about-people-dvla-delivers-real-transformation/> — *Verified live via `google:browse` (full text retrieved, including interview transcripts).*
   - DVLA official blog (*Inside DVLA*), *Taking control of our future – we're driving transformation* (Sep 29, 2015): <https://insidedvla.blog.gov.uk/2015/09/29/taking-control-of-our-future-were-driving-transformation/> — *Verified via `google_search` excerpts (`google:browse` returned access notice).*
   - **DVLA Annual Report and Accounts 2015 to 2016** (GOV.UK statutory filing, Jul 19, 2016): <https://www.gov.uk/government/publications/dvla-annual-report-and-accounts-2015-to-2016/dvlas-annual-report-and-accounts-2015-to-2016> — *Verified via `google_search` excerpts/tables.*
   - **DVLA Annual Report and Accounts 2016 to 2017** (GOV.UK statutory filing, Jul 19, 2017): <https://www.gov.uk/government/publications/dvla-annual-report-and-accounts-2016-to-2017/dvlas-annual-report-and-accounts-2016-to-2017> — *Verified via `google_search` excerpts/tables.*
   - *Computer Weekly*, *DVLA looking for new CIO after completing major insourcing project* (Sep 22, 2015): <https://www.computerweekly.com/news/4500253926/DVLA-looking-for-new-CIO-after-completing-major-project> — *Verified via `google_search` excerpts (`google:browse` returned access notice).*
   - *Computer Weekly*, *DVLA brings IT back in-house after decades of outsourcing* (Oct 5, 2015): <https://www.computerweekly.com/news/4500254769/DVLA-brings-IT-back-in-house-after-decades-of-outsourcing> — *Verified via `google_search` excerpts (`google:browse` returned access notice).*
2. **Source quality tier:** `Tier 1: Official procurement / audit / regulatory` (GOV.UK statutory Annual Reports and Accounts 2015–16 & 2016–17) + `Tier 2: Primary engineering / official postmortem` (GDS & Inside DVLA official government blogs) + `Tier 4: Reputable trade journalism corroborating primary` (*Computer Weekly* interviews with CEO Oliver Morley & CTO Iain Patterson). **Vendor-marketing bias risk:** No commercial software vendor bias; **moderate internal-PR / civil-service reform bias** (GDS and DVLA championed the exit as a flagship UK Government Digital Service model).
3. **Industry and organizational context:** Public-sector **transport & motoring licensing / tax-collection agency** (`Driver and Vehicle Licensing Agency`, Executive Agency of the UK Department for Transport, headquartered in Swansea, Wales). Maintains **45+ million driver records** and **~38 million vehicle records**, collects **£6+ billion/year** in Vehicle Excise Duty (car tax), operates **65 daily citizen/business services**, and employs **5,430 FTE** (Mar 2016) / **5,351 FTE** (Mar 2017). Had **outsourced its entire IT estate for 22 years** (since 1994; 12–13 years under the bundled **PACT** — *Partners Achieving Change Together* — contract with IBM/Concentrix and Fujitsu).
4. **Decision date:** Decision made **November 2013** (per CEO Oliver Morley, *Computer Weekly* Oct 2015: *"two days after my arrival at the DVLA, in November 2013"*) and formally backed by the **DVLA Board at the start of 2014** (GDS blog: *"The board decided at the start of the year to start insourcing"*). Two-year exit and transition completed **September 11–12, 2015** *(minor 1-day discrepancy noted: Annual Report 2015–16 states Sep 11, 2015; Inside DVLA & Computer Weekly state Sep 12, 2015)*.
5. **Available alternatives:**
   - **Renew bundled single-supplier / prime-contractor IT outsourcing (status quo `PACT`):** Continue buying IT operations, maintenance, and software changes through IBM/Concentrix and Fujitsu.
   - **Re-tender into disaggregated outsourcing (`SIAM` / "tower" models):** Replace PACT with Service Integration and Management (SIAM) + multi-vendor tower contracts (explicitly evaluated by Morley & team per *Computer Weekly*, Sep–Oct 2015).
   - **Insource / build internal IT & software delivery capability (selected):** Exit PACT entirely, TUPE-transfer operational IT staff into DVLA, manage ~300 underlying third-party contracts directly, and selectively commission small specialist digital suppliers rather than a single prime integrator.
6. **Actual decision:** **Build / Insource.** DVLA became the **first UK central-government agency to exit a mega-scale bundled IT contract** and bring IT management, operations, and agile software delivery fully in-house (completed Sep 11–12, 2015), taking over **400+ IT roles**, **300 contracts** (>180 completed or re-procured before exit), and **600 technical tools** supporting 65 daily services.
7. **Identified decision authority:** **DVLA Board** (Non-Executive Chair, Chief Executive & Agency Accounting Officer **Oliver Morley**, 3 Non-Executive Directors, 6 Executive Directors), operating under a DfT framework agreement. Technical execution led by **CTO Iain Patterson** (on loan from GDS) and DVLA's Information Technology Directorate (ITD), with **Cabinet Office / GDS (Liam Maxwell)** and **Crown Commercial Service (CCS)** advisory support.
8. **Documented decision criteria:**
   - **Control over digital transformation & change velocity:** Removing commercial "change-request" friction where every small service tweak had to go through the prime contractor and was often *"not commercially viable."*
   - **Eliminating "black box" opacity & vendor lock-in:** Regaining direct visibility into architecture, technical debt, and sub-contracts.
   - **Consolidating fragmented delivery:** Eliminating duplicated test layers (Fujitsu test team + IBM/Concentrix test team + DVLA UAT team → single integrated team).
   - **Direct cost reduction & efficiency mandates:** Meeting UK Spending Review 2015 efficiency targets (10% / £40.5M by 2015–16 vs. 2013–14 baseline; 14% by Mar 2017; 34% by Mar 2020).
   - **Ability to modernize legacy mainframe (`Drivers90`, 25 years old)** via agile in-house teams + small specialist suppliers.
9. **Financial considerations:**
   - **Prior outsourced contract (`PACT`) value** (`gds.blog.gov.uk`, Oct 2, 2015): **~GBP £230 million per year**.
   - **Inside DVLA reported exit savings** (`insidedvla.blog.gov.uk`, Sep 29, 2015): **~GBP £70 million** saved on avoided re-tendering + **~GBP £22.5 million per year** ongoing savings.
   - **Statutory FY 2015–16 agency-wide efficiency** (DVLA Annual Report 2015–16): net operating expenditure fell **19% (~GBP £78 million)** against FY 2013–14 baseline of **£405M** (exceeding 10% / £40.5M target). *NOTE: bundles 5 initiatives (tax disc abolition, network modernization, NI centralization, digital channel shift, **and** PACT in-housing) — NOT purely IT savings!*
   - **Statutory FY 2016–17 YoY expenditure drop** (DVLA Annual Report 2016–17): total expenditure fell **GBP £34 million YoY** (**£485M in 2015–16 → £451M in 2016–17**), *"mainly due to the decrease in IT costs following PACT exit in 2015–16"*; net income doubled from 10% to 20% of revenue (£564M total income). Spending Review efficiency hit **18.2% (~£45M)** vs. 14% target, with **>60% of hardware/software contracts removed**.
   - **Discrepancy flagged:** *Computer Weekly* (Sep 22, 2015) reported **"about £300m in savings"** without period or baseline definition—far higher than DVLA's own blog (~£70M re-tender + £22.5M/yr) and statutory Annual Reports (£34M YoY drop in FY 2016–17). Do **not** treat £300M as verified net cash savings.
10. **Switching and implementation costs:**
    - **2-year transition programme** (late 2013 / early 2014 → Sep 2015) led by dedicated Exit Project Director (Tim Daley) + loaned GDS CTO (Iain Patterson).
    - **TUPE workforce uncertainty:** Legal mechanism transferred **270–320** projected supplier staff (*Computer Weekly*: **>300 staff** moved from IBM/Concentrix/Fujitsu), but final opt-in headcount was legally unknown until the morning of cutover—requiring DVLA to pre-build and fund a contingency **emergency operations team** in case key specialists declined to transfer.
    - **Contractual unpicking:** Unbundling **"black box"** sub-contracts required closing/re-procuring **180+ to 300 third-party contracts** and taking on **600 technical tools** with final-week supplier negotiations.
    - **Direct cash transition/exit budget:** **`Not publicly disclosed`** as a standalone line item in the retrieved annual-report excerpts.
11. **Organizational incentives:**
    - **UK Coalition/Conservative Cabinet Office & GDS policy push:** Strong political mandate (post-2010 spending cuts + Liam Maxwell / GDS "digital by default") to break up mega-outsourcing oligopolies (*"80% of central government ICT work undertaken by 18 suppliers"* per NAO 2011).
    - **Agency Executive / CEO mandate:** Incoming CEO Oliver Morley (ex-National Archives) had a clean slate and strong efficiency target (30% by Mar 2017 vs. 2013–14 baseline) with zero sunk-cost loyalty to legacy prime contractors.
    - **Regional talent / Swansea ecosystem incentive:** Building permanent civil-service software jobs in Swansea (partnerships with local universities and TechHub Swansea).
12. **Risk and accountability:**
    - **Residual public risk:** GDS explicitly articulated the core accountability asymmetry: *"Outsourcing has, for far too long, been seen as a way to mitigate risk – 'If the service doesn't work then it's not our fault, it's theirs!' ... it's government you blame and not a company off the M4 corridor. Government always carries the risk."*
    - **Cutover & service-continuity risk:** Zero-downtime cutover required on services collecting £6B/yr in VED and managing 45M+ driver records. Mitigated via parallel emergency operations team and 12–18 months of incremental capability build. Post-exit availability (FY 2016–17): **99.9%** across all 4 core online services (vs. 99.5% target).
    - **Ongoing security/fraud risk:** Retained directly in-house (Annual Report 2015–16 flags data breaches, fraud/error, and IT security during legacy transition).
13. **Stated reasons:**
    - PACT had become *"a major blocker to their digital transformation plans"* — every minor change required a formal contract change order, turning DVLA's IT team into a passive contract-assurance unit.
    - Re-tendering savings (~£70M) + ongoing savings (~£22.5M/yr) vs. renewing/re-tendering a £230M/yr bundled contract.
    - Unbundling ~300 contracts and building agile in-house teams enabled modernizing the 25-year-old `Drivers90` mainframe and commissioning small specialist suppliers when needed.
14. **Independently supported explanations:**
    - **Documented facts:** (a) FY 2016–17 statutory total expenditure **actually fell £34M YoY** (£485M→£451M), explicitly attributed mainly to lower IT costs post-PACT exit; (b) **>60%** of hardware/software contracts were eliminated post-exit; (c) **digital/automated transaction take-up jumped** from **74.8% (Mar 2014) → 87.8% (Mar 2015) → 92.3% (Mar 2016) → 96.2% (Mar 2017)** with **99.9%** uptime; (d) **10 new online services** launched in FY 2015–16 alone (e.g., abolition of paper licence counterpart, online penalty payments).
    - **Analytical inference:** Exiting a mature mega-outsourcing contract worked here because DVLA retained a **stable, co-located Swansea workforce eligible for TUPE transfer**, enjoyed **rare central-government political/CCS backing**, and converted a rigid, change-request-priced monopoly into an internal platform team plus competitive small-vendor sourcing—achieving simultaneous cost reduction and delivery velocity.
15. **Alternative explanations:**
    - **Concurrent policy simplifications drove part of the headline savings:** Abolition of the paper tax disc (Oct 2014) and paper driving-licence counterpart (Jun 2015) eliminated massive physical printing/postal/intermediary costs, confounding the £78M FY 2015–16 agency-wide savings claim.
    - **Timing / contract-expiration leverage:** Waiting for the 12–13-year PACT contract's natural expiry (Sep 2015) avoided punitive early-termination fees—making insourcing far cheaper than it would have been mid-contract.
    - **Counterfactual vendor re-pricing:** Competitive re-bidding into a leaner tower/SIAM contract *might* also have captured part of the £22.5M/yr savings (without testing a formal RFP against the in-house bid, the exact pure-insourcing delta vs. best-new-vendor cannot be isolated).
    - **Unverified £300M headline figure:** Trade press cited £300M without reconciling it to statutory accounts or specifying time horizon.
16. **Missing evidence:**
    - **No independent National Audit Office (NAO) post-exit value-for-money audit** specifically quantifying PACT exit costs vs. counterfactual SIAM/tower RFP bids.
    - Exact **one-time commercial exit/transition spend** (external advisers, emergency standby team, legal fees, redundant tools).
    - Disaggregated **FY 2015–16 £78M savings breakdown** separating PACT exit from tax-disc abolition and channel shift.
    - **Long-term 5–10 year retrospective** (e.g., post-2020 civil-service engineering wage pressure, contractor spend rebound, and `Drivers90` mainframe decommissioning status).
    - Reconciliation of *Computer Weekly*'s **£300M** claim against DVLA's **£70M + £22.5M/yr** and statutory **£34M YoY** drop.
17. **Potentially transferable decision rule:**
    > **When a multi-year bundled IT outsourcing contract approaches natural expiry, treat "build/insource" as a first-class option alongside vendor re-tendering whenever:** (1) the organization **retains ultimate public/regulatory accountability** for outages regardless of SLA penalties, (2) vendor **change-request friction** is blocking core product/digital iteration, (3) a **capable incumbent supplier workforce is co-located and legally transferable** (e.g., TUPE) to prevent knowledge loss, and (4) you have a **2-year lead time + contingency operations team** to unpick "black box" sub-contracts without service interruption.
18. **Conditions under which that rule fails:**
    - Mid-contract exit where early-termination penalties wipe out multi-year operating savings.
    - Organizations unable to match private-sector engineering compensation or retain specialized technical staff (creating chronic contractor backfill that replicates outsourcing at higher cost).
    - Small agencies/firms whose IT scale cannot justify a permanent internal platform team, security ops, and direct management of 100+ sub-contracts.
    - Offshore or non-transferable supplier teams where staff cannot/will not transition, turning cutover into a high-risk knowledge-loss event.
19. **Evidence strength and limitations:** **`Strong`**. Anchored by **Tier 1 UK statutory Annual Reports & Accounts (2015–16 & 2016–17)** confirming expenditure drops, 99.9% uptime, and >60% contract rationalization, triangulated with **Tier 2 GDS & DVLA primary accounts** and **Tier 4 *Computer Weekly* reporting**. **Limitations:** No standalone NAO value-for-money audit isolating pure insourcing savings from concurrent policy reforms (tax-disc abolition) or counterfactual SIAM bids; one-time exit costs and exact TUPE headcount reconciliation (270–320 vs. >300 vs. 400+ roles) are imperfectly disclosed; minor date/savings discrepancies flagged transparently above.

---

### `DMI-C1-02` — Monzo Bank Limited: Two-Stage Buy-Then-Build Decision for UK Faster Payments (FPS) Gateway

1. **Public source URL(s) and publication date (verified live):**
   - Monzo incident postmortem, *We had problems with bank transfers on 30th May. Here's what happened and how we're fixing it for the future* (Jun 19, 2019): <https://monzo.com/blog/2019/06/20/why-bank-transfers-failed-on-30th-may-2019> — *Verified live via `google:browse` (substantial text retrieved; tail truncated).*
   - Monzo announcement, *We recently brought our Faster Payments connection in-house* by James Berry, Payment Scheme Manager (Dec 15, 2019): <https://monzo.com/blog/bringing-our-faster-payments-connection-in-house> — *Verified live via `google:browse` (full text retrieved).*
   - Monzo engineering deep-dive, *How we moved our Faster Payments connection in-house* by Wayne Tsai, Backend Engineer (May 13, 2020): <https://monzo.com/blog/how-we-moved-our-faster-payments-connection-in-house> — *Verified live via `google:browse` (full text retrieved).*
   - Monzo Annual Report 2019 PDF: <https://monzo.com/static/docs/annual-report-2019.pdf> (Feb 28, 2019 FY end) — *Verified via `google_search` excerpts for customer/headcount/equity metrics.*
   - Corroborating journalism (*The Guardian*, Sep 4, 2020): <https://www.theguardian.com/money/2020/sep/04/monzo-bank-fees-cash-withdrawals> — *Verified live via `google:browse` (full text retrieved; confirms 1.6M→3.9M customer growth FY2019–FY2020).*
2. **Source quality tier:** `Tier 2: Primary engineering / official postmortem / financial disclosure` (official regulated UK bank engineering postmortems, incident report, and annual report), corroborated with `Tier 4` press (*The Guardian*) for scale/financial context. **Vendor-marketing bias risk:** Low for vendor promotion (Monzo sells retail banking, not FPS gateway software), though **moderate self-presentation / reputational bias** exists—Monzo framed the June 2019 postmortem as a customer-trust commitment after an embarrassing outage.
3. **Industry and organizational context:** Regulated retail digital banking / UK fintech (`Monzo Bank Limited`, authorized by the PRA and regulated by the FCA & PRA). Rapidly scaling challenger bank: **1.6 million customers** and **713 employees** at FY2019 end (Feb 28, 2019), growing to **3.9 million customers** by FY2020 end (Feb 29, 2020) with **£113.8m net loss** in FY2020 (*The Guardian*, Sep 2020). Operates primarily on AWS cloud infrastructure.
4. **Decision date:** **Two-stage decision:**
   - Stage 1 (Buy/Outsource): **2017** (current account launch).
   - Stage 2 (Build In-House): Internal project initiated **~late 2018** (*"a project that started over a year ago"* per Dec 15, 2019 post); publicly committed **June 19, 2019** (following the May 30, 2019 outage); certified **early October 2019**; cutover completed **November 2, 2019**.
5. **Available alternatives:**
   - **Buy / Outsource (status quo from 2017):** Rely on an unnamed third-party provider's "off-the-shelf" Faster Payments Gateway (active-standby configuration requiring ~15 min manual failover).
   - **Build in-house:** Develop a proprietary Faster Payments Gateway running on Monzo-operated physical data-center servers, directly connecting to the FPS Hub with in-house Hardware Security Modules (HSMs), active-active redundancy, and per-message store-and-forward ("stand-in").
   - *(Note: Switching to a different third-party gateway vendor was not explicitly documented as evaluated.)*
6. **Actual decision:** **Buy first (2017), then Build in-house (2018–2019).** In 2017 Monzo built its own FPS *Processor* (and Mastercard processor) but outsourced the FPS *Gateway*. In 2018–2019 Monzo built and deployed its own active-active replicated Go-monolith FPS Gateway across two physical data centers, cutting over from the third-party provider on **November 2, 2019** (completing within the first hour of a 3-hour maintenance window).
7. **Identified decision authority:** **Not named as an individual executive**; executed as a cross-functional initiative across Monzo's **Payments, Platform (including a newly formed specialist data-center squad), Customer Operations, and Risk & Compliance teams**, with advisory input from TransferWise (now Wise), Pay.UK, and Vocalink (May 2020 post). External regulatory/scheme authority: **FPS / Pay.UK certification** required prior to cutover.
8. **Documented decision criteria:**
   - **Stage 1 (2017 — Buy):** Time to market for launching UK current accounts; abstraction of complex accredited cryptographic requirements (HSMs) and stand-in functionality that a small team lacked expertise to build.
   - **Stage 2 (2018–2019 — Build):** Elimination of "black box" third-party opacity and operational limits; incident-response control; active-active zero-downtime deployment (vs. active-standby ~15-min manual failover and frequent maintenance windows); per-message stand-in durability (DRBD replication across 6 SSDs per DC); observability (10-second metrics, 60-second paging, BigQuery live message logging); 5-year+ payment volume headroom.
9. **Financial considerations:**
   - Direct vendor gateway fees, internal build cost, data-center CapEx/OpEx, HSM hardware cost, and estimated ROI/payback: **`Not publicly disclosed`**.
   - Organizational financial context (FY2019–FY2020): raised **£105m equity capital** in FY2019 plus **£113m** post-year-end (Annual Report 2019); **£113.8m annual loss** in FY2020 (*The Guardian*, Sep 2020). Notice Monzo also covered customer fees / provided emergency funds during the May 30, 2019 outage, amount **`Not publicly disclosed`**.
10. **Switching and implementation costs:**
    - Non-monetary costs extensively documented: project spanned **>1 year** from start to Nov 2, 2019 cutover.
    - Required forming a **new specialist data-center squad** inside the Platform team (Monzo previously ran applications solely in AWS, with only routing/switching gear in physical data centers).
    - Physical infrastructure build: 2 data centers × 3 servers × 2 SSDs (DRBD 6-disk replication), 4 HSMs (2 per DC), 4 redundant physical links to FPS hubs (2 per DC).
    - Architectural exception: deliberately departed from Monzo's Go microservices + Kubernetes norm to build replicated Go monoliths orchestrated with Docker/Docker Compose inside isolated VMs to avoid consensus complexity.
    - Built a custom "mock" FPS hub for testing, underwent formal **FPS certification** (completed early Oct 2019), load tests for 5-year+ projected volumes, failure drills, and a 3-hour scheduled cutover window.
    - Ongoing cost noted explicitly: *"current deployment process for the data centre is also a bit cumbersome."*
11. **Organizational incentives:**
    - High customer-trust / brand positioning ("most recommended UK bank" per YouGov in FY2020) amplified reputational damage from bank-transfer outages.
    - Engineering culture strongly favored owning core payment rails (already built Mastercard processor and FPS processor in-house; Wayne Tsai: *"we are very proud of our team"*).
    - Venture-backed growth trajectory (raised £218m across FY2019/post-year-end) reduced short-term cash sensitivity relative to uptime/scalability risk.
12. **Risk and accountability:**
    - **Regulatory/scheme accountability:** As a PRA/FCA-regulated UK bank and direct FPS participant, **Monzo—not the outsourced gateway vendor—bore customer-facing accountability** when the vendor corrupted ~25% of messages on May 30, 2019 (09:54–19:20 BST), delaying 25% of outbound payments and causing 44% of inbound payments to be credited and then reversed.
    - Shifting in-house traded *third-party vendor failure risk* for *internal operational/cryptographic/hardware risk* (mitigated via 4 HSMs, active-active dual DCs, 6-disk DRBD replication, and 24/7 payments on-call rotation).
13. **Stated reasons:**
    - *"We chose to use a third party in 2017 as it let us offer bank transfers to our customers quickly."* (May 2020)
    - *"As we grew, we started to push up against the operational limits of our provider."* + *"we wanted to be in more control of incidents... bringing the gateway within Monzo would let us react more effectively."* (May 2020)
    - *"The bank transfers incident we saw on 30th May wasn't the only issue we've had with our third party Gateway, but it highlighted the importance of reliability with all of our 'critical' outsourced suppliers."* (Dec 2019)
    - Three years of operating FPS gave Monzo the internal expertise needed to tackle HSMs and scheme certification.
14. **Independently supported explanations:**
    - **Documented facts:** (a) Monzo deliberately outsourced the FPS gateway in 2017 while building the processor; (b) on May 30, 2019, a third-party gateway bug corrupted ~25% of payment messages and Monzo had to wait for the vendor to restart servers (the vendor initially restarted only *one* of two server sets); (c) the Dec 2019 post explicitly states the in-house replacement project *"started over a year ago"* (i.e., **late 2018, before the May 30, 2019 outage**); (d) Monzo successfully achieved FPS certification in Oct 2019 and cut over Nov 2, 2019.
    - **Analytical inference:** This is a textbook **capability-and-scale crossover** ("buy-then-build"). The May 2019 outage did not *originate* the build decision, despite the June 2019 public blog framing (*"we're committing to replacing this third party"*); rather, it accelerated and publicly anchored a transition already initiated because Monzo had outgrown an active-standby black-box supplier and had accumulated the domain expertise and capital to internalize critical infrastructure.
15. **Alternative explanations:**
    - **Unit-economics optimization:** Monzo's 2017 annual report notes *"having built direct connections into Mastercard and Faster Payments, our unit economics will improve dramatically"*—suggesting per-transaction third-party gateway fees likely also motivated insourcing, even though the 2019–2020 engineering posts emphasized reliability/control rather than fee savings.
    - **Competitive/peer benchmarking:** Advisory help from TransferWise/Pay.UK/Vocalink indicates peer challenger fintechs had already normalized direct in-house FPS gateways.
    - **Engineering empire-building / "not invented here" (possible but weak):** Unlikely to be the sole driver given the verified, severe May 30, 2019 third-party corruption outage and concrete active-standby architectural limits.
16. **Missing evidence:**
    - **All direct financial data** (third-party vendor pricing/fees, internal engineering salaries allocated, data-center colocation lease, HSM hardware cost, customer compensation costs from May 30, 2019).
    - Identity of the replaced third-party FPS gateway vendor.
    - Whether Monzo formally issued an RFP to evaluate *other* third-party active-active FPS gateway vendors before committing to build in-house.
    - Post-2020 uptime/incident frequency comparison (e.g., SLA delta) vs. the pre-2019 vendor period.
    - Exact internal decision-maker sign-off (CTO/CEO/Board Risk Committee minutes).
17. **Potentially transferable decision rule:**
    > **Use "buy-then-build" for regulated, specialized infrastructure that blocks time to market at small scale:** outsource the complex, accredited boundary layer initially to launch and learn the domain safely, while owning the core business processor; revisit and **build in-house** once (a) you have accumulated multi-year operational expertise, (b) growth pushes against the vendor's operational ceiling (e.g., failover latency, black-box debugging, or maintenance windows), and (c) you retain sole regulatory/customer accountability for vendor failures.
18. **Conditions under which that rule fails:**
    - Small or capital-constrained firms unable to hire specialized staff (e.g., HSM/cryptography, physical data-center ops) and absorb a >1-year certification and dual-infrastructure build.
    - Non-core or low-criticality integrations where an outage carries minimal customer, brand, or regulatory impact.
    - Markets where competing third-party vendors already offer transparent, active-active, multi-region SLAs at low marginal cost (making vendor switching cheaper than building).
19. **Evidence strength and limitations:** **`Moderate`**. Strong primary technical detail, exact incident telemetry, explicit two-stage rationale, and corroborated organizational scale—plus an insightful framing discrepancy caught between the June 2019 outage commitment and December 2019 project start date. **Limitations:** Rated `Moderate` rather than `Strong` because **zero direct financial figures** (vendor fees vs. build/ops TCO) are publicly disclosed, and no alternative third-party vendor evaluation is documented.

---

### `DMI-C1-03` — Dropbox, Inc.: Building Custom Exabyte Storage ("Magic Pocket") Instead of Staying on Amazon S3

1. **Public source URL(s) and publication date (verified live):**
   - Dropbox, Inc. **SEC Form S-1 Registration Statement** (filed Feb 23, 2018): <https://www.sec.gov/Archives/edgar/data/1467623/000119312518055809/d451946ds1.htm> — *Verified live via `google_search` excerpts (full S-1 HTML too large for single `google:browse` call; key MD&A cost-reduction figures cross-verified via Data Center Knowledge below).*
   - Dropbox Tech Blog, *Scaling to exabytes and beyond* by Akhil Gupta (Mar 14, 2016): <https://dropbox.tech/infrastructure/magic-pocket-infrastructure> — *Verified live via `google:browse` (full text retrieved).*
   - Dropbox Tech Blog follow-up, *Improving storage efficiency in Magic Pocket, our immutable blob store* (Apr 2, 2026): <https://dropbox.tech/infrastructure/improving-storage-efficiency-in-magic-pocket-our-immutable-blob-store> — *Verified live via `google_search` excerpts (documents ongoing 2026 fragmentation/compaction engineering overhead).*
   - *Data Center Knowledge*, *Here's How Much Money Dropbox Saved by Moving Out of the Cloud* by Yevgeniy Sverdlik (Feb 28, 2018): <https://www.datacenterknowledge.com/cloud/here-s-how-much-money-dropbox-saved-by-moving-out-of-the-cloud> — *Verified live via `google:browse` (full text retrieved; directly reports S-1 "Infrastructure Optimization" figures).*
2. **Source quality tier:** `Tier 1: Official procurement / audit / regulatory` (SEC Form S-1 audited financial disclosures) + `Tier 2: Primary engineering / official postmortem` (Dropbox Tech Blog, 2016 & 2026) + `Tier 4` reputable trade journalism (*Data Center Knowledge*, 2018) quoting S-1 MD&A figures. **Vendor-marketing bias risk:** Moderate **IPO-narrative bias** in S-1 (incentive to highlight margin expansion from 2015→2017) and employer-branding bias in engineering blog; however, SEC filings carry statutory liability for material misstatements.
3. **Industry and organizational context:** Consumer & enterprise cloud file storage and collaboration (`Dropbox, Inc.`, founded 2008, San Francisco, CA). At announcement of Magic Pocket completion (Mar 2016): **500M+ registered signups**, **500+ petabytes** of user data (12× growth from ~40PB in 2012). By S-1 filing (Feb 2018): **11M+ paying users**, **>1 exabyte** stored, revenue of **$603.8M (2015)**, **$844.8M (2016)**, **$1,106.8M (2017)**. Always operated a **hybrid architecture**: metadata/web servers in managed data centers, file blocks on Amazon S3.
4. **Decision date:** Proof-of-concept prior to **summer 2013**; major initiative launched **summer 2013**; dark launch **August 2014**; production launch **February 27, 2015**; >90% migration milestone hit **October 7, 2015** (ahead of Oct 30, 2015 target). Financial outcomes disclosed in S-1 filed **February 23, 2018**.
5. **Available alternatives:**
   - **Buy (status quo):** Continue storing 100% of file-block content on **Amazon Web Services (Amazon S3)**.
   - **Open-source assembly:** Adopt existing open-source distributed storage software (*explicitly considered and rejected*: *"nothing in the open source community that's proven to work reliably at our scale"* — Gupta, 2016).
   - **Build in-house (selected):** Design and build custom hardware + software exabyte-scale blob storage system (**Magic Pocket**) in colocation data centers (California, Texas, Virginia), while retaining selective AWS footprint (~10%, including Europe).
6. **Actual decision:** **Build custom in-house infrastructure (hybrid, not 100% exit).** Built **Magic Pocket** from scratch over ~2.5 years to store and serve **>90% of user data** (achieved Oct 7, 2015), while **retaining AWS for ~10% of data** (European data residency in Germany and US edge regions where Dropbox lacked its own facilities).
7. **Identified decision authority:** **Executive / engineering leadership** — CEO Drew Houston and CTO Aditya Agarwal (former Facebook engineer; quoted in 2016 *Wired*/trade reporting on cloud vendor margin), executed by Dropbox's Storage/Infrastructure Engineering org (author Akhil Gupta). Exact board-vote date not publicly disclosed.
8. **Documented decision criteria:**
   - **Unit economics at scale** (customizing both hardware and software for a unique block-storage workload, eliminating cloud-provider margin).
   - **Product performance differentiation** (end-to-end stack tuning for sync/upload/download speed).
   - **Extreme durability & availability** (design targets: **>99.9999999999%** [12 nines] annual data durability, **>99.99%** availability, encryption at rest).
   - **Maturity/reliability at exabyte scale** (disqualified existing open-source storage systems in 2013).
   - **Geographic proximity / residency** (justified retaining ~10% on AWS rather than building European colocation DCs).
9. **Financial considerations:**
   - **Company scale & cost of revenue (S-1, Feb 2018):** Revenue **$603.8M (2015)** → **$844.8M (2016)** → **$1,106.8M (2017)**; Net loss **-$325.9M (2015)** → **-$210.2M (2016)** → **-$111.7M (2017)**; Free Cash Flow **-$63.9M (2015)** → **+$137.4M (2016)** → **+$305.0M (2017)**. Cost of revenue reported in S-1 excerpt: **$407.4M (2015)** → **$390.6M (2016)** *(with 2017 down $21.7M or 6% YoY per S-1 quote in Data Center Knowledge / Quobyte)*.
   - **Documented "Infrastructure Optimization" savings (S-1 as quoted verbatim by *Data Center Knowledge*, Feb 28, 2018):**
     - **2016 AWS bill reduction:** **-$92.5 million**; **net infrastructure cost decrease** (after colo & other costs): **USD $39.5 million** (overall cost of revenue fell $16.8M / 4% vs. 2015).
     - **2017 net infrastructure cost decrease:** **USD $35.1 million** (overall cost of revenue fell $21.7M / 6% vs. 2016).
     - **Combined 2-year net infrastructure cost savings (2016–2017):** **USD $74.6 million** (*often rounded to "$75M" in secondary press*).
     - **Gross margin expansion** (2015→2017, cited across secondary S-1 analyses e.g. HostDime/ZDNet): **~33% (2015) → ~54% (2016) → ~67% (2017)**. *(Note: exact 2015–2017 GAAP gross margin lines derived from Cost of Revenue / Revenue = 1 − 407.4/603.8 = 32.5% in 2015; 1 − 390.6/844.8 = 53.8% in 2016; 1 − 368.9/1106.8 = 66.7% in 2017.)*
   - **Upfront R&D / engineering salary cost & total CapEx dedicated exclusively to building Magic Pocket:** **`Not publicly disclosed`** as a standalone line item.
10. **Switching and implementation costs:**
    - **~2.5 years** from summer 2013 project kick-off to Oct 2015 >90% migration (plus pre-2013 PoC).
    - **6 months of dual-writing / extra backups** during "dark launch" (Aug 2014–Feb 2015).
    - **"BASE Jump" hardware sprint (Apr–Oct 2015):** rapid installation of custom racks across 3 U.S. regional colo centers (hitting physical loading-dock limits) and building a custom network transferring **>0.5 Tbps** peak.
    - **Custom software & hardware lifecycle burden** persisting **10+ years later**: e.g., SMR drive engineering (2018), cold-tier erasure coding (2019), Object Store batching abstraction to cut remaining S3 API bills (2022), seventh-gen server refresh (2025), and **2025–2026 fragmentation incident** forcing an emergency L2 dynamic-programming compaction rewrite (Apr 2026 post).
    - Also included **inactive-user data deletion**, which Data Center Knowledge notes *"contributed a significant chunk"* of the reported savings (confounding pure build-vs-buy savings!).
11. **Organizational incentives:**
    - Pre-IPO margin pressure: Dropbox had negative FCF (-$63.9M) and -$325.9M net loss in 2015 with ~32.5% gross margin—untenable for a SaaS/cloud IPO comparable set.
    - Engineering-founder culture (*"Dropbox was founded by engineers, and the ethos of technical innovation is fundamental"*) and former hyperscaler leadership (CTO Aditya Agarwal ex-Facebook).
    - Strategic independence from **Amazon/AWS**, a potential long-term enterprise infrastructure competitor.
12. **Risk and accountability:**
    - **Catastrophic data-loss risk:** As a consumer/business file host, losing user data would be existential—mitigated by 6-month dark launch, dual-region mirroring, encryption at rest, and 12-nines durability design (achieved migration with *no major service disruptions or data loss*).
    - **Execution & CapEx lock-in risk:** Multi-year upfront hardware commitments in leased colo facilities (CA, TX, VA) replace variable OpEx with fixed CapEx and depreciation; ongoing operational bugs (e.g., 2025–2026 volume fragmentation raising raw storage overhead) land squarely on internal engineering teams.
    - **Public-market accountability:** SEC S-1 disclosures subject management to investor scrutiny and statutory liability.
13. **Stated reasons:**
    - **Performance differentiation:** End-to-end customization of hardware + software stack for Dropbox's specific block-storage workload.
    - **Unit economics at scale:** Leveraging 500PB+ / exabyte scale to capture cloud-provider margin (*"Nobody is running a cloud business as a charity"* — Agarwal).
    - **No viable OSS alternative** proven reliable at Dropbox's scale in 2013.
14. **Independently supported explanations:**
    - **Documented facts:** (a) Dropbox had a **massive, predictable, single-workload core product** (4-MB block storage, 500PB+ in 2016 → >1EB by 2018); (b) AWS S3 bills fell $92.5M in 2016, yielding **$74.6M net two-year Infrastructure Optimization savings** (2016–2017) alongside gross margin rising from **32.5% (2015) to ~66.7% (2017)**; (c) Dropbox did **not** exit AWS entirely—it retained ~10% on AWS where scale/geography did not justify owned DCs; (d) **inactive-user data deletion** was bundled inside the same "Infrastructure Optimization" accounting bucket (*Data Center Knowledge*, 2018).
    - **Analytical inference:** Pure build-vs-buy savings are *somewhat smaller* than the headline $74.6M figure because the figure commingles **data deletion** and omits **isolated R&D engineering payroll** over 2013–2015—yet the dramatic gross-margin shift (from ~33% to ~67% while revenue nearly doubled from $604M to $1.11B) independently confirms that building custom storage generated substantial, sustained unit-cost leverage at exabyte scale.
15. **Alternative explanations:**
    - **Data cleanup / demand-side optimization:** Deleting years-old inactive accounts simultaneously reduced storage volume regardless of platform (S3 vs. Magic Pocket).
    - **Revenue growth & operating leverage:** Revenue rose 83% (2015→2017), improving fixed-cost absorption across non-storage components of cost of revenue.
    - **Sunk-cost / IPO narrative optimization:** Bundling infrastructure changes and account cleanup under a single "Infrastructure Optimization" line item made the pre-IPO gross-margin story maximally compelling.
16. **Missing evidence:**
    - Exact **standalone Magic Pocket R&D engineering cost**, total dedicated server/colo CapEx, and **payback period** (S-1 combines R&D across the whole company).
    - Exact **dollar split** between (a) moving off AWS S3 onto Magic Pocket vs. (b) deleting inactive users' data.
    - Counterfactual **AWS Enterprise Discount Program (EDP) / volume-negotiated S3 quote** (did Dropbox evaluate negotiated multi-year S3 pricing vs. building?).
    - Direct verbatim HTML verification of the exact MD&A paragraph inside the 2018 S-1 (S-1 HTML truncated past summary sections in `google:browse`; figures cross-checked across *Data Center Knowledge*, *Quobyte*, and *HostDime*).
17. **Potentially transferable decision rule:**
    > **Consider building custom infrastructure to replace a third-party cloud service only when ALL four conditions hold:** (1) the workload is a **single, predictable, massive-scale core cost driver** (where vendor margin materially compresses gross margins), (2) off-the-shelf/open-source options fail reliability or workload-specific requirements at that scale, (3) you have **elite systems-engineering talent and sufficient balance-sheet runway** to fund a multi-year parallel build (including 2× dual-run migration costs), and (4) you adopt a **hybrid boundary**, keeping the cloud vendor for low-scale regions or compliance/edge footprints where building would lose money.
18. **Conditions under which that rule fails:**
    - Smaller or rapidly pivoting firms with unpredictable/bursty workloads (fixed CapEx & colo leases destroy agility and utilization).
    - Non-differentiating, multi-purpose IT workloads where hyperscaler managed services beat in-house staffing costs.
    - When the vendor offers aggressive committed-use discounts that collapse the margin gap below the total cost of internal engineers, hardware refresh cycles, and day-two bugs (such as Magic Pocket's 2025–2026 fragmentation incident).
19. **Evidence strength and limitations:** **`Strong`**. Rare combination of audited **Tier 1 SEC S-1** financials, **Tier 2** decade-long primary engineering postmortems (2016–2026), and independent **Tier 4** trade-press corroboration. **Limitations:** Reported $74.6M savings mixes Magic Pocket migration with inactive-data deletion and excludes disaggregated R&D labor; S-1 verbatim MD&A paragraph was corroborated via trade reporting rather than full raw HTML parse; no counterfactual negotiated AWS pricing disclosed.

---

#### Category 2 — Paid Versus Free Alternatives

### `DMI-C2-01` — CERN: Microsoft Alternatives (MAlt) Project & Facebook Workplace → Mattermost Migration

1. **Public source URL(s) and publication date (verified live):**
   - CERN official announcement, *Migrating to open-source technologies* by Emmanuel Ormancey (Jun 12, 2019): <https://home.cern/migrating-open-source-technologies/> — *Verified live via `google:browse` (full text retrieved).*
   - CERN official closeout report, *Three-year MALT project comes to a close* by Andrew Purcell (Jan 17, 2022): <https://home.cern/three-year-malt-project-comes-close/> — *Verified live via `google:browse` (full text retrieved).*
   - European Commission Open Source Observatory (OSOR) case study, *CERN, an international organisation paving the way for the use of open source software in research* (Sep 24, 2020; updated Dec 10, 2021): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/cern-international-organisation-paving-way-use-open-source-software-research> — *Verified live via `google:browse` (full text retrieved).*
   - European Commission OSOR, *An open source culture* — Kopano mail pilot (Dec 18, 2019): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/open-source-culture> — *Verified live via `google:browse` (full text retrieved).*
   - European Commission OSOR, *CERN uses Mattermost* (Feb 26, 2020): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/cern-uses-mattermost> — *Verified live via `google:browse` (full text retrieved).*
   - *TechCentral.ie / IDG News Service*, *CERN bails on Facebook's Workplace, cites cost and data management concerns* (Feb 3, 2020; updated Feb 11, 2020): <https://www.techcentral.ie/cern-bails-on-facebooks-workplace-cites-cost-and-data-management-concerns/> — *Verified live via `google:browse` (full text retrieved).*
   - CERN OSPO history page: <https://opensource.cern/history/> — *Verified live via `google:browse` (partial; tail truncated).*
2. **Source quality tier:** `Tier 2: Primary engineering / official postmortem / financial disclosure` (official CERN IT department announcements and closeout) + `Tier 2` intergovernmental observatory analysis (**European Commission OSOR**) + `Tier 4` reputable IT trade journalism (*TechCentral.ie / IDG News Service*). **Vendor-marketing bias risk:** Moderate **ideological/institutional open-source advocacy bias** (CERN invented the Web and hosts an OSPO), partially offset by the **remarkably candid Jan 2022 closeout** admitting MALT shifted from wholesale replacement to *hybrid rationalization + vendor negotiation + out-of-the-box standards where markets are mature*.
3. **Industry and organizational context:** Intergovernmental particle-physics research laboratory (`CERN`, Meyrin/Geneva, Switzerland; Home of the LHC). **23 Member States** in 2020 (**25 Member States + 11 Associate Member States** as of 2026). Huge, heterogeneous, transient user base (staff, fellows, visiting university physicists, associates, students, contractors): **~40,000 mail accounts / ~60 TB mail data** (OSOR Dec 2019). Deep historical Linux/open-source expertise (OpenStack, ROOT, Indico, Invenio, Scientific Linux).
4. **Decision date:**
   - MAlt umbrella launched **~mid-2018** (*"started a year ago"* as of Jun 12, 2019); Microsoft academic-status revocation took effect **end of March 2019**; public launch **June 12, 2019**; formally **closed end of 2021** (reported **January 17, 2022**).
   - **Concrete sub-decision (Facebook Workplace → Mattermost/OSS):** Free trial started **2016**; Facebook pricing change announced **July/October 2019**; CERN exited and deleted data by **January 31, 2020** (announced **Jan 28, 2020**, revised **Feb 11, 2020**).
5. **Available alternatives:**
   - **Microsoft stack:** Pay commercial per-user licenses (>10× increase, ramped up over 10 years) **vs.** migrating/piloting free/open-source alternatives across **37 proprietary products** (e.g., **Kopano** on-prem open-source mail server with commercial support contract to replace Microsoft Exchange; softphone pilots replacing Skype for Business; Linux/OSS).
   - **Facebook Workplace (~1,000 accounts / ~150 weekly active users):** (a) **Pay** for Enterprise tier (preserving CERN SSO & admin rights), (b) **downgrade** to Facebook's free tier (losing SSO/provisioning and allowing data control/sharing outside CERN), **vs.** (c) **exit to free/OSS** self-hosted **Mattermost** (MIT-licensed) + Discourse.
6. **Actual decision:** **Hybrid shift toward Free/OSS + strict license rationalization (not 100% commercial exit).**
   - Launched **MALT** (originally *Microsoft Alternatives*, later renamed *Microservice Architecture on Libre Technology*, hiring **6 fellows** in 2019) to evaluate 37 proprietary products (by Jul 2020: 11 pilots, 15 in development, 6 prototypes, 4 evaluations).
   - **Dropped Facebook Workplace** entirely (data deleted Jan 31, 2020) in favor of **Mattermost** (and Discourse).
   - Piloted **Kopano** against Exchange for 40,000 users / 60 TB, with a Kopano vendor support contract.
   - By Jan 2022 closeout, CERN reported having **rationalized commercial licenses**, **replaced selected products where appropriate**, **negotiated improved vendor deals**, and embedded **6 governance lessons** (incl. OSPO created in 2023).
7. **Identified decision authority:** **CERN IT Department** in cooperation with the **IPT (Industry, Procurement and Knowledge Transfer) Department** and **Cloud Licence Office**. MALT project led by **Maite Barroso Lopez** (Deputy Head of CERN IT); umbrella closed under **Enrica Porcari** (Head of CERN IT). CERN procurement operates under its own intergovernmental rules (aligned with transparency/accountability/value-for-money, not bound by national EU procurement law).
8. **Documented decision criteria:**
   - Stated MAlt principles (Jun 2019): (1) deliver the same service to every category of CERN personnel (no two-tier licensing); (2) avoid vendor lock-in; (3) *"keep hands on the data"* (data sovereignty/privacy/SSO control); (4) address common use cases.
   - OSOR-documented OSS evaluation criteria: open-source community size, availability of commercial support, governance model (risk of small-vendor buyout/relicensing), TCO, long-term viability, ease of use.
   - Jan 2022 closeout added: clear user **eligibility criteria**, **accounting** (knowing full TCO), **standardization** (preferring out-of-the-box software in mature markets to avoid customization debt).
9. **Financial considerations:**
   - Microsoft contract change (effective end of March 2019): revoked academic status and moved to per-user licensing, **"increasing the license costs by more than a factor of ten"** (with a **10-year ramp-up profile** negotiated) — **absolute CHF/EUR dollar baseline and total Microsoft bill: `Not publicly disclosed`**.
   - Facebook Workplace Enterprise paid option: **`Not publicly disclosed` by CERN** (*a secondary Medium commentary cited in search quoted $8/user/month list pricing = ~$96,000/yr for 1,000 accounts, explicitly flagged as non-CERN source*).
   - MALT staffing: **6 fellows hired** in 2019 (**CHF/EUR salary cost and Kopano support contract value: `Not publicly disclosed`**).
   - Total realized CHF/EUR savings by MALT close (Dec 2021): **`Not publicly disclosed`**.
10. **Switching and implementation costs:**
    - 3-year dedicated umbrella project (**2019–2021**) staffed with **6 fellows** plus IT/IPT coordination.
    - Running a full-scale parallel **Kopano on-premises pilot** matching Exchange's size (**40,000 users, ~60 TB mail data**) plus paying a commercial support contract to Kopano.
    - **Note on partial/mixed reality:** CERN's Jan 2022 closeout explicitly reframed MALT away from "replace all Microsoft" toward *"rationalise licenses, identify alternative software where appropriate and negotiate improved licensing deals."* Even Microsoft-focused MAlt was renamed to *Microservice Architecture on Libre Technology* (MALT).
    - Facebook Workplace exit had **low switching cost** precisely because it was a non-core trial (150 weekly active users) and Mattermost/Discourse were already deployed or Slack-compatible.
11. **Organizational incentives:**
    - CERN's structural **transient academic/user population** (tens of thousands of unpaid external university users) made **per-user commercial SaaS/cloud pricing economically toxic** compared to flat "academic campus" site licenses.
    - Strong **scientific/open-culture ethos** and member-state public-funding accountability made member states sensitive to paying >10× higher recurring fees to U.S. proprietary vendors.
    - Staff resistance to **Facebook** specifically (Cambridge Analytica privacy distrust) lowered internal friction to exit Workplace.
12. **Risk and accountability:**
    - **Vendor lock-in & pricing shock risk:** Sudden unilateral revocation of academic status (Microsoft) and free-tier SSO removal (Facebook) demonstrated acute pricing/governance exposure from proprietary cloud transitions.
    - **Data sovereignty & privacy risk:** Free Workplace downgrade would forfeit CERN SSO and admin rights, exposing institutional communications.
    - **OSS sustainability risk (explicitly noted by CERN's Bob Jones, OSOR 2020):** *"open source software developed by small companies all too often becomes proprietary once the company is bought out."*
    - **Service-continuity risk:** Moving 40,000 heterogeneous users off Exchange risked disruption—hence full-scale pilot and gradual rationalization rather than a hard big-bang switch.
13. **Stated reasons:**
    - Microsoft revoking academic status triggered a **>10× license fee increase** described as *"not sustainable"* despite a 10-year ramp-up.
    - Facebook Workplace forced a binary pay-or-lose-SSO/data-control choice on *"a tool that was not part of our core offering."*
    - Strategic mandate to avoid vendor lock-in, keep control of data, and *"put us back in control using open software."*
14. **Independently supported explanations:**
    - **Documented facts:** (a) Both the Microsoft and Facebook events shared the **exact same commercial trigger**—a vendor changing pricing/tier eligibility from free/academic campus pricing to **per-user commercial cloud pricing**; (b) CERN had deep in-house FOSS capability (Linux, OpenStack, Invenio) lowering switching barriers; (c) Where switching costs were low and the tool was non-core (**Workplace**, 150 active users), CERN **completely exited** within months; (d) Where switching costs were high across 40,000 users (**Microsoft Exchange/core suite**), CERN pivoted over 3 years from "Microsoft Alternatives" replacement rhetoric to **license rationalization, eligibility gates, and vendor renegotiation**.
    - **Analytical inference:** Going "public" with MAlt and running credible OSS pilots (Kopano, Mattermost) gave CERN **negotiating leverage** against commercial vendors while establishing institutional guardrails (*eligibility criteria*) that cut wasteful per-seat licenses without incurring the full disruption cost of migrating 40,000 scientists off every incumbent tool.
15. **Alternative explanations:**
    - **BATNA / procurement leverage tactic:** Announcing MAlt publicly in June 2019 (generating global press coverage) may have functioned partially to extract better commercial terms from Microsoft and other vendors during contract renewals—consistent with the Jan 2022 closeout citing *"negotiate improved licensing deals."*
    - **Ideological alignment:** CERN's open-science mission and intergovernmental governance naturally predispose leadership toward OSS beyond pure TCO optimization.
16. **Missing evidence:**
    - **All exact currency amounts** (pre-2019 Microsoft academic fee, post-2019 >10× commercial fee, Kopano support contract, 6-fellow project cost, realized post-MALT savings).
    - **Explicit final status of the Kopano vs. Exchange mail migration** (was Exchange fully retired across all 40,000 accounts, or kept/renegotiated under tightened eligibility?). *Important gap — secondary articles sometimes falsely imply full Microsoft exit!*
    - Breakdown of how many of the **37 targeted proprietary products** were actually replaced vs. renegotiated vs. retained at MALT's close (Dec 2021).
17. **Potentially transferable decision rule:**
    > **When a proprietary vendor shifts from flat/campus pricing to per-seat cloud pricing (or strips enterprise controls from a free tier), respond with a two-track strategy:** (1) **Immediately exit low-switching-cost, non-core tools** to free/OSS alternatives to enforce data governance and stop seat sprawl; (2) for **high-switching-cost core tools**, launch a credible, full-scale OSS pilot *simultaneously* with **strict user-eligibility rationalization**—using the pilot both to validate migration readiness and to restore buyer leverage during vendor renegotiations.
18. **Conditions under which that rule fails:**
    - Organizations lacking in-house Linux/open-source operations expertise (where self-hosting Mattermost/Kopano costs more in SRE labor than paying per-seat SaaS).
    - Small organizations with stable, small headcounts where campus-vs-per-seat multiplier effects do not exist and SaaS pricing remains predictable.
    - Situations where zero mature, actively governed OSS alternative exists (risking abandonment or commercial relicensing of a small single-vendor OSS project).
19. **Evidence strength and limitations:** **`Moderate`**. Authoritative primary CERN announcements (2019 & 2022) and EC OSOR analyses accurately capture the **shift in scope from 2019 replacement ambition to 2022 hybrid rationalization**, plus the concrete Workplace→Mattermost exit. **Limitations:** Rated `Moderate` (not `Strong`) because **no absolute CHF/EUR financial figures** or final product-by-product outcome counts (especially Kopano vs. Exchange) were publicly disclosed.

---

### `DMI-C2-02` — French Gendarmerie Nationale: Replacing Paid Microsoft Office, IE, Outlook & Windows with Free/Open-Source `GendBuntu` Desktop Stack

1. **Public source URL(s) and publication date (verified live):**
   - European Commission Open Source Observatory (OSOR) case study, *Towards the freedom of the operating system: the French Gendarmerie goes for Ubuntu* (Feb 12, 2009; updated Oct 16, 2017; based on primary interviews with Gendarmerie Technical Architect Pascal Danek & Canonical's Nick Barcet): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/towards-freedom-operating-system-french-gendarmerie-goes-ubuntu> — *Verified live via `google:browse` (full text retrieved).*
   - European Commission OSOR news report, *French Gendarmerie: "Open source desktop lowers TCO by 40%"* (Sep 30, 2013; updated Jan 22, 2018; covering Major Stéphane Dumond's Lisbon presentation): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/french-gendarmerie-open-sou> — *Verified live via `google:browse` (full text retrieved).*
   - European Commission OSOR news report, *Technological sovereignty — France's Gendarmerie: "Freedom of choice is priceless"* (Sep 26, 2019; summarizing Lt. Col. Stéphane Dumond's 53-min radio interview with April): <https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/technological-sovereignty> — *Verified live via `google:browse` (full text retrieved).*
   - *TechHQ*, *France's digital sovereignty Linux migration has proof it works* (Apr 20, 2026; confirming 2024 estate count & 2026 DINUM mandate): <https://techhq.com/news/france-digital-sovereignty-linux-migration/> — *Verified live via `google:browse` (full text retrieved).*
   - *The Next Web*, *France orders all government ministries to ditch Windows for Linux* (Apr 10, 2026): <https://thenextweb.com/news/france-linux-windows-migration-digital-sovereignty> — *Verified via `google_search` excerpt (corroborates Jun 2024 103,164 PCs / 97% figure & Feb 2026 DINUM citation).*
2. **Source quality tier:** `Tier 2: Primary engineering / official disclosures` (European Commission OSOR primary interviews and presentations directly quoting Gendarmerie IT leadership across 2009, 2013, and 2019) + `Tier 4: Reputable tech journalism corroborating 2024–2026 longitudinal status` (*TechHQ*, *TNW*). **Vendor-marketing bias risk:** Low commercial vendor bias (Canonical did *not* know about the Jan 2008 announcement until 2 days prior and had no paid contract during early rollout); **moderate OSS-advocacy bias** (OSOR and April interview emphasize technological sovereignty).
3. **Industry and organizational context:** National **law enforcement & military police force** (`Gendarmerie Nationale`, France; under Ministry of Defence until Jan 1, 2009, then **Ministry of the Interior**). One of Europe's largest centralized public bodies: **~100,000+ active personnel + ~30,000 reservists** across **~4,300 posts** in metropolitan France and overseas territories. Desktop fleet grew from ~72,000–90,000 PCs (2008–2013) to **~106,000+ PCs (103,164 on `GendBuntu` in June 2024 = 97% of estate)**.
4. **Decision date:** Multi-stage 20-year rollout:
   - **2001:** Core architecture shift toward modularity/open standards (servers already moving to Debian GNU/Linux).
   - **2004–2005:** Replaced Microsoft Office with **OpenOffice** (later LibreOffice) + ODF.
   - **2006:** Replaced Internet Explorer & Outlook with **Firefox** & **Thunderbird** (plus GIMP & VLC in 2007–2008).
   - **January 2008:** Public decision to migrate desktop OS from **Windows 2000/XP** to **Ubuntu GNU/Linux (`GendBuntu`)** rather than upgrading to **Windows Vista** (following mid-2007 study of 35 essential apps and French MoD Vista moratorium).
   - Longitudinal checkpoints: **5,000 PCs** (2008) → **37,000** (Sep 2013) → **77,500 / 85,000 = 91%** (Sep 2019) → **103,164 = 97%** (Jun 2024) → cited by **DINUM** (Feb/Apr 2026) as national governance blueprint.
5. **Available alternatives:**
   - **Paid proprietary upgrade (status quo Microsoft stack):** Upgrade Windows 2000/XP → **Windows Vista** (requiring hardware refreshes + recurring OS/Office licensing), retain Microsoft Office, Internet Explorer, and Outlook.
   - **Free / open-source desktop stack (selected):** **OpenOffice/LibreOffice + ODF**, **Firefox**, **Thunderbird**, **GIMP**, **VLC**, **OBM** (for Outlook shared calendars), and Debian-based **Ubuntu GNU/Linux (`GendBuntu`)** matching existing Debian server skills; PostgreSQL databases. *(Commercial support contract tendered separately for high-level advice under French public procurement law.)*
6. **Actual decision:** **Phased, 18-year migration to Free/Open-Source software across 97% of the desktop estate.** Sequenced **application layer first (2004–2007)** before touching the OS (**2008–2015+**), using hardware refresh cycles ("soft migration") and **~35 mapped essential apps**. Forced even proprietary vendors (e.g., **SAP**) to deliver Firefox-based thin clients; contributed patches upstream (e.g., **VLC** for proprietary surveillance video formats). Only **~3%** of workstations remain non-GendBuntu as of June 2024.
7. **Identified decision authority:** Initiated by the Gendarmerie's **Bureau Sécurité Architecture** (5–10 person core IT team led by Technical Architect **Pascal Danek** and colleagues), endorsed by **Colonel Nicolas Géraud** (Deputy Director, IT Department) and the **two-official IT Direction** reporting directly to the **National Director of the Gendarmerie**. Backed by the **French Ministry of Defence** (Vista moratorium) and subsequently **Ministry of the Interior**; later led by **Major / Lt. Col. Stéphane Dumond**.
8. **Documented decision criteria:**
   - **Vendor independence & freedom of choice:** *"We didn't want any of our software to force us to employ a special operating system"* (Danek, 2009); *"keeping the capacity to choose is very important"* (Géraud, 2009).
   - **Total cost control & minimal hardware refresh cost:** Avoiding Windows Vista hardware upgrade mandates and ongoing proprietary license fees across ~90,000–100,000+ PCs.
   - **Leveraging existing internal expertise:** Servers already ran **Debian GNU/Linux**, making Debian-based **Ubuntu** low-friction for sysadmins.
   - **Centralized, ITIL-compliant fleet manageability:** Uniform workstations across 4,300 distributed police stations.
   - **Minimal end-user retraining disruption:** Preserving identical open-source apps across OS change (Firefox, OpenOffice/LibreOffice, Thunderbird).
9. **Financial considerations:**
   - **2009 OSOR estimate** (pre-scale, only 5,000 PCs live): *"nearly **EUR €7 million per year**"* estimated savings from free/OSS software.
   - **2010–2026 reported licensing savings** (*Developpez* 2010; *TechHQ* / *TNW* Apr 2026; *Cybernews* Jul 2026): **"approximately EUR €2 million per year"** in avoided licensing costs. ***(CRITICAL DISCREPANCY FLAGGED: the early 2009 €7M/yr projection is 3.5× higher than the widely cited €2M/yr realized licensing savings—likely reflecting full-stack office+OS+Vista-upgrade assumptions in 2009 vs. annual Windows-only licence deltas later, without an audited reconciliation.)***
   - **Reported TCO & IT management efficiency:** **"40% lower TCO"** (OSOR Sep 2013; echoed by TechHQ/TNW 2026) and **"35% reduction in IT management time"** (Lt. Col. Dumond, OSOR Sep 2019).
   - **Dedicated migration budget (2008):** **EUR €0 dedicated migration budget** (*"no dedicated budget specifically for the Ubuntu migration process"* — OSOR 2009; absorbed into normal hardware refresh cycle).
   - **Commercial high-level support contract value & audited internal FTE/training costs:** **`Not publicly disclosed`**.
10. **Switching and implementation costs:**
    - **4-year preparation phase (2004–2008)** mapping **35 essential apps** and moving business apps onto intranet web interfaces before OS rollout.
    - **Hard technical gaps resolved gradually:** Shared Outlook calendaring required adopting **OBM** (Open Business Management); **Samba** file-server friction; **Ubuntu Update Manager** admin-rights issue (fixed via Canonical collaboration); proprietary surveillance video codecs (solved via upstream **VLC** contributions).
    - **Training & user support:** Low end-user friction reported (*"almost no additional training"*), supported by an embedded **Didacticien** tutorial app + central hotline.
    - **Mandatory public tender** under French law required once hiring a paid commercial high-level Linux support partner (separate from free OSS licenses).
11. **Organizational incentives:**
    - **Highly centralized command structure (Paris HQ)** across a uniformed, disciplined military-police hierarchy enabled fast, uniform standardization across 4,300 stations—dramatically reducing political veto points compared to decentralized municipal councils (e.g., Munich).
    - **Rapid expansion of IT access:** In 2004 only ~10,000 Paris personnel had full IT access; expanding to 100,000+ users *"at minimal costs"* created massive marginal licensing savings per new seat.
    - **National digital-sovereignty policy alignment:** French *Circulaire Ayrault* (2012) and later DINUM 2026 directive reinforced institutional prestige.
12. **Risk and accountability:**
    - **Mission-critical policing continuity:** Criminal investigations, airport security, and 4,300 stations could not tolerate desktop outages. Mitigated by 4-year app-layer prep, *"soft migration"* during normal PC refresh cycles, network-cached user profiles (faster crash recovery), and ITIL-compliant centralized management.
    - **Vendor-support risk:** Explicitly described by Dumond (2013) as *"a risk, but a controlled risk, counterbalanced by the lower service costs"*; mitigated via tendered commercial support contract + direct upstream project ties.
    - **Remaining ~3% Windows exception tail** (Jun 2024) acknowledges edge-case specialized apps still require proprietary platforms.
13. **Stated reasons:**
    - Maintain **freedom of choice and independence** from proprietary software vendors' roadmaps and pricing (*"priceless"*).
    - Avoid expensive **Windows Vista** licensing and hardware refresh cycles while expanding network access to all 100,000+ personnel at minimal cost.
    - Lower TCO (~40%) and centralize IT administration across 4,300 stations (cutting IT management time ~35%).
14. **Independently supported explanations:**
    - **Documented facts:** (a) Rollout **sustained continuously for 18+ years (2008–2026)** across **103,164 PCs (97% of estate)**—rare longitudinal durability compared to reversed public-sector Linux projects (e.g., Munich LiMux); (b) **application-first sequencing (2004–2007)** meant users were already on OpenOffice/Firefox/Thunderbird *before* Linux replaced Windows; (c) **buying power leverage** forced SAP to deliver a Firefox thin client; (d) **€7M/yr (2009 estimate) vs. €2M/yr (later licensing figure)** reveals an unreconciled gap between early projections and realized license delta.
    - **Analytical inference:** What made GendBuntu succeed where peer cities struggled was **(1) expanding IT from 10K→100K seats** (greenfield seats had zero Windows switching cost!), **(2) centralized web-first app architecture**, **(3) uniformed centralized governance**, and **(4) riding natural hardware replacement cycles** with €0 extra CapEx budget.
15. **Alternative explanations:**
    - **Greenfield-expansion artifact:** Much of the Gendarmerie's PC growth happened *after* deciding on OSS (10K computerized Paris staff in early 2000s → 103K PCs by 2024), avoiding the painful legacy-macro/Windows-entrenchment faced by mature corporate estates.
    - **Unaudited self-reported TCO:** Both "40% lower TCO" and "35% less management time" originate from the IT department's own presentations/interviews—not an independent **Cour des Comptes** financial audit—so baseline assumptions (e.g., Vista vs. XP vs. modern Windows 11/M365 E5) are opaque.
    - **Unpaid vendor support during early pilot:** Canonical initially provided high-level engineering advice **at zero cost** in 2008 for strategic showcase value, artificially lowering year-1 switching expenses.
16. **Missing evidence:**
    - **No independent French *Cour des Comptes* (Court of Auditors) TCO audit** verifying the 40% TCO reduction, 35% management-time cut, or reconciling **€7M/yr (2009)** vs. **€2M/yr (2010–2026)**.
    - Disclosed value of the **paid commercial support contract(s)** tendered post-2009 and ongoing internal packaging/maintenance FTE count for `GendBuntu`.
    - Exact composition and cost of the remaining **~3%** non-Linux workstations (e.g., forensics/specialized law-enforcement apps).
    - Standardized **end-user satisfaction / productivity survey** independent of HQ IT leadership.
17. **Potentially transferable decision rule:**
    > **When migrating a massive, standardized workstation fleet from paid proprietary OS/office suites to free/open-source software, invert the naive order—replace the application layer first (web apps, open document formats, cross-platform browser/office/mail) over 2–4 years, then swap the OS opportunistically on hardware refresh cycles:** combine this with **centralized command authority**, **pre-existing server-side Linux skills**, and **early-stage greenfield seat rollouts** to avoid simultaneous retraining, hardware CapEx spikes, and big-bang cutover failures.
18. **Conditions under which that rule fails:**
    - Decentralized, politically contested organizations (e.g., elected councils with autonomous departments) where leadership changes reverse multi-year migrations before completion.
    - Mature enterprises heavily dependent on Windows-only desktop software, complex Excel/VBA macros, or CAD/creative suites lacking Linux parity (where the "3% exception tail" balloons to 30–50%+).
    - Organizations with small desktop fleets or no in-house Linux packaging/ITIL team, where maintaining a custom distro costs more per seat than standard OEM/commercial licenses.
19. **Evidence strength and limitations:** **`Strong`**. Rare **18-year longitudinal record (2008–2026)** backed by **three primary European Commission OSOR reports/interviews** (2009, 2013, 2019) and corroborated **2024–2026 production scale (103,164 PCs / 97%)** cited by France's DINUM. **Limitations:** No independent *Cour des Comptes* audit of the self-reported 40% TCO reduction or €2M vs. €7M/yr savings discrepancy; internal engineering FTE and support-contract costs are undisclosed; early greenfield PC expansion (10K→100K) limits direct transferability to entrenched Windows-only enterprises.

---

#### Excluded Candidate Cases (Investigated and Rejected)

| ID | Candidate | Source Inspected (live) | Target Category | Exact Reason for Exclusion |
|---|---|---|---|---|
| `EXC-01` | **Loughborough University — VMware to Proxmox VE Migration** | <https://www.novatech.co.uk/content/customer-success-stories/loughborough-university-proxmox-migration/> (Oct 15, 2026) — *browsed live* | Cat 2 (Paid vs. Free/OSS) | **Vendor/reseller marketing case study only.** Published solely by Novatech (a UK Proxmox Gold Partner selling migration/training services). No independent Loughborough University primary disclosure or procurement award report verified. Further, the headline **"84% cost reduction"** is calculated against an unverified *proposed* 5× renewal hike, whereas actual historical baseline vs. new Proxmox paid subscription was **£35,000/yr → £28,000/yr** (-20%), omitting internal IT migration labor/custom scripts and noting Proxmox is still a *paid subscription* rather than free. |
| `EXC-02` | **Trusted Health — Custom Nurse Payroll System** | <https://retool.com/blog/build-vs-buy-guide-for-internal-tools> (Jun 5, 2025) — *browsed live* | Cat 1 (Buy vs. Internal Dev) | **Vendor blog testimonial lacking evidence.** Appears only as a two-sentence pull quote inside Retool's marketing guide on internal tools. Contains zero financial figures, zero decision date, zero identified decision authority, zero comparison of commercial payroll alternatives, and no independent or primary Trusted Health technical disclosure. |
| `EXC-03` | **UPS — ORION Route Optimization System** | <https://ideas.repec.org/a/inm/orinte/v47y2017i1p8-23.html> (*Interfaces*, 2017, DOI `10.1287/inte.2016.0875`); <https://pubsonline.informs.org/do/10.1287/orms.2016.03.10/full/> (Jun 6, 2016); <https://www.bsr.org/en/case-studies/center-for-technology-and-sustainability-orion-technology-ups> (2016) — *all browsed live* | Cat 1 (Buy vs. Internal Dev) | **Missing documented "Buy" alternative comparison for core system.** Although an exemplary Tier 3 peer-reviewed internal-development ROI case ($320M cumulative savings by Dec 2015; $300–400M/yr expected), public sources only state *"off-the-shelf maps were not accurate enough"* and **do not document evaluating commercial route-optimization software vendors** against building ORION internally. Also exhibits an internal cost discrepancy across primary INFORMS sources (**$295M** in *Interfaces* 2017 vs. **$250M** in *ORMS Today* Jun 2016). |
| `EXC-04` | **Itabus (Salesforce Booking Engine) & Medicai (Cloud Imaging Platform)** | <https://ctosync.com/qa/build-or-buy-decisions-in-software-engineering/> (Dec 29, 2026) — *browsed live* | Cat 1 (Buy vs. Internal Dev) | **AI-assembled contributor Q&A with undisclosed/conflicted incentives and unverified figures.** Page explicitly discloses automated AI selection/assembly via Connectively from user-submitted answers. *Medicai* quote comes from a co-founder who also co-founded the contracted dev firm (`Atta Systems`, paid in equity — direct conflict of interest, zero financials). *Itabus* claims an 8-month custom Salesforce booking engine cost **"roughly $7,500"** — implausible without scope qualification and wholly uncorroborated. |

---

#### Live Verification Log (2026-12-30)

| URL | Verification Method | Result |
|---|---|---|
| `https://gds.blog.gov.uk/2015/10/02/its-all-about-people-dvla-delivers-real-transformation/` | `google:browse` | Full text retrieved (Oct 2, 2015 GDS post + transcripts) |
| `https://insidedvla.blog.gov.uk/2015/09/29/taking-control-of-our-future-were-driving-transformation/` | `google_search` (browse returned access notice) | Key savings & PACT exit text verified via `google_search` |
| `https://www.gov.uk/government/publications/dvla-annual-report-and-accounts-2015-to-2016/dvlas-annual-report-and-accounts-2015-to-2016` | `google_search` | Statutory FY15–16 efficiency, FTE, & digital take-up tables verified |
| `https://www.gov.uk/government/publications/dvla-annual-report-and-accounts-2016-to-2017/dvlas-annual-report-and-accounts-2016-to-2017` | `google_search` | Statutory FY16–17 £34M YoY drop & 99.9% uptime tables verified |
| `https://www.computerweekly.com/news/4500253926/DVLA-looking-for-new-CIO-after-completing-major-project` | `google_search` (browse returned access notice) | SIAM/tower alternatives, >300 TUPE, & £300M claim flagged |
| `https://www.computerweekly.com/news/4500254769/DVLA-brings-IT-back-in-house-after-decades-of-outsourcing` | `google_search` (browse returned access notice) | CEO Oliver Morley Nov 2013 decision quote verified |
| `https://monzo.com/blog/2019/06/20/why-bank-transfers-failed-on-30th-may-2019` | `google:browse` | Substantial full text retrieved (Jun 19, 2019) |
| `https://monzo.com/blog/bringing-our-faster-payments-connection-in-house` | `google:browse` | Full text retrieved (Dec 15, 2019) |
| `https://monzo.com/blog/how-we-moved-our-faster-payments-connection-in-house` | `google:browse` | Full text retrieved (May 13, 2020) |
| `https://www.theguardian.com/money/2020/sep/04/monzo-bank-fees-cash-withdrawals` | `google:browse` | Full text retrieved (Sep 4, 2020) |
| `https://www.sec.gov/Archives/edgar/data/1467623/000119312518055809/d451946ds1.htm` | `google_search` | Core financial metrics verified (Feb 23, 2018 S-1) |
| `https://dropbox.tech/infrastructure/magic-pocket-infrastructure` | `google:browse` | Full text retrieved (Mar 14, 2016) |
| `https://www.datacenterknowledge.com/cloud/here-s-how-much-money-dropbox-saved-by-moving-out-of-the-cloud` | `google:browse` | Full text retrieved (Feb 28, 2018; `$39.5M`/`$35.1M`/`$74.6M`) |
| `https://home.cern/migrating-open-source-technologies/` | `google:browse` | Full text retrieved (Jun 12, 2019) |
| `https://home.cern/three-year-malt-project-comes-close/` | `google:browse` | Full text retrieved (Jan 17, 2022) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/cern-international-organisation-paving-way-use-open-source-software-research` | `google:browse` | Full text retrieved (Sep 24, 2020) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/open-source-culture` | `google:browse` | Full text retrieved (Dec 18, 2019) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/cern-uses-mattermost` | `google:browse` | Full text retrieved (Feb 26, 2020) |
| `https://www.techcentral.ie/cern-bails-on-facebooks-workplace-cites-cost-and-data-management-concerns/` | `google:browse` | Full text retrieved (Feb 3/11, 2020) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/towards-freedom-operating-system-french-gendarmerie-goes-ubuntu` | `google:browse` | Full text retrieved (Feb 12, 2009 / updated Oct 16, 2017) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/french-gendarmerie-open-sou` | `google:browse` | Full text retrieved (Sep 30, 2013 / updated Jan 22, 2018) |
| `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/technological-sovereignty` | `google:browse` | Full text retrieved (Sep 26, 2019) |
| `https://techhq.com/news/france-digital-sovereignty-linux-migration/` | `google:browse` | Full text retrieved (Apr 20, 2026; 103,164 PCs / 97% / DINUM) |
| `https://thenextweb.com/news/france-linux-windows-migration-digital-sovereignty` | `google_search` | Corroborating snippet retrieved (Apr 10, 2026) |
| `https://www.novatech.co.uk/content/customer-success-stories/loughborough-university-proxmox-migration/` | `google:browse` | Full text retrieved (excluded — `EXC-01`) |
| `https://retool.com/blog/build-vs-buy-guide-for-internal-tools` | `google:browse` | Substantial text retrieved (excluded — `EXC-02`) |
| `https://ideas.repec.org/a/inm/orinte/v47y2017i1p8-23.html` | `google:browse` | Full abstract/citation retrieved (excluded — `EXC-03`) |
| `https://pubsonline.informs.org/do/10.1287/orms.2016.03.10/full/` | `google:browse` | Full text retrieved (excluded — `EXC-03`) |
| `https://www.bsr.org/en/case-studies/center-for-technology-and-sustainability-orion-technology-ups` | `google:browse` | Full text retrieved (excluded — `EXC-03`) |
| `https://ctosync.com/qa/build-or-buy-decisions-in-software-engineering/` | `google:browse` | Substantial text retrieved (excluded — `EXC-04`) |


---

### Module B — Categories 3 & 4 (`DMI-C3-01`–`02`, `DMI-C4-01`–`02` + `4` Excluded)

#### DMI-01 Public Research — Worker B (`dmi-ws-b`): Categories 3 & 4

**Prepared:** December 30, 2026  
**Scope:** Independent public evidence collection for:
- **Category 3 — Higher-priced vendor selection** (`DMI-C3-01`, `DMI-C3-02`)
- **Category 4 — Software subscription cancellation** (`DMI-C4-01`, `DMI-C4-02`)
- **Excluded candidates** (`EX-B-01` through `EX-B-04`)

**Verification conventions:** Every cited URL was checked directly during this session using `google_search`, `google:browse`, and/or Python `urllib` (with PDF inspection via `view_file` where downloaded). HTTP status codes and retrieval method caveats (e.g., WAF HTTP 403 on automated `urllib` vs full verbatim retrieval via `google:browse`, or HTTP 404 on linked parliamentary PDFs transcribed via secondary investigative journalism) are stated explicitly on every entry. No financial figures, dates, scores, or URLs were estimated or extrapolated. Where the source does not disclose a figure, `Not publicly disclosed` is recorded.

---

#### Summary Index

| Case ID | Category | Organization | Country / Sector / Size | Core Decision | Documented Price / Spend Context | Highest Source Tier | Evidence Strength |
|---|---|---|---|---|---|---|---|
| `DMI-C3-01` | Cat 3: Higher-priced vendor selection | State of Maine, Dept. of Marine Resources (DMR) | USA / Environmental & civil engineering (state agency) | Split award assigning 2 critical-path dams to 2nd-lowest bidder **Inter-Fluve** (`$198,835`, +25.06% over normalized low bid `$158,994`) over **Acadia Civil Works** | 6 bids: `$158,994`–`$392,916` USD (one-time design RFP) | Tier 1 (Official 32-p. Selection Package PDF) | **Strong** |
| `DMI-C3-02` | Cat 3: Higher-priced vendor selection | City of Newark, Delaware | USA / Municipal finance & public audit (mid-sized city) | Awarded 3-yr audit contract (+ two 1-yr options) to **CliftonLarsonAllen** (`$57,650/yr`, 2nd-lowest combined; 3rd-lowest financial audit) over **Zelenkofske Axelrod** (`$55,875/yr`) & **SB & Company** (`$51,000/yr` fin. audit) | +`$1,775/yr` (+3.18%) vs lowest combined; +`$2,900/yr` (+5.69%) fin. audit vs lowest fin. audit | Tier 1 (Signed Memo PDF + Council Minutes PDF, 4–0 vote) | **Strong** |
| `DMI-C4-01` | Cat 4: Software subscription cancellation | 37signals LLC (Basecamp & HEY) | USA / Private mid-market SaaS (bootstrapped) | Exited AWS & Google Cloud compute/DB/cache/search (2023) onto owned Dell + Deft colocation hardware; scheduled AWS S3 exit for June 30, 2025 | `~$3.2M/yr` (2022) → `~$1.3M/yr` (2024, S3 only); `~$700K` Dell capex; planned `~$1.5M` Pure Storage capex | Tier 2 (Primary CTO disclosures; **bias risk noted**) | **Moderate** |
| `DMI-C4-02` | Cat 4: Software subscription cancellation | State Government of Schleswig-Holstein | Germany / Sub-national public admin & education (~30K civil servants + ~30K teachers) | Exited Microsoft Exchange/Outlook (40K–44K admin mailboxes Oct 2025; 36,340 teacher accounts Dec 2026); ~80% non-tax admin off MS Office to LibreOffice; MS Access replacement launched Jul 2026 | `>€15M` avoided renewal (period unstated); `€9M` planned 2026 inv.; Landtag-transcribed `~€20.00M` 2024–Sep 2026 spend on 2 projects | Tier 1 (Official state releases) + Tier 4 (secondary transcription of Landtag PDFs) | **Moderate–Strong** |

---

#### Category 3 — Higher-Priced Vendor Selection

### Case `DMI-C3-01`: State of Maine, Department of Marine Resources — Sabattus River Fish Passage Design (`RFP# 202005084`)

1. **Public source URL(s) and publication date:**
   - Primary: State of Maine, Department of Administrative and Financial Services / Department of Marine Resources, *RFP# 202005084 Selection Package Final* (Master Score Sheet, Award Justification Statement, Award Notification Letters, and Team Consensus Evaluation Notes) — https://www.maine.gov/dafs/bbm/procurementservices/sites/maine.gov.dafs.bbm.procurementservices/files/rfps/1678_2599587_RFP_202005084_Selection_Package_FINAL.pdf
     - Document dates inside PDF: Consensus Evaluation Notes dated `08/04/2020`; Award Notification Letters dated `August 12, 2020` (Renewable Power Consulting) and `September 3, 2020` (all other bidders including Inter-Fluve and Acadia Civil Works).
     - **Live verification note:** Full 32-page text retrieved verbatim via `google:browse` during this session (truncated after page 32); direct automated Python `urllib` request returned `HTTP 403 Forbidden` (likely WAF blocking headless requests). Exact URL confirmed in `google_search` index.
2. **Source quality tier:** `Tier 1: Official procurement / audit / regulatory` — Signed/dated state procurement selection package, Master Score Sheet, and evaluator consensus notes disclosed under Maine's Freedom of Access Act (1 M.R.S. §§ 401 et seq.; 5 M.R.S. § 1825-B(6)). Vendor-marketing bias risk: **None** (authored by state agency evaluation committee, not a vendor).
3. **Industry and organizational context:** U.S. state government — Environmental restoration, marine fisheries management, and civil/hydraulic engineering services. Maine Department of Marine Resources (DMR), overseen for procurement by the Department of Administrative and Financial Services (DAFS) Division of Procurement Services / State Procurement Review Committee. Project covered technical engineering designs, permitting assistance, and alternatives analysis for five fish-passage barriers (Farwell Dam, Upper/Town Dam, Fortier Dam, Mill Remnant Dam, and Sleeper Dam) on the Sabattus River, Maine.
4. **Decision date:** `August 4, 2020` (evaluation committee consensus scoring); `September 3, 2020` (Notice of Conditional Contract Awards issued to Inter-Fluve and Acadia Civil Works; note one letter to Renewable Power Consulting is dated August 12, 2020). Final executed contract signature date after State Procurement Review Committee approval: `Not publicly disclosed` inside the Selection Package.
5. **Available alternatives:** Six competing engineering proposals evaluated on a 100-point rubric:

   | Bidder | Submitted / Normalized Cost (USD) | Sec. I: Org. Quals (25 pts) | Sec. II: Proposed Services (50 pts) | Sec. III: Cost Proposal (25 pts) | Total Score (100 pts) |
   |---|---:|---:|---:|---:|---:|
   | **Acadia Civil Works (ACW)** | `$158,994`* | 23 | 45 | 25 | **93** |
   | **Inter-Fluve, Inc.** | **`$198,835`** | 23 | **49** | 20 | **92** |
   | **New Meadows Environmental, LLC** | `$238,080` | 20 | 40 | 16.7 | 76.7 |
   | **Renewable Power Consulting, PA** | `$299,700` | 25 | 35 | 13.3 | 73.3 |
   | **DuBois & King, Inc.** | `$240,375` | 25 | 25 | 16.5 | 66.5 |
   | **VHB** | `$392,916` | 15 | 40 | 10.1 | 65.1 |

   *\*ACW's base bid was `$148,994`, excluding technical fishway design at Farwell Dam that all other bidders included. Evaluators added ACW's `$10,000` elective line item (1.4.1B) to normalize scope to `$158,994` (note: ACW's narrative notes also mention `$5,000 extra` in one sub-bullet before adding `$10,000` for item 1.4.1B).*
6. **Actual decision:** **Split conditional award** to the two highest-scoring bidders, deliberately assigning two sites to the **higher-priced** bidder:
   - **Inter-Fluve, Inc.** (2nd-lowest bid overall at `$198,835`, **+$39,841 or +25.06% higher** than ACW's normalized `$158,994`) was conditionally awarded the **Farwell Dam** and **Upper/Town Dam** deliverables.
   - **Acadia Civil Works (ACW)** (lowest normalized bid, `$158,994`) was conditionally awarded the **Fortier Dam**, **Mill Remnant Dam**, and **Sleeper Dam** deliverables.
   - Note: Exact post-split negotiated contract dollar amounts per vendor are `Not publicly disclosed` in the Selection Package (only full-scope bid prices are reported).
7. **Identified decision authority:** 5-member DMR evaluation committee (**Casey Clark** [RFP Coordinator & Resource Management Coordinator], **Michelle Palmer**, **Sean Ledwin**, **Gail Wippelhauser**, and **Mike Brown**), conditioned upon final approval by the **State Procurement Review Committee** and successful contract negotiation under Commissioner **Patrick Keliher**.
8. **Documented decision criteria:** Weighted 100-point rubric:
   - Section I — Organization Qualifications and Experience (`25 points`): fish passage/dam removal experience, Maine permitting track record, prior DMR performance, staffing capacity, litigation history, financial viability, insurance.
   - Section II — Proposed Services (`50 points`): site understanding, scope match to RFP deliverables, **timeline alignment** with RFP requirements, completeness of permitting/implementation designs.
   - Section III — Cost Proposal (`25 points`): formulaic `Lowest Normalized Cost ÷ Bidder Cost × 25` (e.g., Inter-Fluve: `$158,994 ÷ $198,835 × 25 = 19.99 ≈ 20 pts`).
   - Non-price weight totaled **75%** of the score vs **25%** for price.
9. **Financial considerations:**
   - Full-scope normalized bids (USD, one-time design contract, 2020): ACW `$158,994` (`$148,994` base + `$10,000` item 1.4.1B); Inter-Fluve `$198,835` (+25.06% vs ACW normalized; ACW was described by evaluators as `"20% less than the next lowest"` because `($198,835 − $158,994) / $198,835 = 20.04%`); New Meadows `$238,080`; DuBois & King `$240,375` (noted as `"$40,000 more than is available for the project"`, implying an approximate project budget ceiling near `~$200,000` USD — inferred, not separately stated as a line item); Renewable Power Consulting `$299,700`; VHB `$392,916`.
   - Split-award finalized contract prices: `Not publicly disclosed`.
   - ACW also priced optional/elective add-ons evaluators deemed unnecessary at award (e.g., `$29,359`, `$8,452`, `$7,100`, `$11,612`, `$2,769`, `$5,000`, `$8,500`), excluded from comparison except item 1.4.1B (`$10,000`).
10. **Switching and implementation costs:** Dual-vendor coordination overhead (splitting 5 river barriers across two engineering firms: Inter-Fluve with subcontractor Kleinschmidt vs ACW with subcontractors Soil Metrics, Baker Design Consultants, and Little River Land Surveying) is **not quantified**. Notice also evaluators noted `"DMR has not worked with this engineer before"` for three ACW subcontractors, implying higher oversight/verification friction compared with Inter-Fluve's subcontractor Kleinschmidt (known Maine track record on Sheepscot, Kennebec, and Penobscot rivers).
11. **Organizational incentives:** DMR sea-run fisheries staff faced project timeline deadlines (final Farwell designs required by **January 2021**), public/permitting coordination obligations, and an implied budget ceiling around `~$200K` (note D&K exceeded available funds by `$40K`). Splitting the award allowed evaluators to protect the critical-path Lisbon sites (Farwell and Upper/Town) with a larger/faster team without paying Inter-Fluve's higher rate across all five dams or blowing the budget.
12. **Risk and accountability:**
    - Schedule/delivery risk: ACW's smaller team (`"substantially less people than other proposals"`) proposed delivering Farwell final designs in **June/July 2021 instead of January 2021** — a 5–6 month slip on the critical-path site.
    - Execution/relationship risk: Consensus notes explicitly recorded past DMR reviewer feedback that ACW's principal engineer `"tends to dig in his heels when asked to shift project direction"` and `"is slow to accept responsibility for mistakes"`, even though past products succeeded.
    - Accountability mechanism: Public FOAA disclosure of scoring sheets + 15-day formal bid-appeal right under `5 M.R.S. § 1825-E(2)` and Bureau of General Services rules Ch. 120.
13. **Stated reasons:** Evaluators selected Inter-Fluve for Farwell Dam and Upper/Town Dam because it submitted the **highest-scoring Proposed Services (49/50)**, met the project timeline, and demonstrated deep understanding of project requirements (losing 1 point only for a single missing technical component), whereas ACW scored 45/50 primarily because its delayed Lisbon timeline missed the RFP schedule and it had omitted Farwell's technical fishway from its base bid. Evaluators explicitly concluded splitting the work `"will meet the cost requirements and project timelines by contracting with the two highest scoring bidders."`
14. **Independently supported explanations:**
    - *Documented facts:* (a) Evaluators **normalized an unpriced/omitted mandatory scope item** (`+$10,000` to ACW's `$148,994` base) rather than taking headline low bid at face value; (b) Inter-Fluve's **4-point advantage** in Proposed Services (`49` vs `45`) directly reflected ACW's **5–6 month schedule delay** on the Lisbon dams and a smaller org chart; (c) Inter-Fluve partnered with Kleinschmidt, a firm with verified prior Maine fishway work; (d) DMR's unbundled award used **independent deliverable pricing** to select the higher-priced firm only where its technical/schedule superiority mattered.
    - *Inference (not directly proven by source):* The team may also have avoided concentrating 100% of a multi-dam portfolio on a sole practitioner perceived as `"difficult to work with"` under schedule stress, and mitigated single-vendor failure risk by contracting two firms in parallel.
15. **Alternative explanations:**
    - Incumbency/familiarity bias toward Kleinschmidt/Inter-Fluve vs ACW's three unfamiliar subcontractors.
    - Evaluator discretion in adding `$10,000` rather than disqualifying ACW for omitting Farwell technical fishway design (conversely, the `$10,000` adjustment favored transparency and actually kept ACW competitive on 3 dams).
    - Subjectivity in penalizing ACW 5 points (`45/50`) for schedule delay while Inter-Fluve lost only 1 point (`49/50`) for a `"missing technical component"` — because exact sub-criteria point weights inside Section II are not broken out in the PDF.
16. **Missing evidence:**
    - Final negotiated post-split dollar amounts awarded to Inter-Fluve (2 dams) vs ACW (3 dams), and whether any appeals were filed during the 15-day window.
    - Exact total project budget ceiling (only inferred near `~$200,000` from the D&K note `"$40,000 more than is available"`).
    - Sub-criterion point allocations inside Section II (50 pts) explaining why timeline slip cost 5 pts vs 1 pt for a missing technical component.
    - Post-award outcome: whether Inter-Fluve actually delivered Farwell/Upper-Town on time (January 2021) and within budget, and whether ACW experienced delays or change orders.
    - Full pages of the Selection Package past page 32 (Inter-Fluve/other bidders' individual consensus notes were truncated in browse output).
17. **Potentially transferable decision rule:** When a solicitation covers multiple separable deliverables with different schedule criticality and a lower-priced bidder exhibits staffing/timeline gaps on only the critical-path subset, **normalize omitted mandatory scope items first, compare deliverable-level prices, and consider splitting the award** — paying the higher-priced vendor's premium *only* on the time-critical or high-risk subset rather than all-or-nothing.
18. **Conditions under which that rule fails:** Fails when (a) deliverables are tightly coupled technically such that splitting creates interface failure or blame-shifting between vendors; (b) contract administration overhead of managing two vendors exceeds the price premium saved; (c) procurement statutes or RFP terms prohibit partial/split awards; or (d) unit prices assume bundling economies of scale (so unbundled quotes are higher than prorated full-scope bids).
19. **Evidence strength and limitations:** **Strong.** Tier 1 primary government selection record with exact bid prices for all 6 bidders, formulaic cost scoring, exact rubric points, explicit scope normalization, and candid consensus risk notes. Key limitations: automated `urllib` returned HTTP 403 (verbatim read verified via `google:browse`); final split contract dollar values, internal sub-weights, and post-award performance outcomes are absent; PDF output past page 32 truncated (though Master Score Sheet and Award Justification Statement were read in full).

---

### Case `DMI-C3-02`: City of Newark, Delaware — Provision of Audit Services (`RFP 17-05`)

1. **Public source URL(s) and publication date:**
   - Primary #1: City of Newark, Delaware, *Recommendation to Award RFP 17-05: Provision of Audit Services to Clifton Larson Allen* (signed memo from Director of Finance & Assistant to the Managers via Acting City Manager to Mayor and Council), dated `October 31, 2017` — https://newarkde.gov/DocumentCenter/View/9539/7A?bidId= (**HTTP 200**, 162,371 bytes; 2-page scanned PDF read visually via `view_file`).
   - Primary #2: City of Newark, Delaware, *Council Meeting Minutes*, dated `November 13, 2017` — https://newarkde.gov/Archive/ViewFile/Item/5360 (**HTTP 200**, 225,582 bytes; 9-page PDF read visually and via OCR via `view_file`, see Item 18 / 7-A, pp. 6–7).
2. **Source quality tier:** `Tier 1: Official procurement / audit / regulatory` — Signed municipal staff recommendation memorandum plus formal City Council roll-call vote minutes. Vendor-marketing bias risk: **None** (public municipal records).
3. **Industry and organizational context:** U.S. local government / municipal finance and independent public accounting/auditing services (GAAS financial statement audit + federal OMB A-133 Single Audit). City of Newark, Delaware (mid-sized university-town municipality operating governmental and enterprise electric/water/sewer utilities; Sept 30, 2017 cash balance reported in same minutes at `$31.5M`). Base contract covered fiscal years **2017–2019** (3 years), with options for two additional 1-year extensions.
4. **Decision date:** `October 31, 2017` (staff recommendation memo); `November 13, 2017` (formal City Council approval vote, **4–0**).
5. **Available alternatives:** Eight firms received the RFP; six sealed technical and fee proposals were received on October 10, 2017:

   | Firm | Total Tech Points | Avg Score (/100) | Tech Rank | Avg Financial Audit Bid (2017–19) | Avg Single Audit Bid (2017–19) | Combined Avg Annual Total |
   |---|---:|---:|---:|---:|---:|---:|
   | **CliftonLarsonAllen (CLA)** | **457** | **91** | **1** | `$53,900` (3rd lowest) | `$3,750` | `$57,650` (2nd lowest) |
   | **Maillie** | 406 | 81 | 2 | `$60,500` | `$2,050` | `$62,550` |
   | **Zelenkofske Axelrod** | 387 | 77 | 3 | `$52,375` (2nd lowest) | `$3,500` | **`$55,875` (lowest combined)** |
   | **SB & Company** | 355 | 71 | 4 | **`$51,000` (lowest fin. audit)** | `$9,273` | `$60,273` |
   | **Barbacane, Thornton & Co** | 310 | 62 | 5 | `$55,000`* | `$3,500` | `$58,500`* |
   | **Belfint, Lyons, Shuman** | 299 | 60 | 6 | `$59,000` | Not provided | N/A |

   *\*Right edge of scanned PDF page 2 slightly clips final zero/digit on Barbacane's `$55,000` and `$58,500`, visually consistent with `$55,000 + $3,500 = $58,500`.*
6. **Actual decision:** Awarded `RFP 17-05` to **CliftonLarsonAllen (CLA)** for a 3-year contract (FY2017–FY2019) with two optional 1-year renewals at an average annual combined fee of **`$57,650/yr`** (see drafting note in §9 on the Council motion phrasing). CLA was **NOT the lowest-priced bidder**: it was **+$1,775/yr (+3.18%)** above the lowest combined bidder (Zelenkofske Axelrod, `$55,875/yr`) and **+$2,900/yr (+5.69%)** above the lowest financial-statement-audit bidder (SB & Company, `$51,000/yr`).
7. **Identified decision authority:**
   - Recommending body: 5-person RFP Review Committee — **David Del Grande** (Director of Finance), Assistant Finance Director, Deputy City Manager, IT Manager, and **Mark Brainard** (Assistant to the Managers) — routed via **Thomas Coleman** (Acting City Manager).
   - Final approving authority: **Newark City Council** (4–0 vote on November 13, 2017: Aye — Clifton, Hamilton, Markham, Morehead; Nay — 0; Absent — Chapman, Sierer, Wallace; motion by Mr. Clifton, seconded by Mr. Hamilton).
8. **Documented decision criteria:** **Two-envelope blinded technical-first evaluation** (`"prior to the disclosure of the cost proposal to eliminate price bias from the selection process"`), ranking five qualitative criteria (individual sub-weights `Not publicly disclosed`):
   1. Responsiveness to the RFP and clarity of the proposal
   2. Prior experience and performance (comparable municipalities, not solely prior Newark engagements — confirmed by Finance Director Del Grande during Council Q&A)
   3. External quality control review report (peer review)
   4. Qualifications and experience of individuals assigned to this engagement
   5. Staffing plan adequacy (including `"deep bench"` to meet tight audit deadlines)
   - After ranking technical proposals, fee envelopes were opened `"to ensure the selected firm's pricing is reasonable and not an outlier."` Council minutes state: `"Given the specific expertise necessary for auditing the City, the committee weighted technical qualifications of proposing firms higher than pricing when making their final recommendation."`
9. **Financial considerations:**
   - Currency/period: USD, average annual bid across FY2017–FY2019.
   - Winning bid (CLA): `$53,900/yr` financial audit + `$3,750/yr` A-133 Single Audit = **`$57,650/yr`** combined.
   - Premium vs lowest combined (Zelenkofske Axelrod, `$55,875/yr`): **`+$1,775/yr` (+3.18%)**, equating to **`+$5,325`** over the 3-year base term (or **`+$8,875`** over 5 years if both option years held same avg rate).
   - Premium vs lowest financial-statement audit (SB & Company, `$51,000/yr`): **`+$2,900/yr` (+5.69%)** (though SB & Company bid `$9,273/yr` on the Single Audit, making SB **more expensive combined** at `$60,273/yr`).
   - Budget context: FY2018 proposed operating budget allocated **`$60,000`** for FY2017 audit fees (`$2,350` below budget).
   - *Drafting anomaly noted:* The Council motion text reads `"FOR THE AMOUNT OF $57,650 FOR A THREE-YEAR CONTRACT"`, though both the memo table (`Average Financial Bid (2017-19)`) and FY2018 budget line (`$60,000` for one year's audit) confirm `$57,650` is the **annual average** fee, not a 3-year total.
10. **Switching and implementation costs:** `Not publicly disclosed` in memo or minutes. Note that in the same Nov 13, 2017 minutes (pp. 8–9), Newark was migrating accounting/billing software from CityView to Munis (which had caused an `$84,000` rental-permit under-billing glitch across 382 accounts), implying onboarding an auditor unfamiliar with municipal systems carries non-trivial audit-prep friction — though staff did not state whether CLA was the incumbent or a new firm.
11. **Organizational incentives:** Finance leadership and Council face statutory audit deadlines, municipal bond/reserve oversight (`$31.5M` cash balance; electric/water/sewer enterprise funds), and federal grant compliance (A-133 Single Audit). Saving `$1,775/yr` (`0.0056%` of `$31.5M` cash) offers negligible upside to the Finance Director relative to the reputational and compliance cost of a missed audit deadline or restatement.
12. **Risk and accountability:**
    - Primary risks cited: Missing tight audit deadlines (mitigated by CLA's `"deep bench"`) and inadequate Single Audit / government accounting quality (mitigated by external quality control review report and A-133 experience).
    - Governance check against incumbency bias: During the Nov 13 Council meeting, Councilman Clifton explicitly asked how prior performance was weighted for firms that had never worked for the City before. Del Grande replied they were evaluated on `"their total scope of work, not necessarily work dealing directly with the City of Newark, but with another municipalities equivalent to our City."`
    - Note also **unpriced/unbundled risk**: Belfint, Lyons, Shuman omitted the Single Audit fee entirely (`Not provided`), and SB & Company's low headline financial-audit bid (`$51,000`) was paired with a `$9,273` Single Audit bid (`2.5×` CLA's `$3,750`).
13. **Stated reasons:** CLA was the `"clear leader"` technically (`457` total pts, averaging `91/100`, beating #2 Maillie by `51` pts, #3 Zelenkofske Axelrod by `70` pts, and #4 SB & Company by `102` pts). Its comparable government experience, assigned team resumes, staffing plan/`"deep bench"`, and A-133 single audit experience justified selecting a competitive bid `$1,775/yr` above the lowest combined total and remaining below the `$60,000` budget.
14. **Independently supported explanations:**
    - *Documented facts:* (a) Two-envelope blinded evaluation mathematically prevented low price from anchoring technical scores; (b) Looking at **combined total scope** rather than headline audit fee revealed SB & Company (`$51,000` financial audit) was actually **`$2,623/yr` more expensive** than CLA once the Single Audit was included (`$60,273` vs `$57,650`); (c) The true combined premium vs Zelenkofske Axelrod was modest (`+$1,775/yr`, or `3.18%`), buying a **70-point (+18.1%)** technical score margin across 5 evaluators; (d) Selected price stayed under the `$60,000` budgeted line.
    - *Inference:* Finance staff were likely risk-averse during an active ERP transition (CityView → Munis) occurring concurrently, making a `"deep bench"` auditor disproportionately valuable compared with `$1,775/yr` savings.
15. **Alternative explanations:**
    - Potential **incumbent familiarity bias** (Councilman Clifton's question implies some competing firms had served the City before, though the memo does not name which firm was incumbent — CLA or another!).
    - Absence of explicit pre-declared price-vs-technical point weighting (`"reasonable and not an outlier"`) grants the evaluation committee wide discretion once technical rankings are locked, meaning a committee could justify a much larger premium as long as it stayed inside budget (`$60,000`).
    - Only 4 of 7 Council members were present (3 absent: Chapman, Sierer, Wallace), passing on a bare quorum (4–0) with no public comment.
16. **Missing evidence:**
    - Per-criterion score breakdown (out of 100 per evaluator) for each of the 5 technical criteria — only aggregate `Total Points` (sum across 5 evaluators: e.g. `457 / 5 = 91.4`, rounded `91`) are published.
    - Identity of the incumbent auditor prior to FY2017.
    - Year-by-year fee schedules for FY2017, FY2018, FY2019 and option years FY2020–2021 (only 3-year averages shown).
    - External quality control (peer review) report contents.
    - Post-award audit performance (whether CLA met deadlines, avoided overrun fees, or received the two 1-year extensions).
17. **Potentially transferable decision rule:** For **high-asymmetry, regulated assurance services** (audits, legal, safety certification) where the cost of failure or delay dwarfs the fee spread, **evaluate full-scope bundled pricing and score technical capability blinded before opening fee envelopes** — accepting a small single-digit percentage premium (here 3.18% vs `$1,775/yr`) when the top-ranked firm holds a large technical lead and fits inside the pre-approved budget.
18. **Conditions under which that rule fails:** Fails when (a) technical-first evaluation has **no price ceiling or explicit marginal-value test**, allowing vendors to charge steep monopoly premiums for marginal quality differences; (b) rubric scoring rewards glossy proposals or brand name/incumbency over actual delivery capability; (c) committee members lack technical competence to distinguish real audit quality; or (d) there is no real consequence variance across vendors (commodity compliance work).
19. **Evidence strength and limitations:** **Strong.** Two live HTTP-200 Tier 1 primary municipal documents (signed memo + formal Council minutes), exact scores and itemized two-part pricing for all 6 bidders, verifiable arithmetic, explicit governance Q&A. Key limitations: older case (2017), modest dollar magnitude (`~$58K/yr` — chosen intentionally to avoid exclusively mega-IT awards and show municipal/SMB-scale purchasing!), missing per-criterion score breakdown, missing incumbent identity, and minor motion-wording ambiguity (`$57,650` annual vs `"three-year contract"`).

---

#### Category 4 — Software Subscription Cancellation

### Case `DMI-C4-01`: 37signals LLC (Basecamp & HEY) — Exit from AWS & Google Cloud Managed Subscriptions

1. **Public source URL(s) and publication date:**
   - Primary hub: 37signals, *Leaving the Cloud — Cloud Computing Isn't For Everyone* — https://basecamp.com/cloud-exit (**HTTP 200**, 43,692 bytes; index of all posts).
   - Primary post #1 (announcement): David Heinemeier Hansson (DHH), *Why we're leaving the cloud*, `October 19, 2022` — https://world.hey.com/dhh/why-we-re-leaving-the-cloud-654b47e0 (**HTTP 200**, 11,301 bytes).
   - Primary post #2 (hardware/math): DHH, *We stand to save $7m over five years from our cloud exit*, `February 21, 2023` — https://world.hey.com/dhh/we-stand-to-save-7m-over-five-years-from-our-cloud-exit-53996caa (**HTTP 200**, verified via `google:browse`).
   - Primary post #3 (compute exit complete): DHH, *We have left the cloud*, `June 23, 2023` — https://world.hey.com/dhh/we-have-left-the-cloud-251760fb (**HTTP 200**, 11,684 bytes).
   - Primary post #4 (interim run-rate): DHH, *Our cloud exit has already yielded $1m/year in savings*, `September 15, 2023` — https://world.hey.com/dhh/our-cloud-exit-has-already-yielded-1m-year-in-savings-db358dea (**HTTP 200**).
   - Primary post #5 (FAQ): DHH, *The Big Cloud Exit FAQ*, `December 19, 2023` — https://world.hey.com/dhh/the-big-cloud-exit-faq-20274010 (**HTTP 200**).
   - Primary post #6 (first clean full year): DHH, *Our cloud-exit savings will now top ten million over five years*, `October 17, 2024` — https://world.hey.com/dhh/our-cloud-exit-savings-will-now-top-ten-million-over-five-years-c7d9b5bd (**HTTP 200**, verified via `google:browse`).
   - Primary post #7 (S3 storage leg): DHH, *It's five grand a day to miss our S3 exit*, `March 26, 2025` — https://world.hey.com/dhh/it-s-five-grand-a-day-to-miss-our-s3-exit-b8293563 (**HTTP 200**, 9,523 bytes).
   - Secondary cross-check tracker: MetroColo Advisory, *Cloud Repatriation: Who Left the Cloud, What It Saved* — https://metrocoloadvisory.com/cloud-repatriation/ (**HTTP 200**; notes 37signals moved off AWS compute first [partial] before S3 exit).
2. **Source quality tier:** `Tier 2: Primary engineering / official postmortem / financial disclosure` (private company — **NOT** audited SEC/GAAP filings!).
   - **Vendor / ideological bias risk: HIGH (explicitly flagged).** The author (David Heinemeier Hansson, co-owner & CTO of 37signals) is (a) a vocal anti-cloud advocate promoting a contrarian brand narrative, (b) creator/maintainer of **Kamal**, the open-source deployment tool built during this exit and publicly evangelized as part of the story, and (c) self-reporting unaudited private-company figures without publishing full audited P&L, colocation renewal terms, or staff-hour allocations. Secondary press largely repeats DHH's numbers verbatim rather than auditing them.
3. **Industry and organizational context:** U.S. private, bootstrapped mid-market software/SaaS company (Basecamp project management, HEY email, and six legacy products: Basecamp Classic, Highrise, Writeboard, Campfire, Backpack, Ta-da List). Unlike Big Tech hyperscalers or VC-backed startups, 37signals is privately owned by its founders, profitable, mature (founded >20 yrs ago), with **stable, predictable workloads** and an existing in-house operations team already operating **two geographically dispersed colocation data centers** via **Deft** (8 dedicated racks, 4 per DC).
4. **Decision date:**
   - Decision announced: `October 19, 2022`.
   - Compute / DB / cache / search migration completed (7 cloud apps, incl. HEY): `June 2023` (`June 21, 2023` — "Wednesday" prior to June 23 post).
   - First full "clean" year post-reserved-instance expiration: calendar year `2024` (reported `October 17, 2024`).
   - Final AWS S3 4-year contract expiry & planned exit deadline: `June 30, 2025` (status as of March 26, 2025: Pure Storage hardware racked, ~6 PB transfer planned; **post-June-2025 primary confirmation post NOT listed on `basecamp.com/cloud-exit`** when checked Dec 30, 2026).
5. **Available alternatives:**
   1. Remain on **AWS & Google Cloud** (including reserved instances / multi-year commitment discounts, managed services such as Aurora/RDS and OpenSearch, and S3 for 8–10 PB object storage).
   2. Move to an **enterprise Kubernetes provider** on own hardware (explicitly trialed and rejected as `"a brief detour down a blind alley"` in late 2022/early 2023).
   3. **Exit public cloud to owned hardware in existing Deft colocation racks** using open-source tooling (KVM + Docker + newly built **Kamal** for compute; **Pure Storage** S3-compatible NVMe flash arrays for object storage).
   4. Migrate to a smaller cloud provider or hybrid mix (keeping S3 temporarily until 4-year contract expired — which 37signals actually executed as a staged transition!).
6. **Actual decision:** Phased **cancellation and non-renewal** of public-cloud subscriptions:
   - **Phase 1 (2023):** Migrated seven applications (incl. HEY and six heritage apps) off AWS/Google Cloud compute, Aurora/RDS, cache, and OpenSearch onto owned **Dell R7625** servers (4,000 vCPUs, 7,680 GB RAM, 384 TB NVMe) inside 37signals' existing Deft racks; allowed 1-year reserved instances to roll off by end of 2023.
   - **Phase 2 (scheduled by June 30, 2025):** Decided not to renew 4-year AWS S3 contract (`~$1.5M/yr` run rate in Mar 2025; `~$1.3M/yr` in Oct 2024) and procured **18 PB dual-DC Pure Storage** flash arrays (S3-compatible API) to transfer `"almost six petabytes"` off AWS S3 using AWS's free 60-day exit egress window. *(Note: actual AWS account deletion completion is **not** independently verified via a post-June-2025 primary receipt on `basecamp.com/cloud-exit`.)*
7. **Identified decision authority:** Co-owner & CTO **David Heinemeier Hansson (DHH)** (with Director of Operations Eron), exercising direct founder/owner authority of a private company without external VC board or public-market governance constraints.
8. **Documented decision criteria:**
   - **Unit economics / TCO** for steady, predictable workloads (renting cloud vs 5-year amortized capex + existing colocation power/bandwidth).
   - **Operational simplicity & architectural control** (avoiding proprietary managed services, enterprise Kubernetes complexity, and multi-year vendor lock-in).
   - **Performance** (faster AMD Zen4 / NVMe hardware vs virtualized cloud instances).
   - **Core values** ("independence and loyalty to the original ethos of the internet" — referenced in *Five values guiding our cloud exit*).
9. **Financial considerations (all USD, unaudited self-reported corporate figures):**
   - **2022 baseline cloud spend:** `~$3.2M/yr` total (`~$2.3M/yr` compute/DB/cache/search + `"just under a million"` for ~8 PB S3 storage; note secondary sites sometimes cite `$3,201,564`, which was NOT confirmed verbatim in the fetched primary posts, so `~$3.2M/yr` is retained).
   - **Phase 1 — Compute/DB/cache/search (2023–2024):**
     - Existing Deft colocation baseline: `~$60,000/mo` = **`~$720,000/yr`** (8 dedicated racks across 2 DCs — already paid/over-provisioned, so no incremental rack/power lease required!).
     - Dell hardware capex: projected `~$600,000` (Feb 2023, `$120,000/yr` amortized over 5 yrs); described as `"about half a million dollars"` in Sep 2023; finalized as **`~$700,000`** `"in the end"` (Oct 2024), `"entirely recouped during 2023"`.
     - Projected Phase 1 total annual run rate (Feb 2023 math): `$720K + $120K = $840K/yr` vs `$2.3M/yr` cloud = `~$1.46M/yr` (~`$1.5M/yr`) savings − `$0.5M` 5-yr contingency = **`~$7M` over 5 years**.
     - Actual 2024 cloud bill: dropped from `$3.2M/yr` to **`$1.3M/yr`** (all S3) → **`~$1.9M/yr`** reduction in cloud billing (note: Oct 2024 post does *not* subtract ongoing `$720K/yr` Deft colocation cost from that `$1.9M` delta — wait, read carefully! `~$3.2M` was *cloud* only, and `~$720K` Deft was already an existing non-cloud expense; because all new Dell servers fit inside the *already-paid* racks, incremental recurring colocation cost was ~$0, leaving `~$1.9M/yr` gross cash savings minus `~$140K/yr` 5-yr Dell depreciation = **`~$1.76M/yr` net** vs 2022 baseline!).
   - **Phase 2 — AWS S3 object storage (planned June 30, 2025):**
     - S3 spend: **`$1.3M/yr`** (Oct 2024, ~10 PB across duplicate regions) → **`"just shy of $1.5 million/year"`** (Mar 2025, moving `"almost six petabytes"`).
     - Pure Storage capex (18 PB dual-DC): **`~$1.5M`** initial hardware + **`"a bit less than a million"`** over 5 years for warranty/support (`~$2.5M` 5-yr outlay vs `~$7.5M` at `$1.5M/yr` S3 → **`~$4M–$5M` 5-yr projected savings**; DHH cites `"another four million"` in Oct 2024 and `"almost five million"` in Mar 2025).
     - **Contractual overrun penalty:** missing the June 30, 2025 S3 exit date would cost **`$5,000/day`** (`$35,000/week`, `$150,000/month`) on AWS.
     - **Data egress fee:** **`$0`** under AWS's post-March-2024 free 60-day exit egress program (previously would have cost `"hundreds of thousands of dollars"`).
   - **Combined 5-year savings claim:** Revised from `~$7M` (Feb 2023, compute only) to **`"well over ten million dollars over five years"`** (Oct 2024, compute + S3).
   - **Operations headcount:** Reported `"still the same"` — `$0` incremental ops payroll hired.
10. **Switching and implementation costs:**
    - **Hardware capex:** `~$700K` (Dell servers) + `~$1.5M` (Pure Storage arrays) + `<$1M` 5-yr storage support/warranty.
    - **Internal engineering & opportunity cost (unquantified!):** 6 months of migration effort across 7 apps (Jan–Jun 2023); DHH personally spent `"six weeks"` bootstrapping Kamal v1; multi-week `"babysitting"` of a ~6 PB S3 transfer over a 40-Gbit pipe; brief abortive trial with an enterprise Kubernetes provider. No dollar valuation of engineering hours is published.
    - **Contractual lock-in overhang:** 1-year reserved instances delayed full compute savings until end of 2023; 4-year S3 commitment (signed 2021) forced parallel/staged exit through June 30, 2025.
    - **Egress cost:** Avoided (`$0`) via AWS's free exit egress policy.
11. **Organizational incentives:** As a private, founder-owned SaaS company optimizing for **cash profit distributions** rather than VC growth multiples or hyperscaler-credit subsidies, `$2M/yr` in saved AWS spend flows directly to bottom-line owner profit. Conversely, DHH had strong reputational/brand incentives (public thought leadership, book/podcast ecosystem, Kamal adoption) to highlight the exit's success and downplay friction.
12. **Risk and accountability:** Hardware failure / outage risk (mitigated via dual-DC active/failover redundancy 1,000 miles apart and Deft `"white gloves"` remote-hands service); missed-deadline contract cliff (`$5,000/day` post-June-30 S3 overage); multi-petabyte data-loss risk during migration; key-person / ops-team concentration risk (no large cloud-SRE buffer). Accountability rests directly with co-owners DHH and Jason Fried — no external auditors or shareholders.
13. **Stated reasons:** Cloud `"excels at two ends of the spectrum"` (tiny/early apps with zero customers, and wildly spiky/irregular loads like HEY's 300,000-signup launch surge). Once workloads become **large, steady, and predictable**, cloud pricing extracts a steep rental premium without delivering the promised reduction in operational complexity (`"We've seen all the cloud has to offer"`), especially for managed services (Aurora/RDS, OpenSearch, S3).
14. **Independently supported explanations:**
    - *Documented facts:* (a) 37signals **already possessed** an experienced ops team and 8 pre-paid/over-provisioned Deft colocation racks (`$720K/yr`), eliminating the biggest greenfield barrier to cloud exit; (b) AWS's **March 2024 free egress policy** removed a six-figure exit fee on ~6 PB; (c) Multi-year cloud commitments (1-yr RIs, 4-yr S3) governed exact cancellation timing; (d) 37signals had unusually simple, self-contained Rails/containerized architectures rather than deep serverless/Lambda/proprietary AI dependencies.
    - *Inference:* Because 37signals' 2022 AWS bill was heavily skewed toward **high-margin managed services** (Aurora/RDS, OpenSearch) and **multi-PB duplicated S3 storage**, the gap between cloud list/RI rates and commodity NVMe/Dell hardware was unusually wide relative to a cloud-native app heavily optimized on EC2 Spot or Graviton.
15. **Alternative explanations:**
    - **Unoptimized cloud baseline:** 37signals may have compared **unoptimized managed AWS spend** against heavily tuned owned hardware rather than first running an aggressive AWS optimization (e.g., Graviton, self-managed Postgres/Elasticsearch on EC2, S3 Glacier/Intelligent-Tiering, EDP renegotiation).
    - **Unpriced opportunity cost of senior engineering time:** Building Kamal + migrating 7 apps + moving 6 PB diverted top engineers (including CTO) whose opportunity cost could exceed hundreds of thousands of dollars—omitted from DHH's cash math.
    - **Missing colocation expansion/refresh horizon:** `"Fitting in existing racks"` works only once; the next growth step requires new racks, power, or a 3rd international DC (mentioned in Oct 2024 post).
    - **Ideological/brand motive:** DHH's public anti-cloud positioning and Kamal open-source launch create strong confirmation/narrative incentives.
16. **Missing evidence:**
    - Audited financial statements / third-party verification of the 2022 AWS invoice (`$3.2M` breakdown by service), 2024 cloud invoice (`$1.3M`), Dell invoice (`~$700K`), Pure Storage invoice (`~$1.5M`), and Deft colocation contract.
    - Counterfactual benchmark: what AWS spend would have been after an equivalent in-cloud optimization (without exiting).
    - **Actual post-June-30, 2025 S3 exit confirmation** (whether 6 PB finished migrating on time, avoided the `$5,000/day` cliff, and whether the AWS account was actually deleted — not posted on `basecamp.com/cloud-exit` as of Dec 30, 2026).
    - Quantified internal labor hours, downtime/incident metrics, and 5-to-7-year realized hardware failure/replacement costs.
    - Whether 37signals retains *any* minor cloud dependencies (DNS, CDN, email relay, backups, third-party SaaS).
17. **Potentially transferable decision rule:** For organizations spending `>$1M/yr` on cloud infrastructure with **stable, predictable, non-spiky workloads**, existing ops competence, and **low coupling to proprietary cloud-native APIs**, re-benchmark committed cloud renewals against owned/colocated hardware (plus transition capex, **unoptimized-cloud vs optimized-cloud baseline**, and contract-expiry cliffs) 12–18 months before renewal dates.
18. **Conditions under which that rule fails:** Fails when (a) workloads are highly bursty, seasonal, or uncertain (e.g., hyper-growth startups, event spikes); (b) the firm has **no existing ops team or colocation footprint** (hiring 2–4 SREs at `$150K–$250K` each immediately wipes out `$500K–$1M/yr` savings); (c) the stack relies deeply on proprietary serverless, global multi-region CDN, or managed AI/GPU APIs; (d) capital is constrained (opex vs upfront capex); or (e) high exit egress charges or multi-year early termination penalties apply.
19. **Evidence strength and limitations:** **Moderate.** Rare, detailed, multi-year *primary* disclosure with concrete dollar ranges, hardware specs, contract-cliff mechanics, and staged execution timestamps. However, it is **NOT** `Strong` because it relies on unaudited self-reporting by a single private company with high author/ideological/tooling-promotion bias, omits internal labor opportunity costs and an optimized-in-cloud counterfactual, and lacks a verified post-June-2025 final S3 completion filing on the primary hub.

---

### Case `DMI-C4-02`: State Government of Schleswig-Holstein (Germany) — Phased Exit from Microsoft Exchange, Outlook, Office & Access

1. **Public source URL(s) and publication date:**
   - Primary #1 (Exchange/Outlook exit complete): Land Schleswig-Holstein, *Meilenstein für digitale Souveränität im Land*, `October 6, 2025` — https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2025/IV/251006_ox-umstellung-abschluss?nn=e65d7965-27f2-43e0-b3d4-54a5dcf3a9ba (**HTTP 200**, 228,485 bytes).
   - Primary #2 (LibreOffice ~80% milestone + €15M / €9M figures): Land Schleswig-Holstein, *LibreOffice ersetzt Microsoft: Schon fast 80 Prozent der Arbeitsplätze…*, `December 4, 2025` — https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/Presse/PI/2025/cds/251204_cds_open-source?nn=e65d7965-27f2-43e0-b3d4-54a5dcf3a9ba (**HTTP 200**, 225,699 bytes).
   - Primary #3 (Microsoft Access phase-out): Land Schleswig-Holstein, *Land löst Microsoft Access ab*, `July 7, 2026` — https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/III/260707_abloesung_microsoft_access (**HTTP 200**, 230,872 bytes).
   - Primary #4 (36,340 teacher accounts migrated): Land Schleswig-Holstein, *30.000 Lehrkräfte nutzen Open-Xchange*, `December 14, 2026` — https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/IV/261214_ox_lehrkraefte (**HTTP 200**, 227,528 bytes).
   - Secondary investigative audit (Tier 4, verifying parliamentary budget documents): Olivier Laurelli / `l0g.fr`, *Leaving Microsoft, 5/7: funding the transition years*, `October 9, 2026` — https://l0g.fr/en/analysis/leaving-microsoft-5-transition-costs/ (**HTTP 200**, 145,262 bytes).
     - *Primary parliamentary citation caveat:* `l0g.fr` links to three Landtag Schleswig-Holstein PDFs (`drucksache-20-03678.pdf` [Oct 21, 2025], `umdruck-20-05672.pdf` [Dec 3, 2025], `umdruck-20-07214.pdf` [Sep 21, 2026]). Direct automated download of those three `landtag.ltsh.de` URLs returned **HTTP 404** from this VM on Dec 30, 2026; therefore, all Landtag-specific figures below are explicitly labeled **secondary-transcribed via `l0g.fr`** rather than directly inspected in PDF.
2. **Source quality tier:** `Tier 1: Official procurement / audit / regulatory` (for the four HTTP-200 `schleswig-holstein.de` government releases on completed migrations) combined with `Tier 4: Reputable journalism corroborating primary` (for `l0g.fr`'s line-by-line parliamentary budget reconciliation). Political/communication bias risk: **Moderate** — official state press releases emphasize sovereignty wins and headline `"mehr als 15 Millionen Euro"` license savings without annualizing the period or pairing full cumulative transition outlays, which `l0g.fr` explicitly audits.
3. **Industry and organizational context:** European sub-national public administration, judiciary, police, and public education. Germany's northernmost federal state (*Land* Schleswig-Holstein; ~30,000 public-administration employees outside the tax administration across State Chancellery, ministries, agencies, judiciary, and state police, plus >30,000 school teachers). Supported by the state-owned IT service provider **Dataport** and vendor partners Open-Xchange and Univention, overseen by an Open Source Programme Office (OSPO).
4. **Decision date:** Multi-year staged execution (sovereignty strategy initiated 2020; key milestones):
   - `October 2, 2025`: **100% completion** of administrative email migration (`>40,000` mailboxes; Dec 4 release cites `"fast 44.000"`) from Microsoft Exchange/Outlook to Open-Xchange + Thunderbird (6-month transition).
   - `December 4, 2025`: **`~80%`** of non-tax-administration workstations migrated from Microsoft Office to **LibreOffice** (~20% retained partial MS Office dependencies due to specialist apps).
   - `July 7, 2026`: Accelerated replacement of **Microsoft Access** via open low-code platform announced.
   - `December 14, 2026`: **36,340 teacher email accounts** migrated to Open-Xchange 8 in `<24 hours` (9 TB data; 28M emails).
   - Linux desktop OS transition: State Chancellery migration reported completed by Dec 14, 2026; remaining departments ongoing.
5. **Available alternatives:**
   1. Renew **Microsoft Office / Outlook / Exchange** licenses with Software Assurance (full renewal scenario estimated at `~€18M`, period unstated, secondary-transcribed from `Umdruck 20/5672`), and eventually transition to Microsoft 365 / cloud.
   2. **Phased exit to open-source stack**: LibreOffice (replacing Word/Excel/PowerPoint), Open-Xchange + Thunderbird (replacing Exchange/Outlook), Nextcloud (SharePoint), OpenTalk (videoconferencing), Linux (Windows, staged), open low-code (MS Access), and open-source telephony — while retaining temporary Microsoft Office exceptions (~20%) where specialist applications (*Fachverfahren*) require compatibility.
6. **Actual decision:** **Executed cancellation/non-renewal** of Microsoft Exchange/Outlook across state administration and education (>76,000+ combined mailboxes across the Oct 2025 and Dec 2026 migrations), **~80% replacement** of Microsoft Office desktop licenses with LibreOffice (outside the tax administration, which was excluded from that scope), and **initiated replacement** of Microsoft Access and SharePoint/Windows. Not yet a 100% total Microsoft exit: ~20% of workstations still depend on Word/Excel for specialist administrative applications (*Fachverfahren*), and Windows/Active Directory/SharePoint exits remain phased.
7. **Identified decision authority:** State Government of Schleswig-Holstein (*Landesregierung*), led operationally by **Dirk Schrödter** (Minister for Digitalization / Head of State Chancellery) and **Dr. Dorit Stenke** (Minister for Education, for the school migration), executed by state IT provider **Dataport** with legislative budget oversight by the **Schleswig-Holstein Landtag**.
8. **Documented decision criteria:**
   - **Digital sovereignty & reduced single-vendor lock-in** (`"Unabhängigkeit von einzelnen Herstellern"` — primary stated driver across all official releases).
   - **Open standards & interoperability** (`Open Innovation und Open Source Strategie`, aligned with European sovereignty policy).
   - **Long-term license-cost economy** (avoiding recurring proprietary renewals and projected cloud-transition costs).
   - **Security, data control & operational reliability** (domestic hosting via Dataport).
9. **Financial considerations (all EUR):**
   - *Directly verified on `schleswig-holstein.de` (Dec 4, 2025):*
     - `"mehr als 15 Millionen Euro"` saved on license costs (`>€15M`, **period NOT specified as annual** in the press release!).
     - `"neun Millionen Euro"` (`€9M`) planned one-off 2026 investment for migration and open-source development.
   - *Secondary-transcribed from Landtag parliamentary docs via `l0g.fr` (HTTP 404 on direct PDF check):*
     - `Umdruck 20/5672` (Dec 3, 2025, pp. 4–5): `~€15M` = **avoided renewal** of MS Office + Outlook licenses with Software Assurance for ~80% of non-tax-admin workstations; full-renewal counterfactual = `~€18M` (note: **license renewal period NOT specified** — secondary blogs falsely claim "€15M/year"!). `€9M` = planned 2026 stage investment (incl. teacher/school Open-Xchange consolidation onto state infrastructure).
     - `Umdruck 20/7214` (Sep 21, 2026, p. 3): **actual reported transition spending** on *just two projects* (development, migration, training, plus change management for LibreOffice):
       - **2024–2025 combined:** LibreOffice **`€2.495M`** + Open-Xchange **`€15.5766M`** = **`€18.0716M`**
       - **2026 partial year (to Sep 21, 2026):** LibreOffice **`€0.253M`** + Open-Xchange **`€1.6747M`** = **`€1.9277M`**
       - **Subtotal (2024–Sep 2026, two projects only):** **`€19.9993M` (`~€20.00M`)**
     - `Drucksache 20/3678` (Oct 21, 2025, pp. 3, 5): projected **recurring net savings `>€5M/year` starting no later than 2030** (covering more than Office alone; **forecast**, not yet realized!).
   - *Unquantified:* Internal ministry/agency staff hours absorbed by the migration (`Drucksache 20/3678` explicitly states these were **not recorded**).
   - *Audited total exit cost & break-even date:* `Not publicly disclosed` (explicitly unestablished in `l0g.fr` review).
10. **Switching and implementation costs:**
    - Documented direct project outlays (`~€20.00M` across 2024–Sep 2026 for LibreOffice + Open-Xchange alone, plus `€9M` planned 2026 investments — note potential overlap between `€9M` planned 2026 budget and partial 2026 actuals, so **do not blindly sum**!).
    - Teacher email migration technical effort (Dec 14, 2026): 9 TB data, 28M emails, 309,000 calendar entries, 163,000 contacts, 5,000 tasks, 136,000 settings migrated in <24 hrs; **255 accounts (~0.7%)** needed minor follow-up.
    - Residual coexistence / long-tail friction: ~20% of admin workstations still require MS Office for specialist applications (*Fachverfahren*), extending dual-environment support; `l0g.fr` Part 1 (seen in search snippets) even cites a parliamentary reply (`20/3911`, Jan 5, 2026) where roads agency LBV had to buy **5 extra Excel licenses** because legacy app `SIB-Bauwerke` directly invoked Excel!
    - Unrecorded internal staff hours: training, template conversion, and peer support across ministries were **not logged**.
    - Secondary reporting (e.g., *heise online* / *FT/Irish Times* snippets) notes police/judiciary complaints about workflow friction and opposition criticism in Kiel — indicating meaningful unmonetized transition productivity costs (not independently quantified in official releases).
11. **Organizational incentives:** Political leadership (CDU/Green coalition cabinet in Kiel; Minister Schrödter) visibly championed digital sovereignty as a flagship European model (winning the Libre Prize in 2026, media/conference visibility), creating strong incentives to highlight milestone percentages (`80%`, `44,000`, `36,340`) and gross avoided renewals (`>€15M`). Meanwhile, tax administration was excluded, and judiciary/police bore day-to-day operational friction.
12. **Risk and accountability:**
    - Operational risk: Email/calendar disruption across police, courts, ministries, and schools; document/template incompatibility with external partners using Microsoft formats; specialist software (*Fachverfahren*) breaking when Excel/Access/Outlook hooks disappear.
    - Accountability: Parliamentary questioning in the Landtag (e.g., `Drucksache 20/3678`, `Umdruck 20/5672`, `Umdruck 20/7214`) forced partial budget transparency that was absent from the headline press releases.
    - Counter-risk mitigated: Reduced exposure to US cloud jurisdiction (CLOUD Act) and future forced cloud-license price escalations.
13. **Stated reasons:** Achieving **digital sovereignty**, eliminating single-vendor dependency (`"digitale Unabhängigkeit"`), controlling public-sector IT infrastructure on open standards, strengthening local/European open-source innovation, and generating economic savings (`>€15M` license savings announced Dec 2025; `>€5M/yr` expected by 2030).
14. **Independently supported explanations:**
    - *Documented facts:* (a) Unlike mere announcements (cf. excluded Denmark pilot `EX-B-02`), Schleswig-Holstein **actually executed** massive cutovers (>40K–44K admin mailboxes + 36,340 teacher accounts + ~80% LibreOffice adoption); (b) **Substantial upfront multi-year transition spending (`~€20.00M` on just two projects through Sep 2026)** occurred *before* the projected recurring `>€5M/yr` savings (by 2030); (c) Secondary blogs routinely **misread** the `>€15M` avoided renewal as an *annual* recurring saving, overstating near-term ROI; (d) Technical debt in specialist apps (`~20%` MS Office retention) prevents instant 100% contract termination.
    - *Inference:* Schleswig-Holstein's decision was **primarily strategic/sovereignty-driven** (willing to fund multi-year transition costs and political friction), with cost avoidance serving as secondary fiscal justification rather than the sole trigger.
15. **Alternative explanations:**
    - Potential **political-showcase motive** — establishing Schleswig-Holstein as Europe's digital-sovereignty leader and funding local/European IT ecosystem (Dataport, Open-Xchange, Univention, local open-source grants).
    - **Avoided-cloud-cost narrative inflation**: `Drucksache 20/3678` mentions anticipated Microsoft cloud-migration costs *not yet modeled* in the Oct 2025 comparison; without an independent audit, the true counterfactual Microsoft renewal/cloud cost over 5–10 years remains unverified.
    - Possible **unrecorded productivity drag**: Police/judiciary hours lost to software friction or format incompatibilities are excluded from the reported euros, meaning true economic breakeven may be slower than headline budgets imply.
16. **Missing evidence:**
    - Direct live PDF access to Landtag documents `20/3678`, `20/5672`, and `20/7214` (returned HTTP 404 from this VM — figures rely on `l0g.fr` transcription).
    - Exact **duration/term** of the avoided `~€15M` Microsoft renewal (1 year vs 3 years vs multi-year EA).
    - Independent audit report (e.g., *Landesrechnungshof* Schleswig-Holstein Court of Auditors) verifying total program cost (incl. Dataport, Linux, Nextcloud, OpenTalk, MS Access replacement, unrecorded ministry staff time) vs net recurring savings.
    - Full productivity/helpdesk-ticket statistics from police, judiciary, and schools post-cutover.
    - Overlap reconciliation between the `€9M` planned 2026 investment and `€1.93M` reported 2026 partial spending.
17. **Potentially transferable decision rule:** Large enterprise/public-sector software exits **must separate three distinct cash lines** before approving cancellation: (1) **avoided renewal** (with its exact contract term specified!), (2) **multi-year transition + coexistence + unrecorded internal labor costs**, and (3) **steady-state recurring operating/maintenance costs** of the replacement — and **explicitly inventory hidden application hooks** (macros, Excel/Outlook calls, specialist apps) because the last 20% of seats often dictates when the legacy contract can actually terminate.
18. **Conditions under which that rule fails:** Fails to justify exiting when (a) the buyer lacks an internal/public IT operator (like Dataport) capable of sustaining open-source infrastructure post-cutover; (b) **unrecorded internal productivity losses** or mission-critical specialist app rewrites exceed license savings; (c) leadership turnover kills political/budget support mid-transition (forcing a costly U-turn during coexistence, as in historic reversals); or (d) renewal savings are evaluated only over a single budget year rather than multi-year lifecycle.
19. **Evidence strength and limitations:** **Moderate–Strong.** Four HTTP-200 Tier 1 official government releases verify real, completed large-scale migrations through December 2026, paired with a rigorous Tier 4 investigative audit reconciling parliamentary documents and catching widespread media misreporting (`€15M` avoided renewal ≠ annual saving). Limited primarily by: (a) lack of direct access to the three `landtag.ltsh.de` PDFs (HTTP 404 on this VM), (b) no independent state Court of Auditors final TCO audit, (c) unrecorded internal staff labor hours, and (d) ongoing partial coexistence (~20% MS Office retention).

---

#### Excluded Candidate Cases (Investigated & Rejected)

| ID | Category Screened | Organization / Claim | URL Checked (Status) | Exact Reason for Exclusion |
|---|---|---|---|---|
| `EX-B-01` | Cat 4 (SaaS cancellation) | **Bombas** (leaving Adobe Commerce) & **Rainbow Shops** (leaving Salesforce Commerce Cloud) | https://www.shopify.com/enterprise/blog/shopify-plus-migration (`HTTP 200`, published Nov 8, 2026) | **Vendor marketing only.** Claims (`"cut platform fees by 80%"`, `"$108,000 in annual platform cost savings"`) appear solely on direct competitor **Shopify's** migration blog without independent buyer filings, audited totals, switching/implementation costs, contract terms, or named decision authority. |
| `EX-B-02` | Cat 4 (SaaS cancellation) | **Danish Ministry of Digital Affairs** ("Denmark dumps Microsoft Office & Windows for Linux") | http://www.linux-magazine.com/Online/News/LibreOffice-Tested-as-Possible-Office-365-Alternative (`HTTP 200`, Jun 16, 2025); https://www.pcgamer.com/software/operating-systems/denmark-is-switching-to-linux/ (`HTTP 200`, Jun 22, 2025); https://linuxstans.com/denmark-ends-open-source-office-pilot/ (`HTTP 200`, Nov 1, 2026) | **Misreported & unexecuted pilot (no cancellation completed).** Original *Politiken* report erroneously claimed a Windows→Linux switch (later corrected). The actual June 19, 2025 pilot involved only **~38 staff** testing Collabora Online inside cBrain's F2 case system, hit template/formatting bugs, never held its planned October 2025 evaluation workshop, and halted around the 2026 election/reorganization without canceling Microsoft 365 licenses or publishing cost data. |
| `EX-B-03` | Cat 3 (Higher-priced vendor) | **U.S. Army / USACE — `Facility Services Management, Inc.` (GAO `B-420102.3`)** (Travis AFB medical facility O&M) | https://www.gao.gov/products/b-420102.3 (`HTTP 403` to urllib; `google:browse` unavailable) | **Wrong direction (lowest-priced bidder WON) + WAF access block.** Agency explicitly *declined* to pay a `$12 million` price premium for FSMI's higher-rated proposal and awarded to lower-priced Valiant Government Services (note: useful as a negative control showing agencies do NOT always pay up, but ineligible for Cat 3). Also `gao.gov` returned HTTP 403 directly. |
| `EX-B-04` | Cat 3 (Higher-priced vendor) | **Australian Dept. of Defence — Land 400 Phase 3 Infantry Fighting Vehicles (ANAO Report No. 26, 2025–26)** | https://www.anao.gov.au/sites/default/files/2026-03/Auditor-General_Report_2025-26_26.pdf (timed out from this VM) | **Insufficient comparative price transparency + timeout.** ANAO audit summary (Mar 30, 2026) found `"inconsistent treatment of risk and price adjustments"` and `"absence of clearly articulated weighting or prioritisation of evaluation criteria"`; losing tender price and exact score matrix were not available in the accessible snippet, and direct PDF retrieval timed out. |

*(Note: A fifth Federal protest — U.S. Federal Bureau of Prisons `CORE O'Ahu, LLC`, GAO `B-421714; B-421714.2`, Aug 31, 2023, where BOP paid a 34% price premium to Dismas Charities over lower-priced CORE O'Ahu [`$9,801,210` vs `$14,908,899`] — was also investigated but **not** selected for `DMI-C3-01`/`02` because `gao.gov` returned `HTTP 403` to direct verification and `google:browse` could not access it, preventing full inspection of why the headline table prices diverged from the text's `"34 percent price premium"`. Preferring Maine `RFP# 202005084` and Newark `RFP 17-05` ensured complete verbatim access to every bid price and score.)*


---

### Module C — Categories 5 & 6 (`DMI-C5-01`–`02`, `DMI-C6-01`–`03` + `3` Excluded)

#### DMI-01 Public Research Worker C — Categories 5 & 6 Evidence Pack

**Scope:** Independent public evidence collection for:
- **Category 5** — Failed internal development followed by purchasing (`DMI-C5-01`, `DMI-C5-02`)
- **Category 6** — Vendor replacement or consolidation (`DMI-C6-01`, `DMI-C6-02`, `DMI-C6-03`)
- **Excluded Candidates** — 3 investigated and rejected candidates with exact exclusion rationale

**Source & Verification Standard:** All URLs listed below were checked via live web search and/or page browsing on 2026-12-30. Primary/audit/regulatory filings (`Tier 1`) and official/independent retrospectives (`Tier 2`) are prioritized; vendor press releases and secondary news reporting (`Tier 3`/`Tier 4`) are flagged explicitly for bias risk and never used as sole support. Where a URL could not be directly parsed by the browse tool (e.g., PDFs or bot-gated pages), verification relied on official index/abstract pages or indexed excerpts, noted transparently in the source notes.

**Portfolio Summary:**
| Case ID | Category | Organization | Industry | Geography | Decision Date | Source Tier | Evidence Strength |
|---|---|---|---|---|---|---|---|
| `DMI-C5-01` | Cat 5 | U.S. Department of Veterans Affairs (VA) | Healthcare / Federal Public Sector | United States | June 2017 (Determination & Findings); May 17, 2018 (award) | Tier 1 (GAO, Congressional) | Strong |
| `DMI-C5-02` | Cat 5 | British Broadcasting Corporation (BBC) | Media / Public Service Broadcasting | United Kingdom | May 2013 (DMI cancellation) → 2013–2017 modular procurement | Tier 1 (NAO, UK Parliament PAC) | Moderate–Strong |
| `DMI-C6-01` | Cat 6 | University of Wisconsin System (Universities of Wisconsin) | Higher Education | United States (WI) | Oct 8, 2020 (program Res. 11507); July 8, 2021 (Workday contract) | Tier 1 (Board of Regents records) | Strong |
| `DMI-C6-02` | Cat 6 | Southwest Airlines Co. | Commercial Aviation / Airline | United States | May 2014 (selection); May 2017 (full cutover) | Tier 1 (SEC 10-K, EU merger filing, CNMV) | Strong |
| `DMI-C6-03` | Cat 6 | City of Munich (*Landeshauptstadt München*) | Municipal Government | Germany (EU) | Feb 15, 2017 (strategy vote); Nov 2017 (rollout approval) | Tier 2 (EU OSOR, trade press citing council) | Moderate |

**Evidence Strength Key:**
- **Strong:** Multiple independent Tier 1 primary records (GAO/NAO/SEC/Board of Regents) confirm the decision, alternatives, authority, financials, and post-decision outcomes.
- **Moderate–Strong:** Tier 1 records strongly verify cancellation and transition strategy, with partial granularity on individual downstream commercial contract values.
- **Moderate:** Authoritative institutional retrospective and consistent multi-source press reporting verify the decision and budget estimate, while key internal documents (e.g., confidential consultant report, full council vote text) are not publicly available in primary form.

**Source Quality Tier Key:**
- **Tier 1:** Official audit reports (GAO, NAO), parliamentary/congressional records, regulatory filings (SEC 10-K/S-1, EU merger decisions, CNMV), and official governing-board records.
- **Tier 2:** Official governmental/intergovernmental retrospectives (European Commission OSOR), official procurement registries, and rigorous technical/advocacy documentation (with bias noted).
- **Tier 3:** Established independent journalism and specialist trade press reporting primary announcements or citing non-public audits.
- **Tier 4:** Vendor/joint press releases, corporate marketing, or secondary summaries (used only as supplemental corroboration with bias flagged).

---

#### Category 5 — Failed Internal Development Followed by Purchasing

### `DMI-C5-01` — U.S. Department of Veterans Affairs (VA): Abandoning In-House `VistA` Modernization → Purchasing Commercial `Cerner Millennium` (`Oracle Health`) EHRM

1. **Public source URL(s) and publication date**
   - U.S. Government Accountability Office (GAO), *VA Electronic Health Record Modernization: System Deployed to 13 Sites in 2026 and Work Planned to Continue at an Accelerated Pace*, **GAO-27-109529**, published **November 18, 2026**: `https://www.gao.gov/products/gao-27-109529` (live-verified via browse). Related Senate Veterans' Affairs Committee testimony PDF: `https://www.veterans.senate.gov/services/files/0A0FE42A-A4E5-45EC-BF71-5F73DAF96703` (indexed excerpt verified; Nov 18, 2026). Full HTML report index: `https://files.gao.gov/reports/GAO-27-109529/index.html` (indexed excerpt verified; browse tool unable to fetch directly).
   - U.S. GAO, *Electronic Health Records: VA Making Incremental Improvements in New System but Needs Updated Cost Estimate and Schedule*, **GAO-25-106874**, published **March 12, 2025**: `https://www.gao.gov/products/gao-25-106874` (live-verified via browse).
   - U.S. GAO, *VA Health IT Modernization: Historical Perspective on Prior Efforts and Ongoing Transition*, **GAO-18-208**, published **January 18, 2018**: `https://www.gao.gov/assets/690/689607.pdf` (indexed PDF excerpt verified; `gao.gov/products/gao-18-208` returned browse access block).
   - U.S. GAO Testimony before House Oversight Committee, **GAO-18-267T**, published **December 7, 2017**: `https://oversight.house.gov/wp-content/uploads/2017/12/GAO-Testimony_VA-IT-Oversight_12072017.pdf` (indexed PDF excerpt verified).
   - KCUR (NPR Kansas City), *VA Reaches 10-Year, $10 Billion Deal With Cerner To Upgrade Its Health Record System*, published **May 17, 2018**: `https://www.kcur.org/news/2018-05-17/va-reaches-10-year-10-billion-deal-with-cerner-to-upgrade-its-health-record-system` (live-verified via browse). *Source discrepancy note:* KCUR erroneously states Secretary Shulkin awarded a no-bid contract in "March 2016"; Tier 1 GAO reports (`GAO-18-208`, `GAO-18-267T`, `GAO-27-109529`) authoritatively date the sole-source *Determination and Findings* to **June 2017**.

2. **Source quality tier**
   - **Tier 1** (primary U.S. GAO audit reports and congressional testimony), supplemented by **Tier 3** public radio news (KCUR/NPR) solely for the May 2018 contract announcement statement by Acting Secretary Robert Wilkie. Zero reliance on vendor marketing. Note on bias: GAO is an independent legislative-branch watchdog; VA statements cited within GAO reports reflect agency positions.

3. **Industry and organizational context**
   - **Industry:** Healthcare / Federal Public Sector (integrated veteran health system).
   - **Organization:** U.S. Department of Veterans Affairs (VA) / Veterans Health Administration (VHA), serving more than **9 million veterans** across approximately **170 medical centers** and affiliated community-based outpatient clinics (`GAO-27-109529`, `GAO-25-106874`).
   - **Legacy baseline:** VA developed and maintained its internal **VistA** (Veterans Health Information Systems and Technology Architecture) electronic health record system across multiple facility instances over decades. Starting in 2001, VA pursued three prior modernization efforts: *HealtheVet* (terminated August 2010), *integrated Electronic Health Record (iEHR)*, and *VistA Evolution* (`GAO-18-208`).

4. **Decision date**
   - **June 2017:** Former VA Secretary signed the *Determination and Findings* invoking a public-interest exception to full and open competition (48 C.F.R. § 6.302-7) to solicit Cerner Corporation directly (`GAO-18-208`, `GAO-18-267T`, `GAO-27-109529`).
   - **May 17, 2018:** Initial 10-year IDIQ contract awarded/announced under Acting VA Secretary Robert Wilkie (KCUR, May 17, 2018; `GAO-27-109529`). (Note: Cerner was acquired by **Oracle Health Government Services, Inc.** in June 2022.)

5. **Available alternatives**
   - Continue internal modernization under **VistA Evolution** (including the enterprise Health Management Platform, eHMP, web interface assembling clinical data from VistA and DoD) (`GAO-18-208`).
   - Conduct a **full and open competitive procurement** among commercial EHR vendors (e.g., Epic, Cerner, etc.), rather than using a sole-source public-interest exception (implied statutory default bypassed under FAR 48 C.F.R. § 6.302-7 in `GAO-18-208`).
   - Re-attempt a joint VA–DoD custom system (previously attempted and abandoned as *iEHR* prior to *VistA Evolution* and DoD's separate acquisition of Cerner as *MHS GENESIS*).

6. **Actual decision**
   - VA abandoned further development/deployment of key *VistA Evolution* components (specifically halting the enterprise Health Management Platform) and launched its fourth modernization effort — the **Electronic Health Record Modernization (EHRM)** program — purchasing the commercial off-the-shelf (COTS) **Cerner Millennium** platform (now **Oracle Health**), matching DoD's *MHS GENESIS*, via a sole-source contract covering integration, configuration, testing, deployment, hosting, organizational change management, training, sustainment, and licenses (`GAO-18-208`, `GAO-27-109529`).
   - **Subsequent trajectory:** Initial go-live began October 2020 (Mann-Grandstaff VAMC, Spokane, WA) and expanded to 5 VA sites by 2022; **paused in April 2023** due to clinician/veteran feedback and patient safety concerns (except joint VA/DoD Lovell FHCC in March 2024); **restarted December 20, 2024**, with **13 sites deployed in 6 months during 2026** and 26 planned for 2027, targeting ~170 sites by 2031 (`GAO-25-106874`, `GAO-27-109529`).

7. **Identified decision authority**
   - **Secretary of Veterans Affairs** (David Shulkin signed the June 2017 *Determination and Findings* authorizing non-competitive solicitation; Acting Secretary Robert Wilkie finalized/announced the May 2018 contract award).
   - **Congress** exercises appropriations and oversight authority (appropriated $782M initially; mandated ongoing GAO reviews in Consolidated Appropriations Acts for FY2023 and FY2024) (`GAO-25-106874`, KCUR).

8. **Documented decision criteria**
   - **Seamless interoperability with DoD:** Adopting the *exact same commercial system* as DoD (*MHS GENESIS*) to eliminate manual/electronic reconciliation of separate systems (`GAO-18-208`).
   - **Standardization:** Minimizing customization and system differences across VA medical facilities and aligning clinical processes between VA and DoD (`GAO-18-208`).
   - **Speed / schedule expedition:** Expediting acquisition by waiving full and open competition under the FAR public-interest exception (48 C.F.R. § 6.302-7) (`GAO-18-267T`).
   - **Real-time single longitudinal record** for clinicians and patients across VA and DoD facilities (`GAO-18-208`).

9. **Financial considerations**
   - **Prior internal modernization sunk obligations (FY2011–FY2016):** Approximately **$1.1 billion USD** obligated across 783 contract actions and 138 contractors for *iEHR* (**$224 million USD**) and *VistA Evolution* (**$880 million USD**) (`GAO-18-208`). *(Note: HealtheVet records prior to August 2010 termination were unavailable due to 6-year FAR record retention rules.)*
   - **Initial EHRM contract ceiling (May 2018):** **$10 billion USD** over 10 years (5-year base + one 5-year option, later modified to five 1-year option periods), with **$782 million USD** initially appropriated by Congress (KCUR, May 17, 2018; `GAO-27-109529` testimony).
   - **2022 Independent cost estimate (IDA):** **$49.8 billion USD** total lifecycle cost (**$32.7 billion USD** over 13 years of implementation + **$17.1 billion USD** over 15 years of sustainment) (`GAO-25-106874`).
   - **September 2025 notional revised implementation estimate:** **$37.2 billion USD** through end of 2031 (including an average site implementation cost of **~$65 million USD**) (`GAO-27-109529`).
   - **February 2026 lifecycle cost estimate:** **$56.5 billion USD** total ($37.2B implementation/operation through 2031 + **$11.3 billion USD** 10-year sustainment + **$8 billion USD** additional sustainment funding) (`GAO-27-109529`).
   - **August 2026 contract modification:** Ordering period extended to **2031** and maximum base contract ceiling raised to **nearly $27 billion USD** (60+ task orders issued 2018–Nov 2026) (`GAO-27-109529`).

10. **Switching and implementation costs**
    - **Transition duality:** Facilities must continue running legacy *VistA* until cutover at each individual site (`GAO-18-208`).
    - **Site-level implementation cost:** Average **~$65 million USD** per site (`GAO-27-109529`).
    - **Remediation / rework costs during 2023–2025 reset:** Required 1,500+ configuration changes implemented by June 2024, ~1,800 unresolved change requests remaining as of Feb 2025, 14 highest-priority patient safety enhancements, pharmacy service fixes, and twice-yearly "block" updates (`GAO-25-106874`, `GAO-27-109529`).
    - **User productivity & safety friction:** As of September 2024, **75% (1,247 of 1,670)** of surveyed users disagreed or strongly disagreed that the new EHR made them as efficient as possible (`GAO-25-106874`).

11. **Organizational incentives**
    - **Inter-agency political mandate:** Strong congressional and executive pressure since 2001 (and reinforced by DoD's 2015 Cerner award) to achieve a single, seamless DoD–VA medical record for transitioning service members.
    - **Executive career & legacy pressure:** Terminating a 16-year cycle of criticized *VistA* modernization efforts in favor of a decisive, commercial "buy" signaled reform urgency (and bypassed prolonged procurement protests/timelines via sole-source authority).
    - **Vendor/contractor ecosystem dynamics:** Massive incumbent contractor base (138 contractors on *iEHR*/*VistA Evolution*) shifted toward a single prime COTS integrator (Cerner/Oracle Health).

12. **Risk and accountability**
    - **Acquisition & cost risk:** Bypassing competition eliminated competitive price tension and upfront requirements benchmarking; GAO designated VA health care a federal **High-Risk area**, citing EHRM cost/schedule governance failures (`GAO-25-106874`, `GAO-26-109393`, `GAO-27-109529`).
    - **Patient safety & operational risk:** Premature rollout led to the **April 2023 pause** after 5 sites due to veteran and clinician safety/usability concerns; 11 of 18 GAO recommendations remained not fully implemented as of November 2026 (`GAO-27-109529`).
    - **Schedule accountability:** VA still lacked a complete, independent total lifecycle cost estimate and integrated master schedule covering all ~170 sites beyond May 2028 as of November 2026 (`GAO-25-106874`, `GAO-27-109529`).

13. **Stated reasons**
    - VA stated that *VistA* modernization efforts had not achieved seamless, real-time DoD interoperability, and adopting DoD's exact commercial platform (Cerner/*MHS GENESIS*) would minimize facility-level customization, enforce process standardization across VA and DoD, eliminate manual/electronic data reconciliation, and expedite deployment (`GAO-18-208`, `GAO-18-267T`).

14. **Independently supported explanations (Facts vs. Inference)**
    - **Verified facts:**
      - VA spent at least $1.1B (FY2011–2016) on *iEHR* and *VistA Evolution* across 783 contract actions and 138 contractors before pivoting to Cerner (`GAO-18-208`).
      - DoD chose Cerner (*MHS GENESIS*) in 2015 and began Pacific Northwest deployment in February 2017 — 4 months before VA's June 2017 *Determination and Findings* (`GAO-18-267T`, `GAO-27-109529`).
      - VA explicitly invoked FAR 6.302-7 (public interest exception) to bypass open competition (`GAO-18-208`).
      - Post-purchase, lifecycle cost estimates escalated from a $10B initial contract ceiling (2018) to $49.8B (IDA, 2022) and **$56.5B (VA, Feb 2026)**, while deployments paused for ~20+ months (April 2023 to December 2024 restart announcement / 2026 live wave) and 75% of users at initial sites reported efficiency dissatisfaction in Sept 2024 (`GAO-25-106874`, `GAO-27-109529`).
    - **Inference:** Switching from failed in-house modernization to a COTS product *did not* eliminate requirements, customization, change-management, or schedule risk — VA effectively traded fragmented in-house modernization risk for single-vendor lock-in and massive enterprise integration risk. The sole-source selection prioritized *cross-agency platform alignment* (DoD parity) over competitive vetting of VA-specific clinical fit (e.g., Epic vs. Cerner vs. continued VistA modernization).

15. **Alternative explanations**
    - Political impatience and executive turnover (transition of administrations in 2017; firing of Secretary Shulkin in March 2018) drove a desire for a headline "commercial reset" rather than incremental *VistA* evolution.
    - Note that some VistA defenders (e.g., secondary critique report found during search, *not* relied on as Tier 1) argue VistA was actively modernizable (cloud-migrated to AWS VAEC by FY24) and already interoperable via standards, meaning the rip-and-replace may have reflected strategic preference rather than pure technical impossibility.

16. **Missing evidence**
    - Complete historical spending on *HealtheVet* (terminated August 2010; records purged under 6-year FAR retention rule) (`GAO-18-208`).
    - Independent apples-to-apples NPV comparison between completing *VistA Evolution*, running a competitive COTS RFP (e.g., Epic), and awarding sole-source Cerner.
    - Post-2026 user satisfaction survey results for the 13 newly deployed 2026 sites (noted as "not yet complete" in `GAO-27-109529`).

17. **Potentially transferable decision rule**
    - *When repeated internal/bespoke modernization attempts fail to achieve cross-enterprise standardization and external interoperability, buyers often pivot to the commercial platform already adopted by their primary operational peer — even bypassing competitive bidding to accelerate alignment.*

18. **Conditions under which that rule fails**
    - Fails when (a) the buyer's clinical/operational workflows diverge materially from the peer organization's workflows, requiring thousands of costly configuration changes; (b) sole-source procurement skips upfront requirements definition, lifecycle cost estimation, and integrated scheduling; or (c) vendor-lock-in and mega-contract scale erode buyer leverage once deployment begins (here pushing lifecycle estimates from $10B ceiling framing to $56.5B).

19. **Evidence strength and limitations**
    - **Strength:** **Strong.** Anchored by multiple independent Tier 1 GAO audits spanning 2017–2026 (`GAO-18-208`, `GAO-18-267T`, `GAO-25-106874`, `GAO-27-109529`), documenting pre-decision sunk costs, decision authority, procurement mechanism, criteria, post-decision pause/reset, and 2026 deployment/cost trajectory.
    - **Limitations:** Pre-2011 *HealtheVet* vendor payments are unavailable under FAR retention rules. Exact internal scoring/tradeoff memos behind the June 2017 *Determination and Findings* are not published verbatim in GAO summaries. Initial $10B contract ceiling (10 years) is frequently conflated in news media with total lifecycle cost estimates ($49.8B–$56.5B over 13–28 years including internal VA costs and sustainment); both are carefully separated above.

---

### `DMI-C5-02` — British Broadcasting Corporation (BBC): Canceling In-House `Digital Media Initiative` (DMI) → Modular Third-Party & Commercial Tool Procurement (`End-to-End Digital`)

1. **Public source URL(s) and publication date**
   - UK National Audit Office (NAO), *Memorandum on the BBC's Digital Media Initiative* (briefing page), published **January 28, 2014**: `https://www.nao.org.uk/briefings/memorandum-on-the-bbcs-digital-media-initiative/` (live-verified via browse). Full PDF (Jan 2014): `https://www.nao.org.uk/wp-content/uploads/2015/01/BBC-Digital-Media-Initiative.pdf` (indexed PDF excerpt verified).
   - UK Parliament, House of Commons Public Accounts Committee (PAC), *BBC Digital Media Initiative* inquiry publications hub (52nd Report **HC 985**, published **April 10, 2014**; Government Response **CM 8110**, June 19, 2014; Special Report **HC 528**, July 8, 2014): `https://committees.parliament.uk/work/4279/bbc-digital-media-initiative/publications/` (live-verified via browse).
   - UK Parliament PAC, Written Evidence **DMI0003** (BBC response), dated **January 31, 2014**: `https://committees.parliament.uk/writtenevidence/48353/html/` (live-verified via browse).
   - UK Parliament PAC, Oral Evidence **HC 985** (transcript of Feb 3, 2014 hearing, incl. Dominic Coles, Director of Operations, BBC): `https://committees.parliament.uk/oralevidence/3670/pdf/` (indexed PDF excerpt verified; Feb 4, 2014).
   - UK National Audit Office (NAO), *Management of the BBC's critical projects*, published **May 10, 2016**: `https://www.nao.org.uk/reports/management-of-the-bbcs-critical-projects/` (live-verified via browse). Summary PDF: `https://www.nao.org.uk/wp-content/uploads/2016/05/Management-of-the-BBCs-critical-projects-Summary.pdf` (indexed PDF excerpt verified; April 29, 2016).
   - **Corroborating trade / conference / procurement records for subsequent commercial purchasing:**
     - *Computer Weekly*, "BBC DMI row continues as Linwood defends 'working technology'" (Feb 4, 2014): `https://www.computerweekly.com/news/2240213696/BBC-DMI-row-continues-as-Linwood-defends-working-technology` (indexed excerpt verified; quotes BBC Director of Operations Dominic Coles on moving to "off-the-shelf technology" in chunked separate projects).
     - *The Guardian*, "BBC considering keeping 40-year-old system after £100m DMI failure" (Feb 5, 2014): `https://www.theguardian.com/media/2014/feb/05/bbc-digital-media-initiative-dmi-infax-fabric` (indexed excerpt verified; notes divisions like BBC Sport commissioning own/off-the-shelf solutions).
     - IASA–FIAT/IFTA 2020 Joint Conference schedule (confirming **BBC Cymru Wales** deployed commercial **Dalet Galaxy** Media Asset Management & Orchestration platform in its Cardiff HQ): `https://2020iasafiatiftaconference.sched.com/list/descriptions/` (indexed excerpt verified). GovMarket UK award record summary noting **Dalet SA** award May 30, 2017 (`https://www.govmarket.uk/contract/bbc-wales-media-asset-management-and-ingest-system-for-tv-online-production-455887` — indexed excerpt only; browse blocked; value listed as placeholder `£1.00`, real commercial value undisclosed).

2. **Source quality tier**
   - **Tier 1** for the DMI cancellation, internal-development failure, governance breakdown, write-off financials, and strategic pivot to modular `End-to-End Digital` (mix of in-house and third-party procurement) (NAO 2014, NAO 2016, UK Parliament PAC `HC 985` & `DMI0003`).
   - **Tier 2 / Tier 3** for specific named post-DMI commercial tool examples (BBC Wales `Dalet Galaxy` procurement notice summary & IASA–FIAT/IFTA conference program; *Guardian*/*Computer Weekly* reporting of PAC hearing statements).
   - **Bias note:** Written evidence `DMI0003` (BBC Executive) and `DMI0006` (former CTO John Linwood) represent adversarial institutional positions in a public parliamentary dispute; NAO reports provide the neutral audit baseline.

3. **Industry and organizational context**
   - **Industry:** Media & Public Service Broadcasting.
   - **Organization:** British Broadcasting Corporation (BBC), UK's publicly funded (licence-fee) national broadcaster (>23,000 employees cited in secondary commentary; governed at the time by the BBC Executive Board and BBC Trust).
   - **Program history:** DMI was established in **October 2006** to create a fully integrated, tapeless end-to-end digital production and archiving system. In February 2008, the BBC contracted **Siemens** (without open competition, under an existing blanket technology contract) to build DMI. After contract failure, Siemens was terminated by mutual agreement in **July 2009**, and the BBC took responsibility for building DMI **in-house from September 2009** without assessing value for money or risks of insourcing against alternatives (`NAO Jan 2014 PDF`).

4. **Decision date**
   - **May 2013:** BBC cancelled DMI (`NAO Jan 2014`, `HC 985`).
   - **2013–2017:** Transitioned replacement scope into the modular **End-to-End Digital** portfolio combining third-party commercial procurement and targeted in-house components (`NAO May 2016`), plus divisional off-the-shelf MAM/production tool procurements (e.g., BBC Wales **Dalet SA** award May 30, 2017).

5. **Available alternatives**
   - Continue funding and testing internal DMI development (Production Tools + Digital Archive) to completion (former CTO John Linwood argued Production Tools were salvageable; Accenture's March 2013 review found Digital Archive untested and insufficient stability coverage) (`DMI0003`).
   - Re-tender a single monolithic replacement integrator contract (rejected in favor of breaking projects apart).
   - **Decompose ("chunk up") requirements and purchase off-the-shelf / third-party commercial tools** plus reprocured managed services (e.g., Playout, commercial MAM/ingest, Adobe/Avid editing integrations) (`NAO May 2016`, `Computer Weekly` Feb 2014).
   - Retain legacy tape-based / 40-year-old *Infax* catalogue workflows as interim fallback (`Guardian` Feb 2014).

6. **Actual decision**
   - The BBC **cancelled the in-house DMI program in May 2013**, wrote off its assets, and shifted to **decomposed, modular delivery** under the **`End-to-End Digital`** critical project — explicitly defined by the NAO as *"a number of sub-projects comprising a mix of in-house development and procurement from third parties"*, including *Digital Delivery and Archiving* (absorbing elements formerly in DMI) and *Playout* (reprocurement of a managed service) (`NAO May 2016 Summary PDF`). Individual divisions also adopted/procured commercial off-the-shelf tools (e.g., BBC Sport; BBC Wales awarding Dalet SA for *Dalet Galaxy* MAM & ingest in May 2017).

7. **Identified decision authority**
   - **Cancellation & write-off:** BBC Director-General **Tony Hall** and BBC Executive Board, overseen by the **BBC Trust Finance Committee** (chaired by Anthony Fry, who formally notified the PAC Chair in May 2013) (`HC 985`, `UK Parliament`).
   - **Subsequent portfolio oversight:** BBC Executive Board & BBC Trust Value for Money Committee (chaired by Nick Prettejohn in 2016) (`NAO May 2016`).

8. **Documented decision criteria**
   - **Stop throwing "good money after bad" / delivery certainty:** Delays had eroded user confidence and pushed DMI past key operational milestones (e.g., Salford relocation) (`NAO Jan 2014`, `HC 985` oral evidence).
   - **Market maturity / availability of COTS:** BBC explicitly stated that *"off-the-shelf software available on the market overtook the capabilities expected from DMI"* (`DMI0003`, `Computer Weekly` Feb 2014).
   - **Modularity & risk containment:** Abandoning "one, integrated, all-works-or-nothing-works plan" in favor of smaller definable sub-projects each with its own business case, milestones, and single responsible owner (`Computer Weekly` Feb 2014, `NAO May 2016`).

9. **Financial considerations**
   - **Original DMI business case estimate (April 2007–March 2017):** Cost **£133.6 million GBP**; projected financial benefits **£97.9 million GBP** (`NAO Jan 2014 PDF`).
   - **Gross DMI expenditure:** **£125.9 million GBP** (`NAO Jan 2014`).
   - **Siemens settlement offset:** **£27.5 million GBP** (asset transfers, cash, and service credits from Siemens) (`NAO Jan 2014`).
   - **Net wasted cost / write-off:** **£98.4 million GBP** (`NAO Jan 2014`, `NAO May 2016`).
   - **Accenture estimated cost to replace Archive Database with off-the-shelf equivalent (March 2013):** **$6.8–$10.4 million USD (£4.3–£6.5 million GBP)** (`DMI0003`).
   - **Post-DMI `End-to-End Digital` total cost / specific Dalet SA contract value:** `Not publicly disclosed` in browsed summaries (full NAO 2016 PDF table figure not extractable without PDF parsing; GovMarket UK lists Dalet SA award value as placeholder `£1.00`).
   - **BBC critical-project portfolio context (Feb 2016):** 7 of 8 critical projects forecast total cost **£885.1 million GBP** against **£1.9 billion GBP** expected financial benefits across all 8 projects (`NAO May 2016`).

10. **Switching and implementation costs**
    - **Direct write-off:** £98.4 million GBP net loss from scrapped/depreciated DMI assets (`NAO Jan 2014`).
    - **Interim operational workaround costs:** Continued reliance on legacy tape/archiving systems (*Infax*), including manual real-time tape playback trials from Perivale to Broadcasting House (`Guardian` Feb 2014).
    - **Transition & parallel divisional spend:** Divisions like BBC Sport commissioned independent interim tools, creating fragmented integration overhead while transitioning to modular workflows (`Guardian` Feb 2014). Exact consolidated switching cost: `Not publicly disclosed`.

11. **Organizational incentives**
    - **Governance & accountability diffusion:** NAO identified *"lack of a senior responsible owner to act as a single point of accountability"* and high leadership turnover as root causes during the build (`NAO Jan 2014`).
    - **New executive "clean slate" incentive:** Incoming Director-General Tony Hall (took office April 2013) had an incentive to take one decisive write-off early in his tenure; former CTO John Linwood alleged in PAC testimony that Hall sought to *"maximise the write-down"* so there would be *"one write-down only"* (`HC 985` oral evidence).
    - **Production-division autonomy:** Operating divisions wanted commercially proven desktop editing tools (e.g., Adobe Premiere Pro) rather than waiting for centrally mandated internal software (`DMI0003`, `Computer Weekly`).

12. **Risk and accountability**
    - **Reputational & licence-fee accountability:** Intense scrutiny from Parliament's Public Accounts Committee (PAC) and UK press over £98.4M of licence-fee payer funds wasted (`HC 985`).
    - **Residual risk in successor program:** Even by May 2016, NAO noted that for *End-to-End Digital* *"it was not clear from the documentation what the overall accountability for the project encompassed"* (`NAO May 2016`).
    - **Governance reforms post-DMI:** BBC increased critical-project Executive Board reporting frequency from quarterly to monthly and cut reporting lag from **66 days (2013) to 27 days (2015)** (`NAO May 2016`).

13. **Stated reasons**
    - BBC Executive stated DMI was cancelled because core Production Tools and Digital Archive were incomplete/untested (506 of 590 System Integration Tests still incomplete in Oct 2012; only 11% passed), lateness destroyed the original business case (missing Salford move), and **the commercial off-the-shelf tool market had overtaken what DMI promised to build** (`DMI0003`, `Computer Weekly` Feb 2014).

14. **Independently supported explanations (Facts vs. Inference)**
    - **Verified facts:**
      - BBC insourced DMI from Siemens in Sept 2009 **without assessing value for money or risks against alternatives**, lacked an SRO, and failed to act on external reviewer warnings about poorly defined requirements (`NAO Jan 2014`).
      - BBC **cancelled DMI without formally examining the technical feasibility or remaining cost of completing it** (`NAO Jan 2014`).
      - Following cancellation, BBC explicitly adopted a mixed third-party procurement + in-house modular approach under *End-to-End Digital* (`NAO May 2016`), and regional/divisional units procured commercial products (e.g., Dalet Galaxy for BBC Wales, `IASA 2020`).
      - In October 2012, 68% of 160 accepted Change Board changes were technical or schedule changes (`DMI0003`).
    - **Inference:** Two forces converged: (1) chronic governance/requirements failure during the 2009–2012 internal build delayed delivery by years, and (2) during that multi-year delay, **commercial media asset management and desktop editing markets matured**, flipping the build-vs-buy equilibrium decisively toward buying modular off-the-shelf software.

15. **Alternative explanations**
    - Former CTO John Linwood argued to PAC that business units refused to standardize workflows, constantly shifted requirements (e.g., requesting Adobe Premiere Pro integration then changing Adobe products), and that cancellation was a premature executive/business decision rather than pure technical failure (`HC 985`, `DMI0006`).
    - Note also the accounting/political hypothesis: a new Director-General may have preferred a single large write-off in May 2013 to distance his administration from inherited losses.

16. **Missing evidence**
    - Full itemized spend of the successor *End-to-End Digital* third-party vendor contracts and actual realized value of the BBC Wales *Dalet SA* contract (placeholder `£1.00` in GovMarket summary).
    - Formal independent feasibility/cost-to-complete study for DMI (NAO explicitly confirmed BBC cancelled DMI *without* conducting one).
    - Unredacted 2013 Accenture technical review and PwC governance review full texts.

17. **Potentially transferable decision rule**
    - *When a multi-year bespoke internal platform slips past its target business window in a fast-moving software category, continuing the monolithic build carries rising opportunity cost — canceling and decomposing requirements into modular COTS/managed-service purchases reduces single-point-of-failure risk.*

18. **Conditions under which that rule fails**
    - Fails if (a) decomposition happens without clear portfolio-level accountability (NAO 2016 flagged this exact residual weakness in *End-to-End Digital*), causing integration drift across divisions; (b) cancellation is executed without checking the marginal cost-to-complete of salvageable assets; or (c) unique regulatory/archive metadata needs genuinely have no mature COTS substitute.

19. **Evidence strength and limitations**
    - **Strength:** **Moderate–Strong.** Failure of the internal build, exact write-off (£98.4M net / £125.9M gross), lack of VFM assessment on insourcing, and pivot to modular mixed procurement (*End-to-End Digital*) are **Tier 1** verified by NAO and UK Parliament.
    - **Limitations:** Unlike `DMI-C5-01` (one named $10B+ COTS replacement contract), the BBC's post-cancellation *purchasing* was deliberately fragmented across modular sub-projects and divisions (`End-to-End Digital`, BBC Sport, BBC Wales Dalet Galaxy), and public total contract values for those downstream commercial purchases are not disclosed in the browsed NAO summaries.

---

#### Category 6 — Vendor Replacement or Consolidation

### `DMI-C6-01` — University of Wisconsin System (`Universities of Wisconsin`): Consolidating Legacy `PeopleSoft` (Oracle) & Campus Systems onto `Workday` (`ATP`)

1. **Public source URL(s) and publication date**
   - UW System Board of Regents Meeting Book, **August 5, 2025** (confirming Oct 8, 2020 Resolution 11507, $212M budget, July 2025 go-live history): `https://www.wisconsin.edu/regents/download/meeting_materials/2025_meeting_materials/Meeting-Book---UW-System-Board-of-Regents-Meeting-(August-5,-2025).pdf` (indexed PDF excerpt verified).
   - UW System Board of Regents, *Administrative Transformation Program (ATP) Workday Implementation Update* (**Item 10**, **February 2025**): `https://www.wisconsin.edu/news/download/bor/Item-10.-Administrative-Transformation-Program-(ATP)-Workday-Implementation.pdf` (indexed PDF excerpt verified; 832 critical/high defects, 783 resolved [94%] as of 1/24/2025).
   - UW System Board of Regents, **Business & Finance Committee Meeting Record**, **October 5, 2023** (Huron amendment raising not-to-exceed to `$47,194,351.70` due to revised July 2025 go-live): `https://www.wisconsin.edu/regents/download/meeting_materials/2023_meeting_materials/October-5-2023-Business-&-Finance-Committee-Meeting-Record.pdf` (indexed PDF excerpt verified).
   - UW System News, *UW System offers status update on its five-year strategic plan (day 1 news summary)*, published **July 6, 2023** (approving `+$2.3M` Workday amendment, Huron hours amendment, and $5M each Avaap USA & Strata Information Group staff-augmentation contracts): `https://www.wisconsin.edu/news/archive/uw-system-offers-status-update-on-its-five-year-strategic-plan-day-1-news-summary/` (live-verified via browse).
   - UW System News, *Board approves UW System's 2021-22 Annual Operating Budget (day 1 news summary)*, published **July 8, 2021** (approving **10-year, $59M master service contract with Workday, Inc.** via NASPO ValuePoint): `https://www.wisconsin.edu/news/archive/board-approves-uw-systems-2021-22-annual-operating-budget-day-1-news-summary/` (live-verified via browse).
   - UW System 2023–24 Annual Budget Document (**August 22, 2023**): `https://www.wisconsin.edu/budget-planning/download/budget_documents/annual_budget_documents/2023-24-UW-System-Annual-Budget-Document.pdf` (indexed PDF excerpt verified).
   - UW–Madison Research & Sponsored Programs Symposium Agenda (2022) — confirms **Huron Research Suite (RAMP)** replacing legacy pre-/post-award research administration paired with Workday: `https://rsp.wisc.edu/training/research_symposium/past/2022/detailedAgenda_mobile.cfm` (indexed excerpt verified).
   - *Tone Madison* (investigative local journalism, Tier 3), "Workday and the excesses of higher-ed 'efficiency' consultants", published **April 28, 2025**: `https://tonemadison.com/articles/workday-and-the-excesses-of-higher-ed-efficiency-consultants/` (indexed excerpt verified; references incumbent **Oracle PeopleSoft** HR/payroll and a 2020 **Wisconsin Legislative Audit Bureau [LAB]** report noting $10.6M preplanning spend without prior Board approval; primary LAB report URL was not retrieved via `site:legis.wisconsin.gov`).

2. **Source quality tier**
   - **Tier 1** (official Board of Regents meeting books, meeting records, budget documents, and official Board news summaries across 2021–2025).
   - **Tier 3** (*Tone Madison* article) used solely to flag external scrutiny of the 2020 LAB pre-planning audit and stakeholder criticism (clearly labeled as secondary/critical commentary; core facts grounded in Tier 1 Board records).

3. **Industry and organizational context**
   - **Industry:** Public Higher Education.
   - **Organization:** University of Wisconsin System (rebranded *Universities of Wisconsin*), comprising **13 public universities** serving **>164,000 students**, with a **$6.564 billion USD** annual operating budget in FY2021–22 (UW System News, July 8, 2021; Feb 5, 2026).
   - **Legacy baseline:** Incumbent HR/payroll suite built on **Oracle PeopleSoft** plus fragmented campus-level finance, administrative, and research administration systems across the 13 institutions (UW–Madison SMPH intranet, *Tone Madison*, UW Board records).

4. **Decision date**
   - **October 8, 2020:** Full Board of Regents approved **Resolution 11507** authorizing ATP as a two-phase **$212 million USD** project (`Aug 5, 2025 Meeting Book`).
   - **July 8, 2021:** Board of Regents Business & Finance Committee approved the **10-year master service contract with Workday, Inc.** (`July 8, 2021 News Summary`).
   - **December 2021:** Implementation partner contract signed with **Huron Consulting Group** (`Aug 18, 2022 Meeting Book`).
   - **Go-live:** Revised from July 2024 to **July 2025** (simultaneous rollout across all 13 universities; `Oct 5, 2023 Record`; `Aug 5, 2025 Meeting Book`).

5. **Available alternatives**
   - **Two major cloud-based ERP software options** evaluated through the **National Association of State Procurement Officials (NASPO) ValuePoint** portfolio (Board summary does not name the second finalist; typically Oracle Cloud ERP vs. Workday in higher-ed NASPO cooperative portfolios — *inference, not confirmed in Board text*) (`July 8, 2021 News Summary`).
   - Retaining/upgrading incumbent **Oracle PeopleSoft** and fragmented campus-specific finance/HR/research systems (status quo).
   - **Staggered vs. simultaneous rollout:** UW initially contemplated UW–Madison going first followed by other campuses, then System President Tommy Thompson and UW–Madison Chancellor Rebecca Blank amended the timeline in mid-2021 to benefit all 13 campuses simultaneously (`July 8, 2021 News Summary`, `Feb 11, 2022 News Summary`).

6. **Actual decision**
   - Replaced incumbent **Oracle PeopleSoft** HR/payroll and disparate legacy campus finance/administrative systems with a single consolidated **Workday** cloud ERP platform (10-year master service agreement, later expanded with 3 additional HR modules: candidate engagement, messaging, and Cloud Connect for Learning), paired with **Huron Research Suite (RAMP)** for pre-award through post-award research administration (`July 8, 2021`; `July 6, 2023`; `RSP 2022`).
   - Engaged **Huron Consulting Group** as primary implementation partner, later supplemented by **Avaap USA** and **Strata Information Group** for staff augmentation (`Oct 5, 2023`; `July 6, 2023`).

7. **Identified decision authority**
   - **Board of Regents of the University of Wisconsin System** (full Board for Resolution 11507; Business & Finance Committee for contracts >$1M/$10M under Regent Policy Document 13-1; semi-annual oversight under RPD 25-4 Large/High-Risk IT Projects, reported to the Wisconsin Legislature's Joint Committee on Information Policy and Technology per s. 36.59(7), Wis. Stats.) (`July 8, 2021`, `Aug 5, 2025`).
   - **Executive sponsors:** UW System President (Tommy Thompson through 2022, then Jay Rothman) and UW–Madison Chancellor (Rebecca Blank, then Jennifer Mnookin).

8. **Documented decision criteria**
   - Addressing *"legacy process inefficiencies, risks, and gaps in functionality"* (`July 8, 2021`).
   - Standardizing administrative processes, organizing roles, and modernizing finance, HR, and research administration onto a single cloud-based platform across all 13 universities (`Aug 5, 2025`, `RSP 2022`).
   - Cooperative procurement eligibility via **NASPO ValuePoint** portfolio (`July 8, 2021`).
   - Accelerated/simultaneous systemwide value delivery rather than staggered campus deployment (`July 8, 2021`, `Feb 11, 2022`).

9. **Financial considerations**
   - **Total authorized ATP project budget (Oct 8, 2020, Res. 11507):** **$212 million USD** (`Aug 5, 2025 Meeting Book`).
   - **Workday 10-year master service contract (July 8, 2021):** **$59 million USD** total (`July 8, 2021 News Summary`).
   - **Workday amendment (July 6, 2023):** **+$2.3 million USD** (adding 3 HR modules — candidate engagement, messaging, Cloud Connect for Learning) (`July 6, 2023 News Summary`).
   - **Huron Consulting Group implementation contract (amended Oct 5, 2023):** Total not-to-exceed **$47,194,351.70 USD** (including **+$8,772,439 USD** / 50,349 additional billable hours due to July 2024 → July 2025 slip) (`Oct 5, 2023 Meeting Record`).
   - **Supplemental staff-augmentation contracts (July 6, 2023):** Up to **$5 million USD each** authorized for **Avaap USA** and **Strata Information Group** (no unbudgeted cost increase stated; funded within existing budget) (`July 6, 2023 News Summary`).
   - **Pre-planning spend cited in 2020 LAB audit (via *Tone Madison*):** At least **$10.6 million USD** spent on pre-planning and leasing office space for 150 individuals prior to Board approval.
   - **Cost allocation (via *Tone Madison* citing UW spokesperson Mark Pitsch):** UW–Madison **65%**, Universities of Wisconsin **35%**; only $3.5M from the state Master Lease Program, remainder from internal institutional funds.
   - **Baseline legacy IT annual spend (via *Tone Madison* citing LAB report):** $11.4–$21.1M/year (noted by LAB as consultant-supplied without underlying calculation documentation).
   - **FY2023–24 one-time ATP budget line (UW–Madison + BadgerNet combined):** $40.4M in general program operations balance drawdowns (`2023–24 Annual Budget Doc`).

10. **Switching and implementation costs**
    - **Schedule slip & rework:** Go-live slipped 12 months from July 2024 to **July 2025**, directly driving **+$8.77M** in extra Huron billable hours (`Oct 5, 2023`).
    - **Defect resolution effort:** As of Jan 24, 2025, **832 Critical/High defects** logged, with **783 (94%) resolved** and 49 remaining ahead of go-live (`Feb 2025 Item 10`).
    - **Staffing & backfill friction:** UW reported difficulty hiring internal project personnel and replaced capacity with higher-cost consulting/staff-augmentation vendors (Huron, Avaap, Strata), noting offsets from unfilled internal staff budgets (`Feb 9, 2023 Meeting Book`; `July 6, 2023`).
    - **Downstream reporting transition:** Academic/school financial reporting (e.g., ADW reports at UW–Madison SMPH) temporarily disrupted and routed via Box/Workday KB during post-go-live transition (`SMPH intranet`).

11. **Organizational incentives**
    - **Systemwide fiscal pressure:** 10 of 13 UW universities reported structural deficits in FY2024 budgets (`Oct 5, 2023 Meeting Record`), creating strong executive pressure to centralize back-office administration and reduce campus duplication.
    - **Consultant ecosystem alignment:** Huron had advised UW System since at least 2013 on regionalizing/centralizing HR and administration, and won both the implementation SI contract ($47.2M NTE) and the adjacent research-admin software deployment (`Huron Research Suite / RAMP`) (`Tone Madison`, `RSP 2022`).
    - **Leadership legacy:** System President Tommy Thompson explicitly framed ATP as pushing UW *"to be run like a modern institution"* and expanded scope to simultaneous systemwide rollout before retiring in 2022 (`July 8, 2021`, `Feb 11, 2022`).

12. **Risk and accountability**
    - **Pre-approval governance risk:** 2020 LAB report criticized UW System Administration for committing $10.6M+ in pre-planning without prior Board approval (cited via *Tone Madison*).
    - **Leadership turnover:** ATP Executive Director resigned in January 2023, requiring transition to Associate VP/CIO Steven Hopper (`Feb 9, 2023`, `Aug 5, 2025`).
    - **Structural oversight:** Tracked semi-annually on the Board's *Large/High-Risk IT Project Report* under RPD 25-4 (`Aug 5, 2025`).
    - **Workforce/union pushback & AI governance concerns:** Faculty/staff/unions raised austerity/layoff concerns and flagged Workday's federal AI-hiring discrimination lawsuit (UW stated it is *not* using Workday's AI hiring module) (*Tone Madison*).

13. **Stated reasons**
    - Eliminate legacy PeopleSoft and fragmented campus process inefficiencies, risks, and functionality gaps; standardize finance, HR, and research administration; enable modern cloud-based ERP across all 13 universities; and deliver benefits simultaneously to all campuses rather than sequentially (`July 8, 2021`, `Aug 5, 2025`).

14. **Independently supported explanations (Facts vs. Inference)**
    - **Verified facts:**
      - UW replaced Oracle PeopleSoft/fragmented legacy ERP via a competitive/cooperative NASPO ValuePoint review, choosing Workday ($59M base + $2.3M amendment) + Huron Research Suite/RAMP (`July 8, 2021`, `July 6, 2023`).
      - Shifting from staggered rollout (UW–Madison first) to simultaneous 13-campus go-live coincided with a 12-month slip (July 2024 → July 2025) and +$8.77M Huron change order plus two $5M staff-augmentation vehicle authorizations (`Oct 5, 2023`, `July 6, 2023`).
      - 10 of 13 UW campuses faced structural FY2024 deficits (`Oct 5, 2023`).
      - 832 Critical/High defects were logged prior to the July 2025 launch (`Feb 2025 Item 10`).
    - **Inference:** Consolidation across 13 semi-autonomous universities (with UW–Madison funding 65% of ATP costs) required heavy political standardization pressure from the System office and Board. Internal hiring bottlenecks under public-sector pay scales pushed UW to absorb scope/schedule volatility via external consulting hours rather than permanent staff.

15. **Alternative explanations**
    - Incumbent PeopleSoft support/modernization lifecycle risks (mainstream maintenance horizon and decades of custom UW modifications) may have forced an ERP replacement regardless of structural deficits.
    - Note that in parallel, UW *cancelled* a separate **Unified Identity and Collaboration** consolidation project in 2022 after pre-planning showed *"significantly more disruption and higher costs than anticipated"* (`Aug 18, 2022 Meeting Book`) — showing UW *did* apply cost-disruption discipline selectively on some IT consolidations while pressing ahead with ATP.

16. **Missing evidence**
    - Exact name and scoring of the **second NASPO ValuePoint ERP finalist** evaluated against Workday.
    - Primary PDF of the **2020 Wisconsin Legislative Audit Bureau (LAB)** report (cited via secondary *Tone Madison* reporting).
    - Post-July 2025 **realized ongoing TCO savings** vs. baseline legacy IT spend ($11.4M–$21.1M/yr consultant-supplied estimate lacking source documentation per LAB).
    - Complete final actual spend across *all* ATP phases (including internal reassigned staff excluded under RPD 25-4 footnote `[1]` — only backfill hires count as project cost!).

17. **Potentially transferable decision rule**
    - *Large multi-campus public organizations with fragmented legacy ERP/HR/finance systems consolidate onto a single cloud SaaS suite via cooperative procurement frameworks (e.g., NASPO) to bypass custom-bid delays and enforce cross-unit process standardization — accepting large upfront consulting-led SI contracts as the cost of unification.*

18. **Conditions under which that rule fails**
    - Fails to deliver expected ROI when (a) internal staff hiring constraints force escalating external SI/staff-augmentation billable hours; (b) **simultaneous "big-bang" rollout** across heterogeneous campuses triggers schedule slips and high defect volumes (832 critical/high defects pre-launch); or (c) baseline legacy cost figures are unverified consultant estimates, preventing honest post-hoc ROI auditing.

19. **Evidence strength and limitations**
    - **Strength:** **Strong.** Extensive Tier 1 primary Board of Regents records document the exact authorization date, budget ($212M), vendor contract ($59M + $2.3M Workday; $47.2M Huron NTE; $10M staff-aug ceilings), decision authority, governance policy, schedule slip, defect count, and July 2025 go-live.
    - **Limitations:** Primary LAB 2020 report PDF not directly retrieved (cited via *Tone Madison*). Reassigned GPR-funded internal staff labor is excluded from RPD 25-4 reported project budgets, understating true economic cost. Post-go-live audited ROI will not be observable until multi-year FY2026–FY2028 reporting completes.

---

### `DMI-C6-02` — Southwest Airlines Co.: Replacing Incumbent `Sabre` Domestic Reservations System & Consolidating onto `Amadeus Altéa PSS`

1. **Public source URL(s) and publication date**
   - Southwest Airlines Co., **SEC Form 10-K (FY ended December 31, 2014)**, filed **February 2015** (CIK `0000092380`): `https://www.sec.gov/Archives/edgar/data/92380/000009238015000027/luv-12312014x10k.htm` (live-verified via browse).
   - Southwest Airlines Co., **SEC Form 10-K (FY ended December 31, 2015)**, filed **February 2016**: `https://www.sec.gov/Archives/edgar/data/92380/000009238016000175/luv-12312015x10k.htm` (indexed excerpt verified).
   - Southwest Airlines Co., **SEC Form 10-K (FY ended December 31, 2017)**, filed **February 2018**: `https://www.sec.gov/Archives/edgar/data/92380/000009238018000031/luv-12312017x10k.htm` (indexed excerpt verified).
   - **Amadeus IT Group, S.A.** — Official CNMV Regulatory Filing (*First Half 2017 Results*), published **July 28, 2017** (confirming Southwest domestic migration to Altéa in May 2017): `https://www.cnmv.es/webservices/verdocumento/ver?e=kqUVszUtG203EgA/pWNY6afqoTZheLsWaW8eg8EG1exQSRh0dt1K2vXNhAR3mLSV` (indexed excerpt verified).
   - **European Commission Merger Decision `CELEX:32016M7802`** (Amadeus / Navitaire, 2016 — corroborates PSS market structure, segment shares: Amadeus 30–40%, Sabre 20–30%, Navitaire 10–20% excl. China/in-house): `https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016M7802` (indexed excerpt verified).
   - Southwest Airlines Co. & Amadeus IT Group **Joint Press Release**, *Southwest Airlines Completes Transition To Amadeus Altéa*, published **May 9, 2017**: `https://investors.southwest.com/news-events/press-releases/detail/604/southwest-airlines-completes-transition-to-amadeus-alta` (live-verified via browse; *bias flag:* joint vendor/buyer PR, used strictly to corroborate cutover scale and management's forward-looking `$500M` EBIT target).
   - Sabre Corporation reaction statement (May 5, 2014), archived in *World Airline News* (**May 2014**): `https://worldairlinenews.com/2014/05/page/18/` (indexed excerpt verified; discloses Southwest represented ~1% of Sabre 2013 revenue and ~3% of Adjusted EBITDA, contract through Dec 31, 2016).

2. **Source quality tier**
   - **Tier 1** (SEC Form 10-K filings for FY2014/FY2015/FY2017, Spanish CNMV regulatory filing for Amadeus, European Commission merger decision `M.7802`).
   - **Tier 3 / Tier 4** supplemental corroboration (May 2017 joint PR — **vendor-bias risk flagged** on optimistic "$500M incremental annual EBIT by 2020" projection; May 2014 Sabre statement via trade blog reporting incumbent revenue/EBITDA impact).

3. **Industry and organizational context**
   - **Industry:** Commercial Aviation / Major U.S. Passenger Airline.
   - **Organization:** Southwest Airlines Co. (NYSE: `LUV`), the largest domestic U.S. air carrier by originating passengers boarded. At December 31, 2014: **665 Boeing 737 aircraft**, **$18.6 billion USD** operating revenue (**$18.4B domestic**, **$226M foreign**), **$1.1 billion USD** net income (42nd consecutive profitable year), and completing integration of **AirTran Airways** (final flight Dec 28, 2014) (`FY2014 10-K`). At May 2017 cutover: **101 airports across 9 countries** (`May 9, 2017 PR`).
   - **Legacy baseline:** Domestic reservations operated on incumbent **Sabre** (contract compensation running through December 31, 2016), while Southwest separately launched **Amadeus Altéa** in **January/July 2014** to support its inaugural international flights (since legacy domestic systems lacked full international capabilities) (`FY2014 10-K`, Sabre statement).

4. **Decision date**
   - **May 2014** (reported May 5, 2014): Following launch of Amadeus Altéa for international flights (selling opened Jan 2014; flying launched July 1, 2014), Southwest announced selection of **Amadeus Altéa PSS** to replace Sabre for **domestic reservations** and consolidate onto a **single platform** (`FY2014 10-K`, Sabre statement).
   - **May 9, 2017:** Full cutover completed across domestic and international flights (3-year transition; Dec 6, 2016 marked an intermediate milestone before final May 2017 domestic migration) (`May 9, 2017 PR`, CNMV H1 2017 filing).

5. **Available alternatives**
   - **Retain and upgrade incumbent Sabre** (*SabreSonic CSS* — Sabre participated in the competitive bid process and cited its recent win with combined American Airlines/US Airways) (Sabre May 2014 statement).
   - Maintain a **dual-PSS split architecture** (Sabre for domestic + Amadeus Altéa for international), avoiding domestic migration risk.
   - Other global PSS vendors documented in EU Commission market analysis (`CELEX:32016M7802`): Navitaire *New Skies* (low-cost/hybrid focused; acquired by Amadeus in Jan 2016), SITA, TravelSky (China-focused), Radixx.

6. **Actual decision**
   - Ended the competitive bid process in May 2014, **terminated incumbent Sabre's domestic reservations contract** (transitioning off after Dec 31, 2016 compensation term), and **consolidated both domestic and international reservations onto a single platform: Amadeus Altéa Passenger Service System (PSS)** (`FY2014 10-K`, `FY2017 10-K`, Sabre statement).

7. **Identified decision authority**
   - **Southwest Airlines Co. executive leadership & Board** — publicly championed by **Gary Kelly** (Chairman & CEO), who called it *"the single largest technology initiative in our Company's history"* (`May 9, 2017 PR`, `FY2014 10-K`).

8. **Documented decision criteria**
   - **Single unified platform** across domestic and international operations (eliminating dual-system friction after launching international service in 2014) (`FY2014 10-K`, `May 9, 2017 PR`).
   - **Operational & revenue-management capabilities:** Schedule optimization (improved connection times), origin-and-destination (O&D) inventory management, ancillary service valuation/pricing governance, and automated rebooking during irregular operations (weather/disruptions) (`May 9, 2017 PR`).
   - **Proven international launch proof-point:** Explicit sequencing — *"After the successful launch of the Amadeus Altéa international reservation system, the Company announced in May 2014 that it selected Amadeus' Altéa..."* (`FY2014 10-K`).

9. **Financial considerations**
   - **Southwest's total Altéa implementation/capital cost:** `Not publicly disclosed` as a standalone audited line item in browsed 10-K excerpts (likely embedded within consolidated IT/capital expenditure disclosures).
   - **Projected financial benefit (management forward-looking estimate, May 2017):** Approximately **$500 million USD** in incremental annual EBIT by **2020** (`May 9, 2017 PR`).
   - **Incumbent vendor revenue impact (Sabre May 2014 statement):** Southwest's domestic reservations system represented **~1% of Sabre total 2013 revenue** and **~3% of Sabre Adjusted EBITDA** (showing unusually high margin concentration for the incumbent supplier!).
   - **Scale of Southwest business:** 2014 total operating revenues **$18.6 billion USD**; net income **$1.1 billion USD** (`FY2014 10-K`).
   - **Realized post-2017 incremental EBIT:** `Not publicly disclosed` / confounded by COVID-19 pandemic collapse in 2020 (the target realization year!).

10. **Switching and implementation costs**
    - **Duration & staffing:** **3-year migration** involving a joint team of **more than 1,500 people** from Southwest and Amadeus (`May 9, 2017 PR`).
    - **Bridge/parallel run obligation:** Continued compensating Sabre under contract through **December 31, 2016** while building and transitioning to Amadeus Altéa (Sabre statement, May 2014).
    - **Downstream distribution relationship:** Note that Southwest later *re-entered* Sabre's **GDS** (Global Distribution System, a separate corporate booking channel from PSS!) in **July 2021** (`FY2021 10-K`), illustrating multi-layer decoupling of vendor relationships.

11. **Organizational incentives**
    - **Post-AirTran expansion imperative:** Having acquired AirTran (closing 2011; final flight Dec 2014) to enter international markets and gain Atlanta hub/slots, Southwest needed international ticketing, currency, and O&D capabilities beyond its legacy point-to-point domestic setup (`FY2014 10-K`).
    - **Commercial upside vs. incumbent lock-in:** Sabre earned **~3% of its Adjusted EBITDA from just ~1% of revenue** on Southwest — signaling lucrative incumbent pricing power that may have sharpened Southwest's incentive to competitively bid and switch (`Sabre May 2014 statement`).
    - **De-risking via pilot-first sequencing:** Running international routes on Altéa first gave internal IT/ops executives real production confidence before committing the core $18.4B domestic business.

12. **Risk and accountability**
    - **Massive operational cutover risk:** Airline PSS migrations are historically high-risk "heart-transplant" events; Southwest avoided catastrophic day-of-cutover failure during the May 2017 transition across 101 airports.
    - **Target realization accountability:** Because the **$500M annual EBIT target was pegged to 2020**, the COVID-19 shock prevented clean post-hoc verification of whether the investment delivered projected steady-state EBIT.
    - **Residual IT risk distinction:** Southwest's major operational meltdowns in subsequent years (e.g., Dec 2022) stemmed primarily from *separate legacy crew-scheduling/ops systems* rather than Amadeus Altéa PSS (noted as context; **verify separately if cited in synthesis**).

13. **Stated reasons**
    - Following the successful January 2014 international launch on Altéa, Southwest consolidated domestic and international flights onto one common PSS to gain schedule optimization, O&D inventory control, ancillary pricing flexibility, automated disruption rebooking, and improved customer/revenue performance (`FY2014 10-K`, `May 9, 2017 PR`).

14. **Independently supported explanations (Facts vs. Inference)**
    - **Verified facts:**
      - Southwest ran a competitive bid for its future reservations system and replaced incumbent Sabre (notifying Sabre in May 2014; Sabre contract ran through Dec 31, 2016) (`Sabre May 2014 statement`).
      - Southwest first deployed Amadeus Altéa for international flights (selling Jan 2014, flying July 2014) *before* selecting it for domestic replacement in May 2014 (`FY2014 10-K`).
      - Southwest represented ~1% of Sabre revenue but ~3% of Sabre Adjusted EBITDA in 2013 (`Sabre May 2014 statement`).
      - Consolidation unified 101 airports/9 countries onto Altéa in May 2017 (`May 9, 2017 PR`, CNMV H1 2017).
      - Separate from PSS, Southwest *kept/expanded* commercial ties with Sabre in the GDS corporate booking channel in July 2021 (`FY2021 10-K`).
    - **Inference:** High incumbent margin extraction (~3× revenue share in Sabre's EBITDA) combined with the *beachhead effect* of Altéa's international launch shifted switching economics decisively in Amadeus's favor. Splitting the migration (international beachhead first, domestic consolidation second) lowered decision uncertainty without sacrificing competitive leverage during the domestic RFP.

15. **Alternative explanations**
    - **Strategic repositioning toward hybrid/network carrier features:** Rather than purely replacing Sabre on price, Southwest was transitioning from a simple point-to-point carrier to a larger connecting/international carrier requiring O&D inventory and ancillary retailing capabilities (later culminating in assigned seating and fare bundles in 2025–2026 per `FY2025 10-K`).
    - **Contract expiry window:** Having a defined Sabre contract term through Dec 31, 2016 created a natural renewal/exit window to run a competitive RFP.

16. **Missing evidence**
    - Exact **capex / license / migration contract dollar value** paid by Southwest to Amadeus and Sabre transition fees (not broken out in browsed 10-K excerpts).
    - Exact **RFP evaluation scores** comparing *SabreSonic CSS* vs. *Amadeus Altéa*.
    - Audited **realized EBIT contribution** of Altéa post-2017 (confounded by 2020 pandemic).

17. **Potentially transferable decision rule**
    - *When an organization must adopt a new vendor for a fast-growing adjacent capability (e.g., international operations) because the incumbent lacks it, deploying the challenger on the new perimeter first creates a live proof-point that de-risks subsequently replacing the incumbent and consolidating the core business onto the challenger's platform.*

18. **Conditions under which that rule fails**
    - Fails when (a) the perimeter deployment exposes incompatible architectural requirements for high-volume core traffic (unlike Southwest's successful international launch); (b) switching costs/parallel-run fees exceed the margin/capability gains of retiring a high-margin incumbent; or (c) executives assume replacing one core platform solves adjacent operational tech debt (e.g., crew scheduling).

19. **Evidence strength and limitations**
    - **Strength:** **Strong.** Confirmed independently by **three** distinct regulatory/filing jurisdictions: buyer SEC 10-Ks (`FY2014`, `FY2015`, `FY2017`), vendor CNMV filing (H1 2017), and EU Commission merger decision (`CELEX:32016M7802`), plus incumbent vendor statement (Sabre, May 2014).
    - **Limitations:** Exact transaction price and migration capex are confidential (`Not publicly disclosed`). The $500M annual EBIT target comes from a **joint Southwest/Amadeus press release** (forward-looking estimate, vendor-bias risk) and its 2020 realization window collided with COVID-19.

---

### `DMI-C6-03` — City of Munich (*Landeshauptstadt München*): Replacing `LiMux` (Ubuntu Linux / LibreOffice Desktop) with Microsoft `Windows 10` & Proprietary Office Pilot

1. **Public source URL(s) and publication date**
   - **European Commission — Interoperable Europe / Open Source Observatory (OSOR)**, *Munich's Long History with Open Source in Public Administration* (case study by Ola Adach based on desk research and interviews with Munich `it@M` Open Source Officers), published **January 31, 2024**, updated **February 6, 2024**: `https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/document/munichs-long-history-open-source-public-administration` (live-verified via browse).
   - **Free Software Foundation Europe (FSFE)**, *What happened in Munich*, published **March 1, 2017** (documents Feb 15, 2017 council vote & Feb 9 CSU-SPD joint motion; *bias flag: open-source advocacy organization*): `https://fsfe.org/news/2017/news-20170301-01.en.html` (indexed excerpt verified).
   - **Engadget**, *Munich ends its long-running love affair with Linux*, published **November 26, 2017** (reports €49.3M / $58.8M cost estimate, ~29,000 PCs, Office 2016 VM pilot, Mayor Dieter Reiter quotes): `https://www.engadget.com/2017-11-26-linux-pioneer-munich-switches-to-windows.html` (live-verified via browse).
   - **Phoronix**, *Munich Switching Back To Windows After ~14 Years With Linux*, published **November 24, 2017** (corroborates €49.3M figure & council vote week of Nov 2017): `https://www.phoronix.com/news/Munich-Back-To-Windows` (live-verified via browse).
   - **RatsInformationSystem München (RIS München)** — City council documentation reference (`https://risi.muenchen.de/risi/dokument/v/9129932`, June 3, 2025, indexed snippet confirming council plenary decision on LiMux; `https://risi.muenchen.de/risi/sitzungsvorlage/detail/8013996`, Nov 15, 2023 OS financing strategy cited in OSOR).
   - **ZDNet** (referenced in search index, browse blocked): `https://www.zdnet.com/article/linux-champion-munich-will-switch-to-windows-10-in-e50m-rollout/ [HTTP 404 on 2026-12-30 automated audit — secondary link only; corroborated by Tier 2 EU OSOR/RIS München]` (Nov 24, 2017; indexed snippet mentions €50m rounded rollout & Accenture report).

2. **Source quality tier**
   - **Tier 2** for institutional facts & longitudinal context (European Commission OSOR retrospective with primary `it@M` interviews and council references; RIS München).
   - **Tier 3** for Nov 2017 budget figures (€49.3M) and specific Mayor quotes (Engadget, Phoronix, ZDNet — corroborating one another).
   - **Bias note:** FSFE is an explicit open-source advocacy body; HP/Microsoft's 2013 competing study (€60.6M LiMux cost claim) had clear vendor bias; the **2016 Accenture report** commissioned by the city was **prepared in camera / unpublished** and critics noted Accenture's major Microsoft partnership (*Microsoft 2016 Alliance Partner of the Year*). Note: This case intentionally balances vendor/political bias symmetrically.

3. **Industry and organizational context**
   - **Industry:** Municipal Government / Public Administration (EU).
   - **Organization:** City of Munich (*Landeshauptstadt München*), Germany; urban population **>2.2 million**, serviced by internal IT department **`it@M`** (~1,240 developers/IT staff) managing roughly **29,000 municipal PCs** by 2017 (expanded from ~15,000 workstations at the 2003–2004 Linux decision) (`EU OSOR 2024`, `Engadget Nov 2017`).
   - **Incumbent baseline:** **`LiMux`**, Munich's custom Ubuntu-based (originally Debian-based) Linux desktop distribution paired with OpenOffice.org → LibreOffice (plus custom `WollMux` template/form system), deployed starting 2006; **12,600 desktops migrated by 2012** and **>14,800 desktops by Dec 2013** — though a minority of Windows PCs always remained for legally/technically Windows-only apps (e.g., Bundesdruckerei e-passport/encryption procedures) (`EU OSOR 2024`).

4. **Decision date**
   - **February 15, 2017:** Munich City Council plenary voted (following Feb 9, 2017 CSU–SPD joint motion) to develop a concept for a uniform city-wide **Windows basic client** (`EU OSOR 2024`, `FSFE Mar 2017`).
   - **November 2017** (week of Nov 20–24, 2017): Munich City Council grand coalition (SPD/CSU) approved the **€49.3 million EUR** rollout plan to transition ~29,000 PCs to **Windows 10** by 2020 (actual completion stretched into 2022–2023) (`Engadget`, `Phoronix`, `German Wikipedia` cited in search).
   - **Post-decision reversal nuance (2020–2024):** Newly elected **Green–SPD coalition (May 2020)** reversed the proprietary *default* for *future* software (*"as much open source as possible, and where that is not possible, good commercial products"*), established an **Open Source Hub (Oct 2020)** and **OSPO (2024)** — **without** imposing a third desktop OS overhaul back to LiMux (`EU OSOR 2024`, `RIS München`).

5. **Available alternatives**
   - **Retain and modernize `LiMux` / standard Ubuntu desktop** + LibreOffice + web-based apps (keeping a minimal virtualized/isolated Windows minority for legacy apps) — advocated by `it@M` head Karl-Heinz Schneider, FSFE, KDE, The Document Foundation, and Open Source Business Alliance (`EU OSOR 2024`, `FSFE`).
   - **Replace `LiMux` with a unified proprietary `Microsoft Windows 10` basic client** (plus Office 2016 VM pilot) across ~29,000 PCs (`Engadget Nov 2017`, `EU OSOR 2024`).
   - Hybrid/web-first transition (later partially adopted post-2020 under CDO Dr. Laura Dornheim, moving toward web apps like Camunda-based DigiWF and Keycloak-based BayernID rather than desktop Linux!).

6. **Actual decision**
   - Replaced Munich's custom open-source **`LiMux`** desktop stack with a unified **Microsoft `Windows 10`** commercial basic client (plus pilot of **Office 2016** in VMs), consolidating a split Windows+Linux fleet onto one proprietary OS vendor (`EU OSOR 2024`, `Engadget Nov 2017`, `Phoronix Nov 2017`).

7. **Identified decision authority**
   - **Munich City Council (*Stadtrat*)** — plenary majority governed by the **SPD–CSU grand coalition**, led politically by **Lord Mayor Dieter Reiter (SPD)** and **Deputy Mayor Josef Schmid (CSU)** (`EU OSOR 2024`, `Engadget Nov 2017`).

8. **Documented decision criteria**
   - **Eliminating dual-OS complexity:** Mayor Reiter stated *"Having two operating systems is completely uneconomic"* (`Engadget Nov 2017`).
   - **External interoperability & document compatibility:** Compatibility friction exchanging Microsoft Word/Excel files and macros with external agencies and lack of seamless Outlook/mobile groupware support (`EU OSOR 2024`).
   - **User satisfaction & "market-standard" commercial software:** Joint CSU–SPD motion pushed for *"commercially available"* / market-standard products to resolve alleged employee dissatisfaction (`EU OSOR 2024`, `Engadget`).
   - **Organizational IT uniformity:** Unifying client-side IT architecture across fragmented municipal departments (`EU OSOR 2024`).

9. **Financial considerations**
   - **Original 2003 business case estimate (before LiMux):** Proprietary Windows XP upgrade estimated at **€34.2 million EUR** vs. Linux/OpenOffice at **€31.3 million EUR** (projected ~€3M savings) (`EU OSOR 2024`).
   - **Disputed LiMux cumulative savings (2004–2013):** City council reported **€11 million–€11.7 million EUR saved** (on ~€23M total cost per council estimates); competing **Jan 2013 HP/Microsoft-commissioned study** claimed LiMux cost **€60.6 million EUR** vs. €17M Windows XP upgrade (*disputed by city spokesperson Stefan Hauf for inflated baselines and ignoring gradual hardware refresh*) (`EU OSOR 2024`).
   - **Approved Windows 10 replacement/rollout budget (Nov 2017):** **€49.3 million EUR (~$58.8 million USD)** (rounded to `€50m` in ZDNet headline) for ~29,000 PCs (`Engadget Nov 2017`, `Phoronix Nov 2017`).
   - **Ongoing Microsoft license fees post-2017 & actual final spend (2017–2023):** `Not publicly disclosed` in browsed primary documents.
   - **Subsequent 2024 OSPO allocation (context):** €200,000 EUR allocated for short-term OSPO staffing (Wikipedia search snippet; not independently verified in browsed primary page).

10. **Switching and implementation costs**
    - **Direct migration budget:** **€49.3 million EUR** covering transition of ~29,000 PCs (`Engadget Nov 2017`).
    - **Multi-year timeline overrun:** Originally targeted for **2020** completion; actual rollout dragged through **2022–2023** (with LibreOffice removal trailing into end-2023 per German records cited in search).
    - **Sunk investment loss:** Abandoned 10+ years of custom Ubuntu/LiMux packaging investment — only `WollMux` (renamed LibreOffice Template System, `LOTS`) remained in wide external/open-source circulation (`EU OSOR 2024`).

11. **Organizational incentives**
    - **Political/electoral positioning:** LiMux became an election issue in 2014; newly elected Mayor Dieter Reiter (SPD) and Deputy Mayor Josef Schmid (CSU) had publicly criticized LiMux before taking office (`EU OSOR 2024`).
    - **Municipal tax/economic-development optics:** Microsoft announced in November 2013 (relocated **2016**) moving its **German headquarters** from Unterschleißheim into Munich proper (paying municipal trade tax *Gewerbesteuer*); Reiter had been head of economic affairs during that decision — **note:** Reiter publicly denied any link between Microsoft's HQ move and the Windows decision (`EU OSOR 2024`, German press cited in search).
    - **User-level familiarity:** Employees used proprietary Microsoft software at home and encountered friction switching to LibreOffice/Linux at work (`EU OSOR 2024`).

12. **Risk and accountability**
    - **Vendor lock-in reversal:** Re-introducing Windows 10 surrendered the vendor-independence / digital-sovereignty objective that motivated LiMux in 2003 (`Engadget`, `EU OSOR 2024`).
    - **Transparency & auditability criticism:** The pivotal 2016 Accenture study diagnosing IT issues remained **unpublished** (leaked/reported by *Süddeutsche Zeitung*), limiting public scrutiny of whether switching OS resolved the underlying organizational defects (`EU OSOR 2024`).
    - **Flip-flop governance risk:** Three years later (May 2020), a new governing coalition pivoted back toward open source for *new* projects, demonstrating electoral-cycle churn in public IT architecture (`EU OSOR 2024`).

13. **Stated reasons**
    - City leadership cited (1) the high cost and complexity of maintaining a dual OS fleet (Linux + residual Windows PCs for mandatory closed apps), (2) user complaints about performance and missing Linux software/mobile Outlook integration, and (3) external interoperability friction with Microsoft Office formats (`EU OSOR 2024`, `Engadget Nov 2017`).

14. **Independently supported explanations (Facts vs. Inference)**
    - **Verified facts:**
      - Munich never achieved 100% Linux migration; mandatory Windows-only apps (e.g., federal e-passport/encryption procedures) forced a permanent dual-OS environment (`EU OSOR 2024`).
      - Munich built a *custom* Ubuntu/Debian distribution (`LiMux`) rather than deploying a standard distribution (`EU OSOR 2024`).
      - The **2016 Accenture study** attributed Munich's IT quality issues **primarily to organizational shortcomings at `it@M`**, fragmented OS versions, and zero-residual-value hardware — **not** Linux kernel failure (`EU OSOR 2024`, `FSFE`).
      - `it@M` chief Karl-Heinz Schneider publicly stated complaint volumes did not exceed normal levels for an organization of Munich's size (`EU OSOR 2024`).
      - After returning to Windows 10, Munich's CDO (from 2022) explicitly shifted strategy from OS desktop replacement to **OS-neutral web applications** (`DigiWF`, `BayernID`, `ZMS`) (`EU OSOR 2024`).
    - **Inference:** Technical friction in Munich was **real at the margin** (mandatory Windows apps, custom distro maintenance, Excel macro/Outlook incompatibilities), but the *decision to replace the entire desktop OS at €49.3M* rather than fix `it@M` governance and standardize web apps was heavily amplified by **political leadership turnover** and an **incomplete 100% migration** that gave Windows-standardization advocates an unassailable "dual-OS is uneconomic" argument.

15. **Alternative explanations**
    - **Microsoft HQ relocation / lobbying hypothesis:** Critics and investigative journalists alleged political goodwill toward Microsoft Germany's 2016 HQ move to Munich influenced Mayor Reiter; Reiter explicitly denied this. Public evidence shows *timing correlation*, **not** proof of quid pro quo.
    - **Consultant conflict-of-interest hypothesis:** Accenture's status as a major Microsoft partner (cited by critics) may have skewed its organizational/strategic recommendations toward Windows standardization; unverifiable without the full unpublished report.

16. **Missing evidence**
    - Full public text of the **2016 Accenture IT evaluation report** (prepared in camera; only summarized via press reporting and OSOR).
    - **Exact audited final cost** of the 2017–2023 Windows 10 migration (including actual Microsoft Enterprise Agreement license fees paid vs. €49.3M budget estimate).
    - Objective city-wide **employee survey raw data** comparing satisfaction before vs. after Windows 10 migration.

17. **Potentially transferable decision rule**
    - *Partial migrations that leave mandatory legacy dependencies on the incumbent platform create a permanent "dual-stack tax" — creating both real maintenance cost and political vulnerability that eventually pulls the organization back toward consolidating on the incumbent ecosystem.*

18. **Conditions under which that rule fails**
    - Fails to justify reverting when (a) the organization decouples workloads into browser/web-based, OS-neutral applications (avoiding OS lock-in altogether — Munich's own post-2020 lesson!); (b) the core root cause of dissatisfaction is **IT governance/hardware obsolescence** rather than the software vendor itself; or (c) vendor-sovereignty/security mandates outweigh short-term dual-stack friction (note Germany's Federal Interior Ministry 2019 report and Schleswig-Holstein's 2024 open-source move).

19. **Evidence strength and limitations**
    - **Strength:** **Moderate.** The 2017 decision, dual-OS operational reality, €49.3M rollout budget, 2003–2013 savings dispute, and 2020–2024 post-decision reversal are well-corroborated by the **European Commission OSOR retrospective** (Tier 2, based on `it@M` interviews) plus multiple independent 2017 news reports.
    - **Limitations:** Unlike SEC 10-Ks or NAO/GAO audits, the pivotal **2016 Accenture report** and **exact Microsoft contract pricing** are not publicly released, and post-2017 migration actuals vs. €49.3M estimate lack a published independent audit.

---

#### Excluded Candidate Cases (Investigated & Rejected)

### Excluded 1 — Lidl (`Schwarz Group`): Cancellation of `eLWIS` (`SAP for Retail`, 2011–2018)
- **Category considered:** Category 5 (Failed internal development followed by purchasing).
- **Industry / Geography:** Grocery Retail / Germany (private company).
- **Sources checked:**
  - *Consultancy.uk*, "Lidl cancels SAP introduction having sunk €500 million into it" (August 13, 2018): `https://www.consultancy.uk/news/18243/lidl-cancels-sap-introduction-having-sunk-500-million-into-it` (live-verified via browse — truncated at top).
  - *Logic-Hive* / *Panorama Consulting* / *BestPractice.Club* secondary summaries indexed via search.
- **Exact reason for exclusion (2 fatal disqualifiers):**
  1. **Inverted direction:** Lidl attempted to replace its *in-house* legacy merchandise system (`Wawi`) with a heavily customized commercial vendor platform (`SAP for Retail`, *eLWIS*). After 7 years of failure (inventory priced at purchase price vs. SAP standard retail price), Lidl **cancelled SAP and reverted back to its in-house legacy system (`Wawi`)** — the *exact opposite* of Category 5 (*failed internal dev → purchasing commercial software*).
  2. **Unconfirmed private-company financials:** Neither Lidl (privately held Schwarz Group) nor SAP ever confirmed the widely quoted **€500 million** cost figure; it originates from secondary German press (*Handelsblatt*) estimates with no SEC filing, statutory audit, or official procurement disclosure.

### Excluded 2 — U.S. Air Force: `Expeditionary Combat Support System` (`ECSS`, 2004–2012)
- **Category considered:** Category 5 (Failed internal development followed by purchasing).
- **Industry / Geography:** Defense / Public Sector (United States).
- **Sources checked:**
  - Centre for Public Impact, *The US Air Force's Expeditionary Combat Support System (ECSS)* (June 6, 2017): `https://centreforpublicimpact.org/public-impact-fundamentals/the-us-air-forces-expeditionary-combat-support-system-ecss/` (indexed excerpt verified; references July 7, 2014 U.S. Senate Permanent Subcommittee on Investigations staff report and Oct 2010 GAO report).
  - *Quartz*, "Government IT failures: 10 federal and state breakdowns" (Nov 17, 2026): `https://qz.com/government-it-failures-federal-state` (indexed excerpt verified).
- **Exact reason for exclusion (2 disqualifiers):**
  1. **Not purely internal development:** ECSS was an outsourced commercial ERP/integrator program implemented by **two private systems integrators** overseen by Air Force personnel (estimated $1.0B–$1.1B spent, zero usable capability fielded).
  2. **No subsequent COTS replacement purchase:** When the Secretary of Defense cancelled ECSS in 2012, the Air Force did *not* purchase a commercial off-the-shelf replacement — Air Force personnel **reverted to legacy logistics systems** (though separate financial ERP efforts like DEAMS continued independently).

### Excluded 3 — Oregon Health Authority / Cover Oregon (`Oracle`, 2011–2014)
- **Category considered:** Category 5 (Failed internal development followed by purchasing).
- **Industry / Geography:** State Government / Health Insurance Exchange (United States, Oregon).
- **Sources checked:**
  - U.S. House Oversight Committee archive, *Cover Oregon Report Supporting Documents* (March 31, 2014): `https://oversight.house.gov/wp-content/uploads/2016/05/Cover-Oregon-Report-Supporting-Documents-1.pdf` (indexed PDF excerpt verified; cites $226M Level 2 funding, ~$90M IT portion, Siebel/Oracle multi-instance stack).
  - *Quartz*, "Government IT failures: 10 federal and state breakdowns" (Nov 17, 2026): `https://qz.com/government-it-failures-federal-state` (indexed excerpt verified).
- **Exact reason for exclusion (2 disqualifiers):**
  1. **Contractor-led vendor build, not internal dev:** **Oracle Corporation** was the primary contractor deploying its Oracle/Siebel suite (resulting in subsequent litigation between Oregon and Oracle).
  2. **No commercial purchase followed:** Oregon abandoned Cover Oregon in 2014 and migrated residents to **`HealthCare.gov`**, the *federal government-operated marketplace* — an intergovernmental platform transfer rather than a commercial off-the-shelf vendor purchase.

---

*File created by `dmi-ws-c` on 2026-12-30. No repository files under `research/dmi01/` were touched and no repo scripts were executed.*


---

### Module D — Categories 7 & 8 (`DMI-C7-01`–`02`, `DMI-C8-01`–`02` + `3` Excluded)

#### DMI-01 Public Research — Workstream D (Categories 7 & 8)

**Worker:** `dmi-ws-d`  
**Scope:** Independent public evidence collection for Category 7 (AI-driven product substitution) and Category 8 (Rejection despite demonstrated economic value), plus excluded candidate cases.  
**Collection Date:** December 30, 2026  
**Repository Constraint:** Standalone scratch output only; no repo files modified and no repo scripts executed.

#### Summary Table

| Case ID | Category | Organization | Industry / Region | Decision Date | Source Tier | Evidence Strength |
|---|---|---|---|---|---|---|
| `DMI-C7-01` | Cat 7 — AI-driven product/service substitution | Klarna Group plc (`NYSE: KLAR`) | Fintech / Consumer Payments & Digital Banking (Sweden / UK / Global) | Feb 2024 launch; Sep 2024 SaaS remarks; May 2025 hybrid pilot; FY2025 20-F (Feb 2026) | `Tier 1` (SEC Form F-1, Form 20-F) + `Tier 2` (press release) + `Tier 4` (journalism) | **Strong** (for AI support substitution & audited cost line; **Limited** on Salesforce/Workday exit) |
| `DMI-C7-02` | Cat 7 — AI-driven product/service substitution | Duolingo, Inc. (`NASDAQ: DUOL`) | Education Technology / Consumer Language Learning (Pittsburgh, USA) | Apr 2025 ("AI-first" memo & 148 courses); Apr 2026 (review-metric reversal) | `Tier 1` (SEC Form 10-K, Q1 2026 Shareholder Letter) + `Tier 2` (IR release) + `Tier 4` (journalism) | **Moderate–Strong** (strong output & policy record; missing contractor-spend / savings figures) |
| `DMI-C8-01` | Cat 8 — Rejection despite demonstrated/claimed economic value | United States Maritime Alliance (`USMX`) & Atlantic/Gulf Container Terminals (with ILA) | Maritime Logistics & Port Infrastructure (USA — East & Gulf Coasts) | Oct 2024 strike; Jan 9, 2025 tentative pact; Feb 25, 2025 ratification; Mar 11, 2025 signing | `Tier 1` (U.S. `GAO-24-106498`) + `Tier 2` (`2024 USMX Annual Report`, union releases) + `Tier 4` (trade press) | **Moderate–Strong** (ironclad contract ban documented; economic ROI evidence for full automation is *mixed* per GAO) |
| `DMI-C8-02` | Cat 8 — Rejection despite demonstrated economic value | New York State / Metropolitan Transportation Authority (`MTA`) — Congestion Relief Zone Tolling | Public Sector / Urban Transit Infrastructure (New York, USA) | Jun 5, 2024 (indefinite pause); Nov 14–18, 2024 (revival at \$9); Jan 5, 2025 (launch) | `Tier 1` (`governor.ny.gov` official transcripts, `mta.info` Board records, `osc.ny.gov` Comptroller release) + `Tier 4` (local reporting) | **Strong** (exact pause, sunk cost, fiscal gap, and post-launch realized metrics verified from official records) |

**Excluded Candidates Documented:** 3 (`EX-D-01` IBM AskHR, `EX-D-02` Dukaan Lina chatbot, `EX-D-03` Retail self-checkout rollbacks).  
**Industry Diversity:** Fintech/Digital Banking, EdTech/Consumer Apps, Maritime Logistics/Ports, Public Sector/Urban Transit (excluded cases add Enterprise Software, SMB E-commerce, and Grocery/Retail).

**URL Verification Legend:**
- `[HTTP 200 curl]` — Verified live HTTP 200 via direct `curl`/Python download; exact text extracted and parsed.
- `[LIVE browse]` — Full page text fetched and verified live via `google:browse` (note: some `.gov` sites return WAF HTTP 403 to raw `curl` while rendering fully via browser).
- `[Search-snippet only]` — URL confirmed via `google_search`, but direct fetch blocked by paywall/bot filter; **never used as sole primary support**.

---

#### Category 7 — AI-Driven Product Substitution

### `DMI-C7-01`: Klarna Group plc — OpenAI Customer Service Assistant Substitution (and Clarified Salesforce/Workday Claims)

1. **Public source URL(s) and publication date**
   - Klarna Group plc, **Form 20-F (FY2025 Annual Report)**, signed February 26, 2026: https://www.sec.gov/Archives/edgar/data/2003292/000200329226000007/klar-20251231.htm `[HTTP 200 curl; exact text parsed]`
   - Klarna Group plc, **Form F-1 Registration Statement**, filed March 14, 2025: https://www.sec.gov/Archives/edgar/data/2003292/000162828025012824/klarnagroupplcf-1.htm `[HTTP 200 curl; exact text parsed]`
   - Klarna Press Release, *"Klarna AI assistant handles two-thirds of customer service chats in its first month"*, February 27, 2024: https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/ `[LIVE browse]`
   - Klarna Investor Relations, *"Klarna files registration statement for proposed Initial Public Offering"*, March 14, 2025: https://investors.klarna.com/News--Events/news/news-details/2025/Klarna-files-registration-statement-for-proposed-Initial-Public-Offering-2025-_9PW5qm-4Z/default.aspx `[LIVE browse]`
   - CX Dive (Kristen Doerer), *"Klarna changes its AI tune and again recruits humans for customer service"*, May 9, 2025 (corroborating May 8, 2025 Bloomberg interview with CEO Sebastian Siemiatkowski and Klarna spokesperson Clare Nordstrom): https://www.customerexperiencedive.com/news/klarna-reinvests-human-talent-customer-service-AI-chatbot/747586/ `[LIVE browse]`
   - Secondary synthesis cross-checking SEC comment-letter trajectory (note: *not* used as sole source): Kok (2026), *"Klarna's AI Assistant: The 700-Agent Claim and What It Measured"*, Oct 16, 2026: https://www.researchgate.net/publication/415898375_Klarna%27s_AI_Assistant_The_700-Agent_Claim_and_What_It_Measured `[Search-snippet only]`
   - Secondary reporting on Salesforce/Workday clarification (TechCrunch March 4, 2025 & CX Today Dec 11, 2024 cited via): Opentech, Dec 7, 2026: https://opentech.ee/blog/what-companies-replaced-with-own-software/ `[Search-snippet only]`; Salesforce Ben, Sep 27, 2024: https://www.salesforceben.com/klarna-salesforce-workday-partnership-called-off-amidst-major-gen-ai-overhaul/ `[Search-snippet only]`

2. **Source quality tier**
   - **`Tier 1` (Official regulatory filings: SEC Form F-1 & Form 20-F)** for headcount, audited income-statement expenses, and management's securities-law disclosures of AI assistant chat share/savings/dual-track policy.
   - **`Tier 2` (Corporate press release)** for February 2024 launch announcement (carries **vendor/IPO-positioning bias**; co-quoted OpenAI COO Brad Lightcap).
   - **`Tier 4` (Reputable trade journalism)** for May 2025 Bloomberg interview quotes, freelance human agent pilot details, and Salesforce/Workday clarification.
   - *Bias risk:* Pre-IPO marketing incentives in 2024–2025 (listed NYSE: `KLAR` in Sep 2025). Notably, **estimated AI dollar savings (\$39M / \$59M) and CSAT parity come solely from Klarna's internal methodology** (counterfactual chat/call reductions), not independent audit.

3. **Industry and organizational context**
   - Global fintech / buy-now-pay-later (`BNPL`) payments network and digital bank (headquartered in Stockholm, Sweden; Klarna Group plc incorporated in the UK).
   - Scale per FY2025 Form 20-F and March 2025 IR release: **\$3,509 million** total revenue in FY2025 (up 25% YoY from \$2,811M in 2024 and \$2,276M in 2023); ~93 million active consumers and >675,000 merchants in 26 countries as of Dec 31, 2024 (\$105B GMV in 2024). Internal FTE headcount: **5,527** (Dec 2022, F-1) → **4,352** (Dec 2023) → **3,422** (Dec 2024) → **2,831** (Dec 2025, 20-F).

4. **Decision date**
   - **February 2024** (global launch of OpenAI-powered AI customer service assistant; press release Feb 27, 2024).
   - **September 2024** (public executive statements on shutting down Salesforce/Workday — exact internal contract-termination dates `UNKNOWN` and **not disclosed in Form F-1 or Form 20-F**).
   - **May 8, 2025** (public pivot to "dual-track" hybrid pilot recruiting flexible remote human customer service agents).

5. **Available alternatives**
   - Continuing to rely primarily on outsourced BPO customer-service agents and internal support staff for chat and phone inquiries.
   - Full AI-first automation with minimal human escalation path (the aggressive cost-led trajectory pursued in 2024).
   - Hybrid **"dual-track"** model combining OpenAI-powered automation for routine queries with human support agents (internal/freelance/outsourced) available on demand.
   - For enterprise SaaS (CRM/HR): retaining Salesforce and Workday vs building a unified internal data stack (reportedly Neo4j + Cursor-built UIs) alongside replacement SaaS tools (reportedly Deel for HR).

6. **Actual decision**
   - **Realized AI substitution (customer service):** Deployed an OpenAI-powered AI assistant globally in Feb 2024 inside the Klarna app across 23 markets and >35 languages. By FY2025 it handled **80% of customer service chats** (31M cumulative conversations since launch). Combined with a hiring freeze and attrition, FTEs dropped 49% from 5,527 (end-2022) to 2,831 (end-2025).
   - **Partial course correction / hybrid shift (May 2025):** Rather than removing the AI assistant, Klarna retained and scaled it *while* launching a pilot to recruit remote, flexible human agents ("Uber-type" setup) aimed at replacing some outsourced BPO labor and guaranteeing customers the option to reach a human. Its FY2025 Form 20-F explicitly codifies this as a **"dual-track approach"**.
   - **Stated intent vs. realized SaaS substitution (Salesforce / Workday):** **Zero mentions** of `Salesforce`, `Workday`, or `Deel` appear in either Klarna's March 2025 Form F-1 or February 2026 Form 20-F. Secondary reporting quoting CEO Sebastian Siemiatkowski (March 2025 TechCrunch) clarifies Klarna *did not* replace Salesforce/Workday purely with an LLM; it built an internal data/interface layer (Neo4j + Cursor) and adopted **other SaaS** (reportedly Deel for HR) for specific system-of-record needs.

7. **Identified decision authority**
   - Executive leadership led by Co-founder & CEO **Sebastian Siemiatkowski** (signed FY2025 Form 20-F alongside CFO **Niclas Neglén**), operating under Board oversight as a UK plc / Swedish regulated banking group.

8. **Documented decision criteria**
   - **Primary 2024 criteria:** Cost efficiency and unit-cost reduction in customer service, resolution speed (2 minutes vs 11–12 minutes human average), 24/7 multilingual coverage (>35 languages), errand resolution accuracy (25% reduction in repeat inquiries), and pre-IPO operating leverage.
   - **Added 2025 criteria:** Brand trust, customer empathy on complex/sensitive disputes, guaranteeing human availability ("there will always be a human if you want"), and replacing lower-quality outsourced interactions with higher-caliber flexible human talent.

9. **Financial considerations** *(documented figures ONLY, USD)*
   - **Company-claimed AI savings (counterfactual estimate, NOT independently audited):**
     - Feb 27, 2024 launch press release: *projected* **\$40 million USD** profit improvement in 2024.
     - Form F-1 (Mar 14, 2025): **"over 800 full-time agents"** equivalent; **~\$39 million** cost savings in 2024.
     - Form 20-F (FY2025, signed Feb 26, 2026): **80%** of customer service chats in FY2025; **"over 850 full-time agents"** equivalent; **"approximately \$59 million in cost savings"** in 2025 (note: the same 20-F also retains **"over 700 full-time agents"** / **\$39M** in a 2024-rebased passage).
   - **Audited income-statement line — `Customer service and operations` (Form 20-F):**
     - FY2023 (pre-launch): **\$240 million**
     - FY2024 (launch year): **\$203 million** (−\$37M / −15.4% YoY)
     - FY2025 (80% AI chat share): **\$207 million** (+\$4M / **+2% YoY**, even as total revenue grew +25% from \$2,811M to \$3,509M, cutting the ratio from 10.5% of revenue in 2023 → 7.2% in 2024 → 5.9% in 2025).
   - **Salesforce/Workday savings & OpenAI/compute contract costs:** `Not publicly disclosed` in Form F-1 or Form 20-F.

10. **Switching and implementation costs**
    - OpenAI API / partnership fees, internal engineering integration into Klarna app & core data layer, compliance/outsourcing governance, and subsequent May 2025 recruiting/onboarding costs for the flexible human-agent pilot. **Specific dollar figures:** `Not publicly disclosed`.
    - Regulatory context: Klarna's 20-F risk factors note that third-party service/outsourcing arrangements remain subject to European financial-services outsourcing rules (potential sanctions/reputational damage for noncompliance).

11. **Organizational incentives**
    - Strong pre-IPO equity-narrative incentive (2024–2025 roadshow toward Sep 2025 NYSE listing) to demonstrate extreme AI-driven operating leverage, revenue-per-employee expansion, and margin recovery.
    - Executive CEO public positioning as an AI pioneer ("AI-first").
    - Operational pressure on support cost-to-serve vs. brand/retention risk when high-stakes financial disputes fail to escalate smoothly.

12. **Risk and accountability**
    - **Service quality & brand trust risk:** Complex/emotional payment disputes concentrated into remaining human queues; CEO publicly acknowledged in May 2025 that cost became *"a too predominant evaluation factor"*.
    - **Regulatory & securities-disclosure scrutiny:** Form 20-F and F-1 convert marketing headlines ("700 agents") into audited/securities-law statements, shifting the estimate (`700` → `over 800` → `over 700` rebased → `over 850` for 2025).
    - **Data/compliance risk:** Regulated banking/BNPL entity operating across EU/UK/US markets.

13. **Stated reasons**
    - **2024 launch (Feb 27, 2024 PR):** *"superior experiences for our customers at better prices, more interesting challenges for our employees, and better returns for our investors."*
    - **2025 hybrid shift (May 2025 Bloomberg / CX Dive):** *"As cost unfortunately seems to have been a too predominant evaluation factor when organizing this, what you end up having is lower quality."* / *"AI gives us speed. Talent gives us empathy."*
    - **FY2025 Form 20-F:** Offering all customers the option to talk to a human *"because certain consumers may nevertheless prefer to interact with human representatives. This reflects our dual-track approach..."*

14. **Independently supported explanations** *(facts vs. inference strictly separated)*
    - **Documented facts:**
      - Audited `Customer service and operations` expense fell from \$240M (2023) to \$203M (2024), then **rose 2% to \$207M in 2025**, even while revenue grew 25% and AI chat share rose to 80%.
      - Internal FTEs fell continuously from 5,527 (Dec 2022) to 2,831 (Dec 2025); Klarna **did not** reverse its overall headcount freeze into mass FTE rehiring in 2025.
      - The "850 full-time agents" / "\$59M" figures measure **estimated counterfactual reductions in chat/phone volume**, not audited headcount terminations of internal staff.
      - Neither Form F-1 nor Form 20-F records Salesforce or Workday termination as a material transaction.
    - **Inference:**
      - AI effectively absorbed routine, structured, high-volume Tier-1 inquiries (refunds, balances, payment schedules), producing *substantial operating leverage* (cost-to-revenue fell from 10.5% to 5.9%), **not** total elimination of customer-service spend.
      - Media narratives claiming "Klarna fired 700 employees and then reversed course" and "AI replaced all enterprise SaaS" both oversimplify the documented record.

15. **Alternative explanations**
    - `Customer service and operations` dollar reductions between 2022 and 2024 began **before** the Feb 2024 AI launch (note: secondary analysis reports \$287M in 2022 → \$240M in 2023, pre-AI), reflecting broader post-2022 restructuring, higher interest-rate discipline, and outsourced BPO renegotiations—not solely generative AI.
    - Klarna spokesperson's later clarification to trade press claimed the CEO's "lower quality" remark partly targeted outsourced human BPO agents rather than purely the AI assistant.

16. **Missing evidence**
    - Independent third-party audit of customer-satisfaction (`CSAT`) parity, repeat-contact definitions, escalation rates, and net promoter score (`NPS`) before/after AI launch and by query complexity tier.
    - Breakdown of `Customer service and operations` expense between OpenAI/model inference fees, outsourced BPO contracts, freelance pilot agents, and internal FTEs.
    - Exact Salesforce/Workday contract expiration dates, remaining contract commitments, Neo4j/Cursor engineering build & maintenance TCO, and Deel contract pricing.

17. **Potentially transferable decision rule**
    - *For high-volume, structured support workflows, deploy AI to substitute Tier-1 routine contacts and drive unit-cost leverage relative to revenue—while retaining an explicit human escalation channel and tracking **audited total function cost + complex-case resolution quality**, rather than equating chat deflection share (e.g., 80%) with eliminated total spend.*

18. **Conditions under which that rule fails**
    - Low-volume or bespoke B2B relationships where missteps carry catastrophic churn/contractual liability.
    - Domains where AI hallucinations create strict legal liability (e.g., binding refund/policy promises) or violate regulated-sector disclosure mandates.
    - Organizations lacking clean proprietary transaction APIs/data layers or internal engineering capacity to maintain hybrid routing and custom tooling.

19. **Evidence strength and limitations**
    - **Strength: `Strong`** (for AI customer-service substitution economics, scale, and audited operating-expense trajectory, backed by SEC Form F-1 and FY2025 Form 20-F); **`Limited`** (for the widely cited Salesforce/Workday SaaS exit, which lacks SEC-filing verification and rests on clarified CEO press remarks).
    - **Key limitations:** AI savings (\$39M/\$59M) rely on Klarna's undisclosed counterfactual baseline; OpenAI inference cost is bundled into operating lines; internal CSAT data is unaudited.

---

### `DMI-C7-02`: Duolingo, Inc. — Generative AI Substituting External Content Contractors ("AI-First" Policy)

1. **Public source URL(s) and publication date**
   - Duolingo, Inc., **FY2025 Annual Report on Form 10-K**, signed February 26, 2026: https://www.sec.gov/Archives/edgar/data/1562088/000162828026012494/duol-20251231.htm `[HTTP 200 curl; exact text parsed]`
   - Duolingo, Inc., **Q1 FY2026 Shareholder Letter** (SEC EDGAR Exhibit, period ended Mar 31, 2026; share repurchase data through May 1, 2026): https://www.sec.gov/Archives/edgar/data/1562088/000162828026029790/q1fy26duolingo3-31x26share.htm `[HTTP 200 curl; exact text parsed]`
   - Duolingo Investor Relations Press Release, *"Duolingo Launches 148 New Language Courses"*, April 30, 2025: https://investors.duolingo.com/news-releases/news-release-details/duolingo-launches-148-new-language-courses `[LIVE browse]`
   - Duolingo Investor Relations Press Release, *"Duolingo Reports Fourth Quarter and Full Year 2025 Results"*, February 26, 2026: https://investors.duolingo.com/news-releases/news-release-details/duolingo-reports-fourth-quarter-and-full-year-2025-results `[LIVE browse]`
   - TechCrunch (Aisha Malik), *"Duolingo launches 148 courses created with AI after sharing plans to replace contractors with AI"*, April 30, 2025: https://techcrunch.com/2025/04/30/duolingo-launches-148-courses-created-with-ai-after-sharing-plans-to-replace-contractors-with-ai/ `[LIVE browse]`
   - Lead with AI (Daan van Rossum), *"Duolingo AI Strategy: An AI-First Memo and 148 AI-Built Courses"*, updated December 4, 2026 (synthesizing Apr 2025 memo, Apr 2026 Fortune report, and Oct 2026 CEO remarks): https://www.leadwithai.co/ai-strategy/duolingo `[LIVE browse]`
   - Fortune, *"Duolingo CEO backs off from evaluating employees on their AI usage"*, April 13, 2026: https://fortune.com/2026/04/13/duolingo-ceo-luis-von-ahn-ai-usage-requirement-employee-performance-evaluations/ `[Search-snippet only — Fortune blocked automated browse]`
   - Metaintro (summarizing May 13, 2026 *Rapid Response* podcast interview): https://www.metaintro.com/blog/duolingo-ceo-walks-back-ai-first-memo-hiring-grows-2026 `[Search-snippet only]`

2. **Source quality tier**
   - **`Tier 1` (SEC Form 10-K & Shareholder Letter on EDGAR)** for audited revenue, gross profit, Adjusted EBITDA, employee count, and quarterly course-unit output.
   - **`Tier 2` (Official IR press releases)** for the April 30, 2025 148-course launch and CEO quotes (carries corporate PR framing bias).
   - **`Tier 4` (Reputable journalism)** for the April 2025 internal "AI-first" memo verbatim quotes, public user backlash, and April 2026 rollback of AI usage in employee performance reviews.

3. **Industry and organizational context**
   - Consumer Education Technology (`EdTech`) / mobile language-learning platform (also math, music, chess, literacy, and Duolingo English Test). Headquartered in Pittsburgh, Pennsylvania, USA. Publicly traded (`NASDAQ: DUOL`).
   - Scale per FY2025 Form 10-K & FY2025 release: **\$1,037.6 million** total revenue in FY2025 (up 39% YoY from \$748.0M in FY2024), **\$1,158.4 million** total bookings, >50 million daily active users (`DAUs`), **more than 900** full-time employees as of Dec 31, 2025 (excluding contractors).

4. **Decision date**
   - **April 28, 2025** (CEO Luis von Ahn's internal all-staff "AI-first" memo establishing contractor phase-out rule; followed April 30, 2025 by launch of 148 AI-built courses).
   - **April 2026** (partial policy reversal: dropping AI usage as a formal metric in employee performance reviews; contractor-automation stance remained intact).

5. **Available alternatives**
   - Continue scaling course creation and localization primarily via external human language contractors and manual authoring workflows (historical pace: ~100 courses over ~12 years).
   - Fully automate course content creation and eliminate external contractor reliance.
   - Hybrid **"shared content" + generative AI + internal expert review** model: phase out routine contractor work that AI can handle, while retaining full-time learning designers/experts for validation and continuing to grow FTE headcount.

6. **Actual decision**
   - Announced an **"AI-first"** operating policy with three provisions (April 2025 memo): (1) *"gradually stop using contractors to do work that AI can handle"*; (2) incremental full-time headcount granted only if a team cannot automate more of its work; (3) AI usage factored into hiring and performance reviews.
   - Replaced slow manual/contractor-assisted course production with generative AI + internal "shared content" tooling, shipping **148 new CEFR A1–A2 language courses in under one year** and accelerating course-unit publishing from **1,800/quarter (2024)** → **7,100/quarter (2025)** → **20,500 in Q1 2026**.
   - **Partial walk-back (April 2026):** After internal employee feedback ("use AI for AI's sake") and external consumer backlash, Duolingo **dropped AI usage from formal employee performance reviews**, while retaining AI-first content creation, contractor substitution, and AI fluency expectations in hiring.

7. **Identified decision authority**
   - Co-founder & CEO **Luis von Ahn** (signed FY2025 Form 10-K as Principal Executive Officer; personally authored the April 2025 memo and communicated the April 2026 rollback). Note: public filings name no separate Chief AI Officer.

8. **Documented decision criteria**
   - **Speed & scale of content production:** *"To teach well, we need to create a massive amount of content, and doing that manually doesn't scale... Without AI, it would take us decades to scale our content to more learners."*
   - **Operating leverage & headcount discipline:** Restricting FTE additions to non-automatable work and phasing out routine external contractor spend.
   - **Post-backlash revision (2026):** Actual job-outcome quality over performative AI usage metrics; prioritizing teaching quality and long-term user growth (Q4 2025 letter) over near-term monetization/financial growth.

9. **Financial considerations** *(documented figures ONLY, USD)*
   - **FY2025 Form 10-K audited totals (vs FY2024):**
     - Total revenues: **\$1,037,589 thousand** (~\$1.04B) vs **\$748,024 thousand** (+39% YoY).
     - Gross profit: **\$749,457 thousand** vs **\$544,379 thousand** (+38% YoY; ~72.2% gross margin vs 72.8% — slight compression, note 10-K cites AI/hosting costs inside cost of revenues alongside customer support contractor fees).
     - Adjusted EBITDA: **\$305.9 million** vs **\$191.9 million** (+\$113.9M YoY).
     - Total Bookings: **\$1,158,425 thousand** vs **\$870,601 thousand** (+33% YoY).
   - **Contractor spend reduction / AI cost savings in dollars:** `Not publicly disclosed` in Form 10-K, Q1 2026 shareholder letter, or press releases. (Only *output* volume—148 courses; 1,800 → 7,100 → 20,500 units/qtr—is disclosed.)

10. **Switching and implementation costs**
    - Third-party LLM/API and hosting fees (AWS, Google Cloud, OpenAI, Anthropic, Cursor; bundled in Form 10-K under hosting & AI costs — **standalone dollar figure `Not publicly disclosed`**).
    - Engineering cost of internal "shared content" pipeline, `CodingAgent` wrapper, Slack assistant, and hands-on workshops/office hours for ~300 engineers.
    - **Unbudgeted reputational/brand cost:** Immediate consumer backlash (users publicly deleting apps/streaks), employee morale friction over review metrics, and later investor/securities-litigation risk (note: securities class-action notice reported Nov 2026 alleging quality erosion; allegation status, *not* court finding).

11. **Organizational incentives**
    - Mission-aligned growth imperative (reaching 100M DAUs in medium term) requiring vast multi-language coverage across Asian, European, and Latin American UI pairs.
    - Margin/leverage expectations for a high-multiple public SaaS/consumer subscription company (revenue/FTE rose from ~\$616k in FY2022 to ~\$1.15M in FY2025, though *not* attributable solely to AI).

12. **Risk and accountability**
    - **Content-quality risk:** CEO Luis von Ahn publicly acknowledged (Oct 2026, reported via IBTimes/Lead with AI and podcast remarks) that roughly **20% of ~1,000 AI-generated short stories per language** can be unusable / *"pure slop"*, requiring expert filtering and QA.
    - **Brand & trust risk:** Education consumers view learning quality and human craftsmanship as core value; aggressive "replacing contractors" language triggered viral backlash.
    - **Goodhart's Law / internal metric gaming:** Linking performance reviews to AI usage led employees to ask whether they had to use AI *"for AI's sake"* (same pattern later noted in industry reporting at Amazon/Meta).

13. **Stated reasons**
    - **April 2025 (memo & IR press release):** Scaling access to 1B+ potential learners across 28 UI languages in <1 year instead of decades; freeing human learning-design experts *"to focus our expertise where it's most impactful."*
    - **May 2025 clarification:** Memo *"did not give enough context"* and Duolingo was continuing to hire FTEs (zero full-time layoffs).
    - **April 2026 review-metric reversal:** *"the most important thing in your performance is that you are doing whatever your job is as well as possible. A lot of times AI can help you with that. But if it can't, I'm not going to force you to do that."*

14. **Independently supported explanations** *(facts vs. inference strictly separated)*
    - **Documented facts:**
      - Course-unit production surged **11.4×** (1,800/qtr in 2024 → 20,500 in Q1 2026, SEC EDGAR Q1 2026 shareholder letter).
      - Full-time headcount *grew* from ~830 (2024) to >900 (Dec 31, 2025, Form 10-K); the policy targeted **external contractors**, not FTE layoffs.
      - Duolingo **does not** disclose contractor headcount, contractor spend delta, or net AI cost savings in its Form 10-K.
      - Gross margin ticked slightly *down* (~72.8% → ~72.2%) in FY2025 as AI inference/feature costs scaled.
      - The company formally backtracked on scoring AI usage in employee performance reviews in April 2026.
    - **Inference:**
      - Generative AI unambiguously substituted **marginal variable labor (external content contractors)** in base-level (A1–A2) course generation—delivering massive **throughput/speed gains**—while **shifting** bottlenecks to expert QA and exposing severe *external communication and quality-governance risks*.

15. **Alternative explanations**
    - The 148-course expansion relied not just on generative AI, but also on Duolingo's architectural refactor to **"shared content"** templates (building one base course and adapting it across 28 UI languages), making it impossible to isolate AI's causal share from template reuse.
    - Stock price decline and DAU deceleration in late 2025/2026 reflect multiple factors (valuation compression, monetization friction acknowledged in Q4 2025 letter, AI-tutor competition)—not solely backlash to the contractor memo.

16. **Missing evidence**
    - Exact count and annual spend of external contractors pre- vs. post-April 2025 (zero disclosure in 10-K).
    - Independent educational-efficacy comparison (CEFR mastery, translation/pronunciation error rates) between AI-generated A1–A2 courses and prior human-authored courses.
    - Standalone unit cost per published course unit (AI compute + expert QA review vs. prior contractor model).

17. **Potentially transferable decision rule**
    - *Use generative AI to substitute variable contractor production where output volume is the binding growth constraint and a reusable base architecture exists—**provided** you keep human experts on quality gates, track **defects/rework rate and outcome quality** instead of forcing employee AI-usage quotas, and communicate changes as capacity expansion rather than labor displacement.*

18. **Conditions under which that rule fails**
    - Advanced, high-nuance, or safety-critical content where a ~20% unusable-draft rate cannot be caught cheaply by automated/expert review.
    - Brands whose customer identity and retention depend strongly on human-crafted authenticity (where perceived "AI slop" erodes willingness to pay faster than unit-cost savings accumulate).
    - When AI inference costs grow faster than displaced contractor spend, eroding gross margin instead of expanding it.

19. **Evidence strength and limitations**
    - **Strength: `Moderate–Strong`** (official SEC filings verify revenue, gross margin, FTE growth, and 11.4× course-unit throughput jump; reputable reporting verifies the memo and April 2026 review reversal).
    - **Key limitations:** Zero audited contractor-spend or net-savings figures; exact share of output attributable to AI vs. "shared content" architecture is undisclosed; Fortune April 2026 article was verified via search snippet/secondary synthesis rather than full scrape due to paywall.

---

#### Category 8 — Rejection Despite Demonstrated Economic Value

### `DMI-C8-01`: USMX & U.S. East/Gulf Coast Container Terminal Operators — Contractual Prohibition of Full Port Automation (2025–2030 Master Contract)

1. **Public source URL(s) and publication date**
   - U.S. Government Accountability Office (**GAO**), **GAO-24-106498**, *"Port Infrastructure: U.S. Ports Have Adopted Some Automation Technologies and Report Varied Effects"*, March 19, 2024: https://www.gao.gov/products/gao-24-106498 and full PDF https://www.gao.gov/assets/d24106498.pdf `[HTTP 200 curl + full text via google:browse]`
   - United States Maritime Alliance (`USMX`), **2024 Annual Report** (covering 2024–Mar 2025 Master Contract bargaining): https://usmx.com/wp-content/uploads/2026/08/2024-USMX-Annual-Report.pdf `[HTTP 200 curl; PDF text streams parsed]`
   - gCaptain (Mike Schuler), *"ILA-USMX Port Automation Dispute Intensifies as January Deadline Looms"*, December 3, 2024: https://gcaptain.com/ila-usmx-port-automation-dispute-intensifies-as-january-deadline-looms/ `[LIVE browse]`
   - WorkBoat, *"Wage increases and automation protections: ILA agrees on six-year contract"*, February 27, 2025: https://www.workboat.com/wage-increases-and-automation-protections-ila-agrees-on-six-year-contract `[HTTP 200 curl]`
   - Kuehne+Nagel (`myKN`), *"New Master Contract receives final approval by East and Gulf Coast dockworkers"*, February 27, 2025: https://mykn.kuehne-nagel.com/news/article/new-master-contract-receives-final-approval-b-27-Feb-2025 `[HTTP 200 curl]`
   - ILA District/Union ratification & signing notices (Feb 25, 2025 & Mar 11, 2025): https://ilaunion.org/international-longshoremens-association-president-harold-j-daggett-leads-his-rank-and-file-members-to-landmark-tentative-agreement-on-ila-master-contract/ `[Search-snippet only — blocked automated browse]`; https://usmx.com/news/usmx-ila-sign-historic-agreement/ `[Search-snippet only — blocked automated browse]`

2. **Source quality tier**
   - **`Tier 1` (U.S. GAO audit report mandated by the Ocean Shipping Reform Act of 2022)** for empirical adoption comparison (10 largest U.S. ports vs 10 foreign ports), safety/emissions/performance effects, and scale thresholds.
   - **`Tier 2` (Employer association annual report: `2024 USMX Annual Report`)** for bargaining timeline, exact contract framing, wage terms, and unanimous employer ratification. (*Note: USMX represents terminal operators/carriers—pro-modernization stakeholder bias.*)
   - **`Tier 4` (Maritime trade press: gCaptain, WorkBoat, Kuehne+Nagel)** corroborating strike disruption, political intervention, and final signing.

3. **Industry and organizational context**
   - Maritime logistics & marine container-terminal infrastructure across U.S. Atlantic and Gulf Coast ports (Maine to Texas; 36 ports handling ~half of U.S. ocean container trade, per reporting; Master Contract covers container handling across major East/Gulf gateway ports including NY/NJ, Savannah, Houston, Virginia, Charleston).
   - **USMX** represents container carriers and private terminal operators; **ILA** represents East/Gulf Coast dockworkers (reported 24,000 workers directly under container-handling Master Contract provisions; ~45,000 active port workers cited in Oct 2024 strike coverage; 85,000 total ILA membership claimed by union).

4. **Decision date**
   - **October 1–3, 2024:** 3-day coast-wide strike; temporary extension to Jan 15, 2025.
   - **January 9, 2025:** Tentative 6-year Master Contract reached *(note minor discrepancy inside `2024 USMX Annual Report`: one prose section writes "Jan. 8" while its own timeline lists "January 9, 2025")*.
   - **January 29, 2025:** Unanimous USMX member ratification.
   - **February 25, 2025:** ILA rank-and-file ratification (~99% in favor).
   - **March 11, 2025:** Formal signing (retroactive Oct 1, 2024 – **Sep 30, 2030**).

5. **Available alternatives**
   - **Option A:** Full terminal automation (automated guided vehicles, autonomous/unmanned rail-mounted gantry cranes & stacking equipment) — standard at top foreign ports (9 of 10 sampled foreign ports in GAO-24-106498 vs. 4 of 10 largest U.S. ports).
   - **Option B:** Expanded semi-automation with reduced human staffing ratios (e.g., 1 remote operator overseeing multiple RMGs) — sought by USMX to densify land-constrained yards.
   - **Option C:** Accept **prohibition on fully automated terminals** + **"minimum of one operator per machine"** on remote/semi-automated equipment + Technology Committee/arbitration gatekeeping + **62% six-year wage hike** in exchange for 6 years of labor peace.
   - **Option D:** Force an impasse / prolonged January 2025 strike risking estimated billions/day in supply-chain disruption and federal intervention.

6. **Actual decision**
   - USMX and its member terminal operators **agreed to foreclose fully automated terminals** and accept strict manning rules (**minimum of one human operator per machine**, ILA control over vertical/horizontal cargo movement, and joint Technology Committee/arbitration review for "Operator Assisted Technology") through **September 30, 2030**, while granting a **62% wage increase** (top straight-time base wage **\$39/hr → \$63/hr**, progression compressed from 6 to 4 years).

7. **Identified decision authority**
   - Collective bargaining agreement jointly executed by **USMX** Board/membership (lead negotiator/COO **Paul De Maria**; unanimous member approval Jan 29, 2025) and **ILA** leadership (President **Harold J. Daggett**, Wage Scale Delegates, and rank-and-file vote Feb 25, 2025) — **heavily shaped by U.S. presidential-transition political intervention** (Biden Administration facilitating Oct 2024 extension; President-elect Donald Trump publicly backing ILA's anti-automation stance after Dec 12, 2024 Mar-a-Lago meeting).

8. **Documented decision criteria**
   - **USMX (employer):** Terminal yard densification on scarce waterfront land, cargo capacity, safety, emissions, long-term supply-chain reliability, *and* **immediate avoidance of a catastrophic Jan 15, 2025 port shutdown**.
   - **ILA (union):** Preserving current and *future* union job counts (explicitly citing historical containerization drop at Port of NY/NJ from 50,000 to 4,500 workers), controlling cargo-movement jurisdiction, resisting cyber vulnerabilities, and securing wage parity/catch-up after pandemic inflation.
   - **Political actors:** Preventing supply-chain disruption and inflation shocks prior to the Nov 2024 election and Jan 2025 inauguration.

9. **Financial considerations** *(documented figures ONLY, USD)*
   - **Wage increase (USMX 2024 Annual Report):** **62%** over 6 years (2024–2030); top straight-time base wage rises from **\$39/hour → \$63/hour**; progression from base to top reduced from 6 to 4 years.
   - **Estimated strike disruption cost (trade press):** ~**\$5 billion/day** economic impact estimate cited during Oct 2024 3-day strike (Ship Universe / industry estimates).
   - **Minimum scale threshold for automation ROI (`GAO-24-106498`):** One stakeholder estimated **2.5 to 3 million TEU** annual volume to realize potential ROI on heavy automated cargo-handling equipment.
   - **Documented non-financial / economic upside (`GAO-24-106498` & USMX):** Port of Virginia automated gate + reservation system cut emissions **≥20% (2017–2022)**; one USMX-highlighted RMG terminal **doubled container volume** while *increasing* daily employment (~600 → ~1,200 workers) and volume bonuses; GAO notes automated terminals can stack containers more densely and eliminate fatal crane-yard injuries (one operator went from 2–3 injuries/month incl. fatalities to 0 post-automation).
   - **Aggregate NPV of foregone East/Gulf Coast full automation:** `Not publicly disclosed` (GAO explicitly states comparable terminal-level quantitative performance/ROI data *"were not available"*).

10. **Switching and implementation costs**
    - High upfront capex for automated cargo-handling equipment, brownfield yard civil/electrical retrofits, IT/cyber hardening, workforce upskilling, **plus** potentially existential **strike/work-stoppage cost** if forced unilaterally. Exact terminal-by-terminal capex figures: `Not publicly disclosed`.

11. **Organizational incentives**
    - **Classic hold-up / concentrated-cost vs. diffuse-benefit split:** Terminal operators capture long-run land-density and labor-cost efficiencies, while union members face concentrated job-count risk (and union leaders face political accountability to members). Because a coast-wide strike shuts down ~half of U.S. ocean trade immediately, the short-term cost of conflict swamps the discounted NPV of multi-year terminal automation for any single bargaining cycle.
    - **Political incentive:** Both the outgoing Biden Administration and incoming Trump Administration explicitly supported the union / fast deal rather than Taft-Hartley intervention.

12. **Risk and accountability**
    - **Supply-chain / force-majeure risk:** Oct 2024 strike triggered carrier force-majeure declarations; Seko Logistics warned 1 day of shutdown creates 7–8 days of recovery backlog (25,000–30,000 TEU/major port).
    - **Cyber / weather / exception risk (cited by both ILA & GAO-24-106498):** Remote/automated cranes can be halted by rain/fog obscuring sensors, unexpected deviations ("exceptions"), more frequent maintenance, or cyber-attacks on networked gates/equipment.
    - **Safety liability:** Automation separates humans from heavy diesel machinery, lowering injury/fatality risk.

13. **Stated reasons**
    - **USMX (Dec 2024 & 2024 Annual Report):** Wanted modernization for *"port densification"*, safety, greener operations, and competitiveness; ultimately stated *"Having already established that fully automated terminals would not be allowed at East and Gulf Coast ports, USMX needed to effectively make the case that having the ability to invest and modernize would be beneficial to both parties..."*
    - **ILA (Dec 2024):** *"Automation, whether full or semi, replaces jobs and erodes the historic work functions that the ILA fought hard to protect."* Also cited national/cyber security and claimed RMGs don't outperform conventional human cranes.

14. **Independently supported explanations** *(facts vs. inference strictly separated)*
    - **Documented facts:**
      - `GAO-24-106498` confirms U.S. ports **significantly trail foreign peers** in automated cargo-handling equipment (4 of 10 largest U.S. ports vs. 9 of 10 sampled foreign ports), explicitly citing **union labor agreements** as a primary factor alongside cargo volume and transshipment mix.
      - `GAO-24-106498` **also** finds **mixed empirical effects on terminal move productivity**: *"two terminal operators we interviewed (one domestic and one international) said that—contrary to their expectations—after several years of operating a terminal with automated equipment, the automated equipment was still slower and less productive than the conventional equipment."*
      - Political backing from *both* major U.S. political camps in late 2024 reinforced ILA bargaining leverage (explicitly recorded in the `2024 USMX Annual Report`).
    - **Inference:**
      - This case is **not** a pure rejection of guaranteed 100%-certain ROI; rather, it is a textbook **institutional/bargaining lockout** where a **credible hold-up threat** (strike + bipartisan political support) prevented operators from even piloting or adopting *full* automation—even where yard density, safety, and emissions gains are well documented—forcing operators to pay both higher wages (+62%) and retain 1:1 operator-per-machine staffing.

15. **Alternative explanations**
    - **Genuine operational uncertainty (`GAO-24-106498`):** Many U.S. ports handle <2.5–3M TEUs and move cargo ship-to-truck/rail (import-gateway) rather than ship-to-ship transshipment (like Singapore), meaning **full automation may genuinely have lower or negative NPV at smaller brownfield U.S. terminals** independent of union resistance.
    - **Strategic compromise:** Operators *did* secure a Technology Committee/arbitration pathway for "Operator Assisted Technology" (semi-automation/density upgrades), so the contract reflects partial delay/constraint rather than a total ban on *all* port technology (e.g., automated gates/OCR).

16. **Missing evidence**
    - Exact full legal text of the 2025–2030 Master Contract technology appendix (publicly summarized, not published verbatim in `2024 USMX Annual Report`).
    - Independent terminal-level audited ROI / cost-per-TEU comparisons of automated vs. conventional terminals operating in the same U.S. wage regime.

17. **Potentially transferable decision rule**
    - *Never evaluate capital-intensive automation purely on stand-alone engineering NPV or foreign benchmarks. Where organized labor or a critical-infrastructure counterparty holds a credible **short-term hold-up/shutdown threat** backed by political leverage, the true NPV of unilateral automation includes expected strike/regulatory disruption—making **gain-sharing / job-guarantee / semi-automation compromises** (or greenfield sites outside legacy agreements) strictly dominant over forcing full automation.*

18. **Conditions under which that rule fails**
    - Greenfield facilities built outside legacy collective-bargaining jurisdictions (or where labor shortages force automation, as in parts of Europe cited by GAO).
    - Markets where customers can trivially reroute volume without penalty, neutralizing single-node strike leverage.

19. **Evidence strength and limitations**
    - **Strength: `Moderate–Strong`** (official GAO audit + employer 2024 Annual Report definitively document the contractual prohibition, wage cost, and political/labor mechanisms; nuanced by GAO's finding that real-world port automation ROI is *mixed* rather than universally positive).
    - **Key limitations:** Exact Master Contract legal text is non-public; ILA/USMX press releases were partially blocked from direct automated fetch; terminal-level unit-economics data is unavailable.

---

### `DMI-C8-02`: New York State / MTA — June 2024 "Indefinite Pause" of NYC Congestion Pricing Despite \$500M+ Sunk Infrastructure and Verified Fiscal/Traffic Value

1. **Public source URL(s) and publication date**
   - Office of Governor Kathy Hochul (`governor.ny.gov`), **Official Rush Transcript — June 5, 2024** (*"Governor Hochul Addresses New Yorkers on Affordability and the Cost of Living"*): https://www.governor.ny.gov/news/video-audio-rush-transcript-governor-hochul-addresses-new-yorkers-affordability-and-cost `[LIVE browse; HTTP 403 to raw curl]`
   - Office of Governor Kathy Hochul (`governor.ny.gov`), **Official Rush Transcript — November 14, 2024** (*"Putting Commuters First, Keeping Costs Down... 40 Percent Reduction in Congestion Pricing Tolls"*): https://www.governor.ny.gov/news/video-audio-photos-rush-transcript-putting-commuters-first-keeping-costs-down-governor-hochul `[LIVE browse]`
   - Metropolitan Transportation Authority (`mta.info`), **Official Press Release — November 18, 2024** (*"MTA Board Approves Phasing In the Congestion Relief Zone Toll"*): https://www.mta.info/press-release/mta-board-approves-phasing-congestion-relief-zone-toll `[LIVE browse]`
   - Metropolitan Transportation Authority (`mta.info`), **MTA Board Action Items — September 25, 2024** (citing congestion pricing pause impact & \$68.4B 2025–2029 Capital Plan): https://www.mta.info/document/152076 `[LIVE browse]`
   - Office of the New York State Comptroller (`osc.ny.gov`), **Official Press Release — June 26, 2025** (*"MTA Makes Progress Funding Capital Programs But Faces Risks From Federal Actions"*): https://www.osc.ny.gov/press/releases/2025/06/mta-makes-progress-funding-capital-programs-faces-risks-federal-actions `[LIVE browse]`
   - Office of Governor Kathy Hochul (`governor.ny.gov`), **First Anniversary Release — January 5, 2026** (*"Less Traffic, Better Transit..."*): https://www.governor.ny.gov/news/less-traffic-better-transit-its-first-anniversary-governor-hochul-celebrates-transformational `[LIVE browse]`
   - 6sqft (Devin Gannon), *"One year of congestion pricing in NYC, 27 million fewer vehicles, \$550M in revenue"*, January 5, 2026: https://www.6sqft.com/one-year-of-congestion-pricing-in-nyc-27-million-fewer-vehicles-less-traffic/ `[LIVE browse]`
   - Secondary reporting on sunk cost (\$500M–\$507M) and June 2024 reactions: Acadia Center (July 11, 2024): https://acadiacenter.org/myth-busting-congestion-pricing/ `[Search-snippet only]`; Reinvent Albany (June 7, 2024): https://reinventalbany.org/2024/06/faqs-on-hochuls-daft-plan-to-cancel-congestion-pricing/ `[Search-snippet only]`

2. **Source quality tier**
   - **`Tier 1` (Official state government transcripts, MTA Board resolutions/minutes, NY State Comptroller fiscal-oversight press release, and 1-year official performance release)**.
   - **`Tier 4` (NYC local reporting & policy watchdogs)** corroborating sunk cost estimates and credit-rating/political context.
   - *Bias risk:* Governor Hochul's June 2024 and January 2026 statements naturally frame *both* the pause and the later \$9 launch favorably; Comptroller DiNapoli's independent `osc.ny.gov` report provides crucial non-gubernatorial fiscal corroboration.

3. **Industry and organizational context**
   - Public sector / regional urban mass-transit infrastructure (**Metropolitan Transportation Authority — MTA** and **New York State**). Largest public transit system in North America, serving >6 million daily commuters across NYC subways, buses, Long Island Rail Road (`LIRR`), and Metro-North Railroad.

4. **Decision date**
   - **Original statutory enactment:** 2019 (NY Traffic Mobility Act); Federal Highway Administration (`FHWA`) environmental approval in June 2023.
   - **Halt / Rejection decision:** **June 5, 2024** — Governor Kathy Hochul ordered an **"indefinite pause"** just **25 days** before the scheduled June 30, 2024 launch of the \$15 peak toll.
   - **Subsequent reversal/modification:** **November 14, 2024** (40% lower phased toll: **\$9** peak 2025–2027 → \$12 in 2028–2030 → \$15 in 2031); MTA Board approved **November 18, 2024**; **launched January 5, 2025**.

5. **Available alternatives**
   - **Option A:** Launch as legislated & federally approved on June 30, 2024 (\$15 peak auto E-ZPass toll, targeting **~\$1 billion/year** net revenue immediately to bond \$15B for the 2020–2024 Capital Program).
   - **Option B:** Indefinitely pause the \$15 tolling system on June 5, 2024 (leaving **\$500M+** installed cameras/gantries idle and creating a **\$15B** capital funding gap while seeking replacement state/tax sources such as a higher Payroll Mobility Tax).
   - **Option C (later adopted Nov 2024):** Phased reduced toll (\$9 peak in 2025–2027, 40% discount; \$500M/yr initial net revenue target) stretching bond payoff to still support \$15B capital funding.

6. **Actual decision**
   - On **June 5, 2024**, Governor Kathy Hochul **unilaterally halted/indefinitely paused** the ready-to-launch Central Business District Tolling Program (`CBDTP`), explicitly halting toll collection on fully installed roadside hardware and pausing the public education campaign—creating an immediate \$15B capital-plan hole and forcing the MTA to reprioritize/halt capital contracts (including ADA elevators, signals, and Second Avenue Subway Phase 2) until the Nov 2024 phased revival.
   - *Follow-on nuance:* Unlike a permanent abandonment, political backlash to the pause + MTA fiscal math led to a **scaled-back \$9 launch on Jan 5, 2025**, which **validated the underlying economic value**: in Year 1 (Jan 2025–Jan 2026) it generated **>\$550M net revenue** (above the \$500M target), cut zone traffic by **27M vehicles (−11%)**, and raised river-crossing speeds up to **51%** (Holland Tunnel). Note: federal USDOT attempted to revoke approval in 2025 (`MTA v. Duffy`), enjoined by a federal court.

7. **Identified decision authority**
   - **New York Governor Kathy Hochul** (executive authority directing the state-controlled MTA to indefinitely pause launch, despite the underlying 2019 statute enacted by the NY State Legislature and approved by the FHWA). Later re-approval involved the **MTA Board** (Nov 18, 2024 vote), NY/NYC DOT, and FHWA re-evaluation.

8. **Documented decision criteria**
   - **Stated June 5, 2024 pause criteria:** Household affordability / post-pandemic inflation (*"groceries alone go up an average of 23 percent... housing prices 17 percent"*), protecting fragile post-pandemic Manhattan office recovery (>20% commercial vacancy rate), and avoiding regressive burden on working/middle-class commuters (*"teachers, first responders, small business workers"*).
   - **Countervailing statutory & economic criteria:** \$15B capital bond lockbox funding for state-of-good-repair, ADA accessibility, signal modernization, congestion reduction, emissions reduction, and safeguarding 6M+ daily transit riders.

9. **Financial considerations** *(documented figures ONLY, USD)*
   - **Sunk implementation investment prior to pause:** **\$500M–\$507M** reported spent on tolling gantries, cameras, and infrastructure (Acadia Center citing \$507M; NYT/Reinvent Albany citing >\$500M; *WSJ* later cited up to \$700M delay-period total including \$33M hiring customer-service staff).
   - **Original \$15 toll revenue target:** **~\$1 billion/year** net revenue backing **\$15 billion** in capital bonds for the 2020–2024 Capital Program.
   - **MTA Comptroller-verified capital & debt impact (`osc.ny.gov`, June 26, 2025):**
     - MTA relies on congestion pricing for **\$15 billion** of its 2020–2024 capital program.
     - Without dedicated lockbox revenue/debt separation, debt service would climb to **25.3% of operating budget in 2033** (vs. ~15% with lockbox).
     - Enacted FY2025–26 state budget separately added **\$31.5B** from expanded Payroll Mobility Tax for the **\$68.4B 2025–2029 Capital Plan** (leaving overall debt forecast to rise from \$44.5B in 2024 → \$87.2B in 2034).
   - **Realized Year-1 performance of \$9 phased launch (`governor.ny.gov`, Jan 5, 2026 & `6sqft`):**
     - **\$518M** net revenue collected through Nov 2025; preliminary full-year net revenue **>\$550M** (vs **\$500M** Year-1 target).
     - **>\$6 billion** in capital projects moved into construction as of Jan 1, 2026 (Second Ave Subway Phase 2 [\$3B], A/C & B/D/F/M signals [\$3B], 23+ ADA stations [\$2B], railcars/buses [\$2B], State of Good Repair [\$5B]).
     - Traffic: **27M fewer vehicles (−11%)**; morning crossing speeds **+23% avg** (Holland Tunnel **+51%**, Queensboro Bridge **+29.3%**, Williamsburg Bridge **+28.3%**, Lincoln Tunnel **+24.7%**); CRZ crashes **−7%**, injuries **−8%**, Cornell PM2.5 study **−22%**; NYC sales tax receipts **+6.3%** through Nov 2025.
   - **Forgone Year-1 / multi-year revenue gap from pause & 40% toll reduction:** Delay of ~6 months (Jun 30, 2024 → Jan 5, 2025) + lower \$9 vs \$15 rate deferred roughly **~\$450M–\$500M/year** during 2025–2027 compared to original \$1B/yr schedule (inferred arithmetic from official targets: \$1.0B vs \$500M–\$550M).

10. **Switching and implementation costs**
    - **Direct pause/restart friction:** Pausing active TransCore tolling readiness, stalling capital-project procurements/contracts (reactivated Nov 18, 2024), restarting public-education campaign, conducting a second FHWA re-evaluation for the \$9 rate, defending **multiple pro- and anti-congestion-pricing lawsuits** (and federal litigation `MTA v. Duffy`), and absorbing credit-watch pressure (Moody's negative watch cited June 7, 2024).
    - **Zero recovery on idle hardware:** During the 7-month pause, >\$500M in installed gantry/camera infrastructure generated **\$0**.

11. **Organizational incentives**
    - **Classic political-agency / concentrated-payer vs. diffuse-beneficiary asymmetry:** A vocal minority of outer-borough, suburban NY/NJ, and small-business car commuters faced a **salient, immediate \$15 out-of-pocket toll**, while **6M+ transit riders** and regional air-quality/speed gains were diffuse, delayed, and capitalized over decades.
    - **Electoral calendar (inference strongly corroborated by press):** The June 5, 2024 pause occurred 5 months before competitive November 2024 U.S. House elections in NY/NJ suburbs; the scaled-back \$9 revival was announced **9 days *after* Election Day (Nov 14, 2024)**.

12. **Risk and accountability**
    - **Governance override risk:** Executive discretion halted a statutorily enacted, federally approved infrastructure revenue system weeks before launch, damaging institutional credibility with municipal bondholders, contractors, and federal/state partners.
    - **Legal/federal-preemption risk:** Delaying launch past the 2024 U.S. presidential transition also exposed the program to federal reversal attempts (`MTA v. Duffy`, preliminary injunction May 2025).
    - **Distributional risk:** Political backlash focused on commuters from transit deserts and essential/service workers driving into Manhattan (mitigated later via 50% low-income discount after 10th monthly trip for incomes <\$50k and overnight \$2.25 rate).

13. **Stated reasons**
    - **June 5, 2024 official transcript:** *"implementing the planned congestion pricing system risks too many unintended consequences for New Yorkers at this time... a \$15 charge may not mean a lot to someone who has the means, but it can break the budget of a working- or middle-class household."* Also warned remote workers might *"stay home altogether"*, harming Manhattan retail/offices.
    - **Nov 14, 2024 revival transcript:** Claimed \$15 *"was too much"* and \$9 *"is enough to secure the \$15 billion in MTA funding"* while saving commuters nearly \$1,500/year.

14. **Independently supported explanations** *(facts vs. inference strictly separated)*
    - **Documented facts:**
      - On June 5, 2024, **all hardware was largely installed (\$500M+)**, federal environmental approval was complete, and no alternative \$1B/year funding source had been enacted by the Legislature before the pause.
      - Once launched at \$9 on Jan 5, 2025, **economic activity did *not* collapse**: NYC posted its best office-leasing year since 2002 (+9.2% YoY Q3 2025), Broadway ticket sales rose 23% to \$1.9B, CRZ foot traffic rose 3.4%, and net revenue **exceeded projections** (>\$550M vs \$500M target).
      - The Governor paused **pre-election (June 5, 2024)** and revived at \$9 **nine days post-election (Nov 14, 2024)**, *before* the incoming administration took office on Jan 20, 2025.
    - **Inference:**
      - The June 2024 halt was driven primarily by **acute short-term political/electoral risk and salient concentrated-cost backlash**, *not* by negative economic NPV or infrastructure readiness failure. Post-launch 2025 data provides a rare natural-experiment counterfactual validating the program's positive fiscal, mobility, safety, and economic effects.

15. **Alternative explanations**
    - **Genuine uncertainty about post-pandemic office elasticity:** In June 2024, Manhattan office vacancy exceeded 20%, and NY lacked a completed U.S. domestic precedent for cordon pricing; delaying to redesign a **lower \$9 entry price** (with phased escalation to \$12/\$15) may have reduced political durability risk and eased transition shock for commuters—making the pause a **price-discovery/phasing recalibration** rather than pure value destruction.
    - **Pending anti-toll litigation:** Ten anti-congestion-pricing lawsuits (cited in late 2024) created real judicial uncertainty independently of the Governor's pause.

16. **Missing evidence**
    - Internal polling memos or economic-impact forecasts reviewed by the Governor's office in late May / early June 2024.
    - Exact dollar estimate of contractor demobilization/remobilization fees, delayed-project inflation on MTA 2020–2024 Capital Plan bids, and higher borrowing costs caused by the 6-month delay and 40% initial toll reduction.
    - Longer-term (3–5 year) air-quality, outer-borough spillover traffic, and commercial real-estate attribution separating congestion pricing from macroeconomic growth.

17. **Potentially transferable decision rule**
    - *Even when an infrastructure, pricing, or capital project has **overwhelmingly positive NPV, sunk capex, and legal approval**, executive/political decision-makers will halt it immediately before launch if **immediate out-of-pocket costs hit a politically salient concentrated group** while benefits are diffuse and deferred. To survive launch, **phase pricing up from a lower initial tier, pre-commit visible targeted rebates/mitigations for exposed groups, and lock launch timing away from high-stakes electoral windows**.*

18. **Conditions under which that rule fails**
    - Decisions insulated from electoral/public veto (e.g., independent central banks, long-term private-equity infrastructure monopolies with binding take-or-pay concessions).
    - Crisis moments where status-quo failure is visibly worse than the new fee (e.g., bridge collapse, acute fuel/grid blackout), reversing the salience asymmetry.

19. **Evidence strength and limitations**
    - **Strength: `Strong`** — Complete official primary-source paper trail covering the **pause decision** (June 5, 2024), **fiscal impact** (NY State Comptroller June 2025), **modification/revival** (Nov 2024), and **realized Year-1 outcome** (Jan 5, 2026 official release).
    - **Key limitations:** Internal political/polling deliberations are undisclosed; some Year-1 positive economic metrics (office leasing, Broadway, sales tax) are *correlational* (no isolated causal diff-in-diff provided in official press release); ongoing federal litigation (`MTA v. Duffy`) creates post-2025 policy uncertainty.

---

#### Excluded Candidate Cases (Investigated & Rejected)

### `EX-D-01`: IBM — "AskHR" Internal HR AI Agent & "Client Zero" Transformation
- **Candidate Category:** Category 7 (AI-driven product/service substitution)
- **Sources Inspected:**
  - Lead with AI profile summarizing IBM's Client Zero disclosures, May 2025 CEO Arvind Krishna interview (Entrepreneur), and Oct 2026 CFO Jim Kavanaugh remarks: https://www.leadwithai.co/ai-strategy/ibm `[LIVE browse]`
  - Search results for Entrepreneur (May 8, 2025): https://www.entrepreneur.com/business-news/ibm-ceo-ai-replaced-hundreds-of-human-resources-staff/491341 `[Search-snippet only]`
- **Exact Reason for Exclusion:** **Severe vendor-marketing / self-dealing bias & lack of independently verified purchasing substitution.** IBM *sells* `watsonx Orchestrate` commercially—the exact platform running `AskHR`—and markets its own internal rollout as **"Client Zero"** sales collateral. Nearly all headline metrics ("94% of common inquiries resolved," "\$4.5B→\$5.5B productivity gains," "40% lower HR budget") are **company-claimed and unaudited** (even the cited Futurum study was produced *with* IBM, and SiliconANGLE is noted as a paid IBM media partner). Furthermore, no displaced third-party HR SaaS contract price is disclosed, and CEO claims that *"total employment has actually gone up"* contradict IBM's own 10-K year-end headcount trajectory (288,300 in FY2022 → 264,300 in FY2025).

### `EX-D-02`: Dukaan — Customer Support AI Chatbot "Lina" (July 2023)
- **Candidate Category:** Category 7 (AI-driven product/service substitution)
- **Sources Inspected:**
  - Times of India, *"Dukaan cuts 90% customer service jobs, how founder Suumit Shah defended layoffs on Twitter"*, July 11, 2023: https://timesofindia.indiatimes.com/gadgets-news/dukaan-cuts-90-customer-service-jobs-how-founder-suumit-shah-defended-layoffs-on-twitter/articleshow/101670439.cms `[LIVE browse snippet]`
  - Business Insider, July 12, 2023: https://www.businessinsider.com/ai-chatbot-ceo-laid-off-staff-human-support-2023-7 `[Search-snippet only — blocked automated browse]`
- **Exact Reason for Exclusion:** **Single-source founder social-media PR claim with zero audited financials or independent verification.** Dukaan is a small private Indian e-commerce startup (~23–26 support staff affected); the viral "90% replaced / 85% cost reduction / <2 min resolution" claims originated solely from CEO Suumit Shah's X/Twitter thread, with no regulatory filings, no audited income statement, no independent verification of resolution quality, churn, or subsequent re-hiring, and no disclosed replaced software/BPO vendor contract.

### `EX-D-03`: Retail Self-Checkout Rollbacks — Target, Dollar General, Booths & Wegmans SCAN App (2022–2024)
- **Candidate Category:** Category 8 (Rejection despite demonstrated economic value)
- **Sources Inspected:**
  - Modern Retail (Julia Waldow), *"Why retailers like Target and Dollar General are limiting self-checkout"*, March 20, 2024: https://www.modernretail.co/technology/why-retailers-like-target-and-dollar-general-are-limiting-self-checkout/ `[LIVE browse]`
  - Retail TouchPoints, April 25, 2024: https://www.retailtouchpoints.com/features/despite-recent-bad-press-self-checkout-is-here-to-stay-heres-why/142531/ `[Search-snippet only]`
- **Exact Reason for Exclusion:** **Fails Category 8's core criterion ("demonstrated positive economic value").** Retailers pulled back or capped self-checkout (e.g., Target 10-item limit; Dollar General pulling units at 300 of ~19,000 stores; Booths removing kiosks in 26 of 28 stores; Wegmans discontinuing its SCAN app) primarily due to **material, documented shrink/loss and operational friction**—including a widely cited University of Leicester retail study finding loss rates around **~4% of sales** at self-checkout lanes/apps versus **1%–1.5%** industry average, plus Target's warning of a **\$500M** FY shrink hit. Because *net* ROI (labor savings minus theft, scanning errors, oversight staffing, and customer-loyalty loss) is **negative or contested** in high-shrink / large-basket formats, these rollbacks reflect rational risk/loss adjustment rather than rejecting a clearly positive-NPV investment. *(Also note: Dollar General and Target kept/modified the tech rather than fully rejecting it.)*
