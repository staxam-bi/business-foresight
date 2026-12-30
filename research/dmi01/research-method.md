# BF-DMI-01 — Research Methodology

**Audit Date (UTC):** `2026-12-30`  
**Repository Base Commit:** `db9d1d7afb362882824a2e977648b5e9e19bae7c` (`main`)  
**Branch:** `research/decision-maker-intelligence-01`  
**Artifact Type:** Research-only methodology specification (zero runtime skill modifications)  
**Companion Public Register:** [`public-case-register.md`](./public-case-register.md)

> **Holdout Blindness Notice:** This study collected `24` eligible organizational purchasing decisions: `18` public cases (`75.0%`) published in `public-case-register.md` and `6` private holdout cases (`25.0%`) stored separately outside this repository. No organization name, category, country, industry, date, source, or decision direction of any private holdout case appears anywhere in this document or in any repository file.

---

## 1. Research Question and Scope

**Primary research question:** *How do real organizations actually make consequential technology, vendor, and capital-purchasing decisions when faced with trade-offs across build vs. buy, price vs. quality/risk, subscription retention vs. exit, AI substitution, and non-financial institutional constraints—and how do documented decision mechanics differ from naive commercial heuristics or vendor-marketing narratives?*

**Operational goal:** Build an empirically grounded, auditable case register to stress-test the assumptions behind Business Foresight (`v1.2.0`) and derive **research-only** candidate methodology improvements for future validation against an unseen private holdout cohort. This study **does not** modify runtime skill files, propose universal rules from small samples, or treat vendor case studies as standalone evidence.

---

## 2. Cohort Composition

| Cohort Segment | Eligible Count | Share of Eligible | Storage & Access | Used for Pattern / Proposal Synthesis? |
|---|---:|---:|---|---|
| **Public Development Cohort** | `18` | `75.0%` | Committed in `research/dmi01/public-case-register.md` | **Yes** (sole empirical input to public synthesis docs) |
| **Private Holdout Cohort** | `6` | `25.0%` | Stored privately outside the repository | **No** (reserved strictly for future blind evaluation) |
| **Total Eligible Cohort** | **`24`** | **`100.0%`** | Split across isolated public and private stores | — |
| *Excluded Candidates (Public Streams)* | *`14`* | *Not eligible* | Logged inside `public-case-register.md` (with rejection reasons) | *Negative examples / hygiene lessons only* |

*Note:* The table reports only the aggregate holdout count (`6`, `25.0%`). Allocation of the `6` holdout cases across categories, geographies, industries, or source tiers is intentionally withheld from the repository.

---

## 3. The 8 Decision Categories

Public case collection was partitioned into `8` purchasing-decision categories across `4` public research workers (`dmi-ws-a` through `dmi-ws-d`) to prevent over-representation of a single archetype (such as cloud-exit stories or SaaS testimonials):

| Category | Definition | Public Worker | Public Cases (`n = 18`) | Public Case IDs |
|---|---|---|---:|---|
| **1. Buy vs. internal development** | Choice between purchasing commercial/outsourced capability vs. building/insourcing internally | `dmi-ws-a` | `3` | `DMI-C1-01` – `DMI-C1-03` |
| **2. Paid vs. free alternatives** | Choice between paying for commercial software/services vs. adopting free or open-source alternatives | `dmi-ws-a` | `2` | `DMI-C2-01` – `DMI-C2-02` |
| **3. Higher-priced vendor selection** | Buyer explicitly selected a **non-lowest-price** bid/vendor with documented scoring or rationale | `dmi-ws-b` | `2` | `DMI-C3-01` – `DMI-C3-02` |
| **4. Software subscription cancellation** | Documented organization canceling/exiting a paid SaaS, cloud, or enterprise subscription | `dmi-ws-b` | `2` | `DMI-C4-01` – `DMI-C4-02` |
| **5. Failed internal dev → buy** | Internal/in-house development project abandoned or failed, followed by purchasing an external/COTS solution | `dmi-ws-c` | `2` | `DMI-C5-01` – `DMI-C5-02` |
| **6. Vendor replacement / consolidation** | Replacing an incumbent vendor or consolidating multiple vendors into one or fewer platforms | `dmi-ws-c` | `3` | `DMI-C6-01` – `DMI-C6-03` |
| **7. AI-driven product substitution** | Substituting an existing software tool, vendor, agency, or outsourced service with AI (explicitly checking reversals/partial rollbacks) | `dmi-ws-d` | `2` | `DMI-C7-01` – `DMI-C7-02` |
| **8. Rejection despite demonstrated economic value** | Halting, delaying, prohibiting, or rejecting an option despite documented positive ROI, savings, or favorable cost-benefit claims | `dmi-ws-d` | `2` | `DMI-C8-01` – `DMI-C8-02` |

**Industry diversity target:** Workers were explicitly instructed to avoid concentrating on Big Tech or enterprise SaaS firms and to seek diverse sectors, sizes, and governance types (public agencies, municipalities, healthcare, transport/infrastructure, education, scientific research, media, financial services, and mid-market firms). In the resulting `18` public cases, only `2 / 18` (`11.1%`) are software/cloud companies (`Dropbox`, `37signals`), while `16 / 18` span other industries across the USA, UK, Germany, France, Switzerland, and Sweden/Global.

---

## 4. Source-Priority Hierarchy & Tier 1–4 Rubric

Workers prioritized primary, statutorily accountable, or independently audited sources over commentary or vendor collateral:

1. Official procurement decisions and public tender evaluation reports
2. Regulatory filings (e.g., SEC `10-K`, `8-K`, `20-F`, `S-1`, `F-1`) and government audit reports (e.g., GAO, NAO, Auditor General, state comptrollers)
3. Corporate engineering publications and official migration/incident postmortems
4. Public financial disclosures and governance minutes (e.g., Board of Regents, municipal council votes)
5. Peer-reviewed case studies (with DOI)

Every case was assigned a **highest primary source tier** under the 4-tier rubric below:

| Tier | Description | Role Allowed | Bias Risk Warning | Public Cohort Count (`n = 18`) | Share |
|---|---|---|---|---:|---:|
| **Tier 1** | Official procurement/tender record, public audit, statutory or SEC filing, official gov/regents record | Eligible standalone anchor | Low commercial vendor bias; note political, IPO-narrative, or civil-service framing where relevant | **13** | `72.2%` |
| **Tier 2** | Primary engineering publication, official postmortem, intergovernmental / EC OSOR primary interview record, primary financial disclosure | Eligible anchor (prefer corroboration) | Moderate self-presentation, employer-branding, or founder/tool-promotion bias must be flagged explicitly | **5** | `27.8%` |
| **Tier 3** | Peer-reviewed academic case study (with DOI) | Eligible anchor or corroboration | Academic framing / access limits; still requires matching the target category's decision comparison | **0** | `0.0%` |
| **Tier 4** | Reputable journalism or trade press | **Corroboration only** — **strictly excluded as sole source** | Risk of unverified headlines, rounded savings figures, or secondary misreporting | **0** | `0.0%` |

**Mandatory bias annotation:** Even Tier 1 and Tier 2 sources required explicit notation of incentive bias—for example, vendor/tool self-promotion (`DMI-C4-01`), joint buyer-vendor press release targets, IPO/investor narratives, or executive framing of political pauses and reversals.

---

## 5. Inclusion and Exclusion Rules

### 5.1 Inclusion Criteria (All Required)

A candidate entered an eligible cohort only when it satisfied **all** of the following:
1. **Real organizational purchasing decision:** A named organization acted on an actual procurement, build, exit, replacement, substitution, or halt decision (not a hypothetical or survey).
2. **Exact category fit:** Documented direction and alternatives match the assigned category (e.g., Category 3 must pick a **higher-priced** bid; Category 5 must transition **from failed internal dev to commercial purchase**; Category 8 must involve **demonstrated economic value claims** countered by a real veto/constraint).
3. **Identifiable decision authority:** Board, executive, agency, regulator, council, procurement committee, or governance body can be identified (even where an individual executive name is not disclosed).
4. **Tier 1–3 primary anchor:** Verifiable via at least one Tier 1, Tier 2, or Tier 3 source; journalism or vendor marketing alone is disqualifying.
5. **Traceable verification:** Cited URLs retrieved and inspected live (or access-gated primary texts verified through authorized search/browse excerpts with explicit status tags).
6. **Non-duplication:** Represents a distinct organization and decision not already counted in another category or cohort.

### 5.2 Exclusion Rules (Logged Rejections Across Public Streams)

Each public research worker was required to document at least `2` investigated and rejected candidates with exact reasons, yielding **`14` logged excluded candidates** (`4` in `dmi-ws-a`, `4` in `dmi-ws-b`, `3` in `dmi-ws-c`, `3` in `dmi-ws-d`), plus additional screened-out leads noted inline (such as GAO `B-421714` skipped prior to formal selection due to WAF blocking preventing reconciliation of conflicting price text):

| Exclusion Reason Class | Operational Trigger | Logged Examples (`14` Total) |
|---|---|---|
| **Vendor / reseller marketing only** | Sole source is a competing vendor, reseller, or "Client Zero" product-promotion case study with unaudited savings | `EXC-01` (Loughborough/Novatech), `EXC-02` (Trusted Health/Retool), `EX-B-01` (Bombas & Rainbow Shops / Shopify), `EX-D-01` (IBM `AskHR`) |
| **Single-source PR / unverified contributor claims** | Viral social-media thread, AI-assembled Q&A, or undisclosed equity conflict without audited/primary corroboration | `EXC-04` (Itabus & Medicai / CTO Sync), `EX-D-02` (Dukaan `Lina` chatbot) |
| **Category direction mismatch / wrong mechanism** | Lowest bidder actually won; failed vendor ERP reverted to legacy in-house; contractor-led build moved to government marketplace | `EX-B-03` (USACE `B-420102.3`), Excluded C1 (Lidl `eLWIS`/SAP), Excluded C2 (USAF `ECSS`), Excluded C3 (Cover Oregon) |
| **Unexecuted / misreported pilot** | Media reported a full cancellation/switch that turned out to be a small aborted pilot with no license cancellation | `EX-B-02` (Danish Ministry of Digital Affairs) |
| **Missing required comparison / disputed net ROI** | Strong ROI case lacks documented alternative comparison, or negative/contested net ROI makes rollback rational rather than Category 8 | `EXC-03` (UPS `ORION`), `EX-D-03` (Retail self-checkout rollbacks) |
| **Opaque pricing + retrieval failure** | Losing bid price / weighting absent and direct primary PDF timed out or remained WAF-blocked, preventing figure reconciliation | `EX-B-04` (Australian Defence Land 400 Phase 3, `anao.gov.au` timeout) |

*Note on distribution:* `EXC-01`–`04` (`4`, `dmi-ws-a`), `EX-B-01`–`04` (`4`, `dmi-ws-b`), Excluded 1–3 (`3`, `dmi-ws-c`), and `EX-D-01`–`03` (`3`, `dmi-ws-d`) sum to exactly `14` logged excluded candidates.

---

## 6. Deduplication & Anti-Double-Counting Rules

Two strict rules prevented inflation of sample counts or pattern strength:

1. **Repeated reporting counts once:** Multiple press articles, blogs, follow-up audits, SEC filings, or retrospective reports covering the *same* underlying purchasing decision are consolidated into **one** case record—even when later reporting provides updates, reversals, or conflicting headline figures (which must be reconciled inside the record rather than split into two cases).
2. **One organization, one primary category slot:** An organization could not appear in two different categories across the cohort to avoid inflating apparent cross-category convergence. Two early cross-worker overlaps were caught during public coordination and deduplicated before compilation:
   - **U.S. Department of Veterans Affairs (`VistA` → `Cerner` / `Oracle Health`):** Initially selected independently by both `dmi-ws-a` (`DMI-C1-01`) and `dmi-ws-c` (`DMI-C5-01`). Retained **strictly once** as `DMI-C5-01` in Category 5; `dmi-ws-a` replaced `DMI-C1-01` with **UK DVLA (`PACT` exit → insourcing)**.
   - **State Government of Schleswig-Holstein:** Initially selected independently by both `dmi-ws-a` (`DMI-C2-02`) and `dmi-ws-b` (`DMI-C4-02`). Retained **strictly once** as `DMI-C4-02` in Category 4; `dmi-ws-a` replaced `DMI-C2-02` with **French Gendarmerie Nationale (`GendBuntu`)**.
3. **Private collision check (public vs. holdout):** The coordinator checked the `18` public organizations against the `6` privately curated holdout organizations inside a private step. **One colliding holdout entry was replaced** privately without disclosing its identity, category, country, or industry to any public worker or repository file.

---

## 7. Standardized 19-Field Case Extraction Schema

Every eligible public case in `public-case-register.md` was extracted using the same **`19`-field schema** *(note: the earliest brief text in `dmi-ws-a` contained a header typo stating "18 fields" before enumerating items `1`–`19`; all 4 workers and all `18` compiled public records contain the complete `19` fields)*:

| # | Field Name | Required Content & Discipline |
|---:|---|---|
| 1 | **Public source URL(s) and publication date** | Exact URLs, dates, and live verification method/status tag |
| 2 | **Source quality tier** | `Tier 1`–`Tier 4` assignment plus explicit vendor, PR, IPO, or political bias risks |
| 3 | **Industry and organizational context** | Sector, org type, geography, and approximate scale/headcount/revenue where documented |
| 4 | **Decision date** | Exact date or stated period (multi-stage decisions logged sequentially; `UNKNOWN` if unstated) |
| 5 | **Available alternatives** | Options actually documented as evaluated (marking unconfirmed alternatives explicitly) |
| 6 | **Actual decision** | Outcome executed, scope, completion status, and any subsequent reversal/walk-back |
| 7 | **Identified decision authority** | Governing body, committee, executive role, or statutory authority |
| 8 | **Documented decision criteria** | Stated evaluation metrics, scoring weights, constraints, or mandates |
| 9 | **Financial considerations** | **Documented figures only** with currency and period; `Not publicly disclosed` if absent |
| 10 | **Switching and implementation costs** | Direct/indirect transition spend, parallel runs, staffing, certification, downtime, and lock-in friction |
| 11 | **Organizational incentives** | Political, reputational, career, budget, regulatory, labor, or strategic incentives affecting actors |
| 12 | **Risk and accountability** | Who bears legal, operational, customer, safety, or public blame if the choice fails |
| 13 | **Stated reasons** | Direct claims or official rationales given by decision-makers |
| 14 | **Independently supported explanations** | **Strict split:** documented verifiable facts listed separately from analytical inference |
| 15 | **Alternative explanations** | Plausible confounding, rational, counterfactual, or omitted-variable accounts |
| 16 | **Missing evidence** | Key undisclosed prices, internal memos, counterfactual bids, or long-term outcomes |
| 17 | **Potentially transferable decision rule** | Bounded hypothesis derived from the case (never framed as universal law) |
| 18 | **Conditions under which that rule fails** | Explicit boundary conditions, reversals, or environments where the rule breaks down |
| 19 | **Evidence strength and limitations** | Rating (`Strong` / `Moderate–Strong` / `Moderate` / `Limited`) and concise caveats |

---

## 8. Fact-vs.-Inference & Financial Discipline Standard

To prevent conflating narrative claims with verified facts, workers followed five enforceable rules:

1. **Zero invented values:** Never estimate, extrapolate, or synthesize undisclosed contract prices, savings, headcounts, or ROI figures. Missing quantities must read `Not publicly disclosed`.
2. **Explicit currency and time horizon:** Every monetary figure must carry currency and period (e.g., annual vs. multi-year vs. one-time vs. cumulative). Ambiguous claims (such as press turning an undated multi-year avoided renewal into an "annual" figure) must be flagged verbatim.
3. **Preserve discrepancies instead of smoothing:** When two credible sources conflict on a date, headcount, or dollar figure, report **both** values and their sources rather than averaging them or picking the most dramatic number.
4. **Hard split in Field 14:** Every case explicitly separates **Documented facts** (directly verified inside primary records) from **Analytical inference** (causal or structural interpretation by the researcher).
5. **Distinguish stated intent from realized outcome:** Press announcements, targets, and pilot launches are never logged as completed substitutions or realized savings without subsequent filings, audits, or operational receipts.

**Evidence-strength distribution (`18` public cases):**

| Evidence Strength | Criteria Summary | Public Count | Share |
|---|---|---:|---:|
| **Strong** | Anchored by Tier 1 statutory/audit/procurement/SEC records with verified outcome or bid-score detail | `10` | `55.6%` |
| **Moderate–Strong** | Strong Tier 1 anchor on core decision, tempered by partial disclosure, mixed outcome evidence, or secondary gaps *(includes `DMI-C7-01`: Strong on customer-service substitution / Limited on SaaS replacement)* | `4` | `22.2%` |
| **Moderate** | Tier 2 primary engineering/intergovernmental anchor with missing financial totals, unconfirmed post-cutoff receipts, or unpublished consultant reports | `4` | `22.2%` |
| **Limited** | Only partial/contested public record available on a sub-claim *(not used as sole rating for any of the 18 public cases; applied as sub-claim qualifier on `DMI-C7-01` SaaS remarks)* | `0` *(sub-claim only)* | `0.0%` |

---

## 9. URL Audit & Verification Procedure

Two complementary verification layers were used on `2026-12-30`:

1. **Worker-level live inspection (content check):** Because outbound `curl` from worker shells can be restricted or blocked by bot defenses, workers verified cited pages live via `google:browse` (retrieving full page or PDF text) and/or `google_search` (confirming indexed excerpts where automated browse returned access notices or truncation). Each citation was labeled with how it was verified (`LIVE browse`, `Search-snippet only`, access notice, or timeout).
2. **Automated coordinator URL sweep (`2026-12-30`):** All **`139` unique URLs** extracted across the `4` public workstream drafts (including excluded candidates) were programmatically checked for HTTP status:

| HTTP Outcome Category | Count (`n = 139`) | Share | Operational Interpretation |
|---|---:|---:|---|
| **Live `HTTP 2xx / 3xx`** | **104** | `74.8%` | Reachable live response. Includes `4` `sec.gov` filings re-tested with a compliant `User-Agent`, plus `newarkde.gov` and `thenextweb.com`. |
| **Automated WAF / bot-gate (`401` / `403` / `429`)** | **33** | `23.7%` | **Not dead links.** Official sites such as `gao.gov`, `parliament.uk`, `governor.ny.gov`, `mta.info`, and `osc.ny.gov` block automated script fetches while serving real users; workers browsed these directly via `google:browse` / search. |
| **Timeout (excluded-case PDF)** | **1** | `0.7%` | `anao.gov.au` PDF timed out; candidate (`EX-B-04`) was **excluded** rather than retained unverified. |
| **HTTP `404` (dead secondary link)** | **1** | `0.7%` | Secondary `zdnet.com` Munich Windows 10 link in `DMI-C6-03`; **retained only with an explicit dead-link warning**, while primary EU OSOR / RIS München links remain live. |

**Key audit rule:** Automated `HTTP 403` WAF blocks must **never** be misclassified as dead links (`404`), nor assumed verified without separate content inspection. A URL returning `404` cannot serve as a primary anchor; if kept as historical citation context for a secondary claim, it must carry an explicit dead-link tag alongside live primary anchors.

---

## 10. Cohort Separation Architecture & Residual Blindness Limitations

To protect the `6` private holdout cases from contaminating pattern discovery, counterexample catalogs, limitation analysis, or methodology proposals, collection and synthesis followed a **two-stream architecture**:

```mermaid
flowchart TD
    subgraph PUB["Public Research Stream (Shared Swarm Board)"]
        A["dmi-ws-a (Cat 1–2)"]
        B["dmi-ws-b (Cat 3–4)"]
        C["dmi-ws-c (Cat 5–6)"]
        D["dmi-ws-d (Cat 7–8)"]
    end

    subgraph PRIV["Holdout Stream (Isolated Non-Swarm Subagent)"]
        H["Holdout Curator (invoke_subagent)\nNo swarm board access"]
        HS["Private Storage Outside Repo\n6 holdout cases (25.0%)"]
        H --> HS
    end

    A & B & C & D -->|"Public cases only\n(VA & Schleswig-Holstein deduped)"| COORD["Single Coordinator Process\n(Private collision check:\n1 colliding holdout entry replaced)"]
    HS -.->|"Org-name collision check only\n(private, non-disclosing)"| COORD

    COORD --> REG["research/dmi01/public-case-register.md\n(18 public + 14 excluded; 0 holdout data)"]

    subgraph SYN["Downstream Synthesis Workers (ZERO Holdout Access)"]
        P["decision-patterns.md"]
        CX["counterexamples.md"]
        TL["transfer-limitations.md"]
        PR["proposed-method-improvements.md"]
        RM["research-method.md (this file)"]
    end

    REG --> P & CX & TL & PR & RM
```

### What Was Achieved

- **Public worker isolation from holdout:** All `4` public research workers operated strictly on the shared `/swarm` board collecting public cases only. None saw the holdout file or holdout identifiers.
- **Holdout curator isolation from swarm:** `1` holdout curator ran in a **separate non-swarm `invoke_subagent` conversation** with no access to the swarm board, writing strictly to private storage outside the repository.
- **Downstream author isolation:** The pattern synthesis, counterexamples, transfer/limitations, proposed-improvements, and methodology authors had **zero access** to the private holdout storage or any holdout case details.

### Honest Residual Limitations (Shared-Context Disclosure)

1. **Coordinator-level shared visibility (not cryptographic blindness):** Because a **single coordinator process** routed both streams—performing the private organization-collision check and replacing `1` colliding holdout entry without exposing it publicly—this study achieved **worker-level holdout separation**, **NOT** full end-to-end cryptographic or multi-party coordinator blindness.
2. **Inter-worker visibility among the 4 public collectors:** Because `dmi-ws-a` through `dmi-ws-d` posted summaries on a shared `/swarm` board, they were *not* mutually blind during late-stage replacement. That shared visibility improved deduplication speed (catching U.S. VA and Schleswig-Holstein immediately), but it slightly reduces independence compared with fully blinded parallel coders.
3. **Single-pass coding without formal inter-rater reliability:** Each public case was extracted by one worker and audited by the coordinator for completeness, overlap, and URL status, rather than independently double-coded by two blind raters (so no Cohen's `κ` is reported).
4. **No automated leakage proof beyond policy/review:** Separation between repository artifacts and private holdout storage rests on process boundaries and audit inspection of repo outputs rather than cryptographic access controls.

---

## 11. Future Holdout-Evaluation Protocol

The `6` private holdout cases exist solely to test whether any candidate Business Foresight methodology change derived from the `18` public cases generalizes out-of-sample. **Do not inspect or use holdout cases while drafting or refining proposals.** When a future evaluation run is authorized, follow these steps:

1. **Freeze candidates before unblinding:** Commit and freeze the exact baseline runtime (`v1.2.0`) and candidate revision(s) (`v1.2.x` / `v1.3` experimental prompts), along with a written scoring rubric and pass/fail thresholds, *before* opening the holdout file.
2. **Sanitize prompts to prevent hindsight leakage:** Strip post-decision outcomes from each holdout case brief during prospective decision assessment; supply only pre-decision facts, verified numbers, constraints, and decision authority so the evaluator cannot recite known outcomes.
3. **Use an independent blind evaluator:** Run baseline and candidate versions in fresh, isolated conversations (separate from the proposal authors) with no reference to `public-case-register.md`, `decision-patterns.md`, or `counterexamples.md`, and blind the scorer to which output came from baseline vs. candidate.
4. **Pre-defined comparison dimensions:** Score both baseline and candidate identically on:
   - *Factual grounding & numeric restraint* (zero fabricated numbers; proper `UNKNOWN` / missing-evidence flags)
   - *Alternative & constraint detection* (catching binding non-price criteria, accountability asymmetry, governance/political vetoes, or capability crossovers)
   - *Bias / source-quality discrimination* (flagging vendor/PR/self-presentation bias and stated-vs-realized gaps)
   - *Calibration & boundary respect* (avoiding overbroad "always build / always buy / always OSS / always AI" heuristics)
   - *Decision usefulness & conciseness* (bounded next step within runtime word budget)
5. **Strict anti-overfitting gate:** Evaluate the `6` holdout cases **once** per frozen candidate revision. Any proposal that improves public-cohort fit while degrading holdout calibration, inflating word count without diagnostic gain, or triggering overconfident verdicts should be **rejected or deferred**, not patched by peeking at holdout failures and re-testing on the same `6` cases.
6. **Small-sample caveat (`n = 6`):** With only `6` holdout cases, evaluation results provide **directional falsification checks**, *not* statistically powered proof of universal accuracy. Pair holdout testing with unseen synthetic adversarial scenarios before promoting any major runtime change.
7. **Post-evaluation lifecycle:** Once holdout case identities or failure modes are read by proposal authors during error analysis, mark those cases as **unblinded / retired** from future holdout evaluation and curate a fresh private holdout set before the next methodology cycle.

---

## 12. Repository Scope & Reproducibility Check

- **Public outputs in `research/dmi01/`:** `public-case-register.md`, `research-method.md` (this file), and companion public-only analyses (`decision-patterns.md`, `counterexamples.md`, `transfer-limitations.md`, `proposed-method-improvements.md`).
- **Private holdout data:** Zero holdout files, identifiers, categories, countries, industries, or excerpts exist inside the repository.
- **Local environment paths:** Stripped from repository-facing methodology documentation.
- **Runtime skill state:** Untouched (`1.2.0` unchanged). All methodology proposals remain strictly research-only pending independent review and holdout evaluation.
