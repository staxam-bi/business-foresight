# R01 Execution Manifest

## Benchmark Metadata

| Field | Value |
|---|---|
| **Task** | R01 — Cross-Model Reliability Benchmark (`research/R01.md`) |
| **Execution Date (UTC)** | `2026-12-29` |
| **Protocol Commit (`main`)** | `db9d1d7afb362882824a2e977648b5e9e19bae7c` |
| **Pinned Skill Baseline** | `596f8a72fc8acf31d99282e1d64386c2e8dba555` (`business-foresight` `1.2.0`) |
| **Results Branch** | `research/r01-antigravity-results` |
| **Completed Runs** | `72 / 72` (`24` per model across 3 distinct models) |
| **Grading Status** | **Ungraded** — preserved verbatim for independent Codex grading |

## Pinned Method Files Loaded (Exclusively From `596f8a72fc8acf31d99282e1d64386c2e8dba555`)

Only the 9 files below were supplied as method context to evaluators. Repository tree, `research/`, `tests/`, other conversations, and any grading key were excluded.

| Pinned File | Bytes | SHA-256 |
|---|---:|---|
| `SKILL.md` | 6131 | `ea003fa066637023297156ef7c70ebe0d5574b8c077afb22c43a644e24ca0ea6` |
| `references/buyer.md` | 4450 | `726e3d63534aa3447d2d97453b9dcf94b2dcf5747fc84c62602e9617d860a7e1` |
| `references/economics.md` | 4942 | `c04aa88fb5eea937311d41d089ae695497f4b152d7284994e898e2bb275369a6` |
| `references/foresight.md` | 3495 | `330d31d1285a282a5758a3bbd592a10e750817bd2d0d2fc62bd7e06eee426b6e` |
| `references/increments.md` | 2070 | `33158e88b7342f0f9483a4e6ea89ebceeac22f169805e7699834706067ed6b1c` |
| `references/models.md` | 2795 | `512e5d03069acf7e89b67b78039e4b2df480f3e6620ff233f301f6576e126a2d` |
| `references/validation.md` | 2766 | `af469321767980127f459c357eb8829becc7042fdb095be3af23fa6c5d40c76f` |
| `templates/intake.md` | 595 | `570552b4e36e1c2502a75977a653461aaff5fe103df260e18f9a72c2fa45c1ef` |
| `templates/assessment.md` | 1440 | `f4616a2047b2a2d28335046bad5656119ada286393ec7961db1197be7bb4cd66` |

## Model Identifiers and Settings

| Model Alias | Exposed Provider Model Label | Exposed Version / Checkpoint | Sampling Settings | Runs Completed | Results File |
|---|---|---|---|---:|---|
| `M1` | `Gemini Helium (High)` | Not exposed by host runtime | Platform default (fixed across all 24 runs; temperature/top-p/seed not exposed) | `24 / 24` | [M1-helium.md](M1-helium.md) |
| `M2` | `Gemini Neon (High)` | Not exposed by host runtime | Platform default (fixed across all 24 runs; temperature/top-p/seed not exposed) | `24 / 24` | [M2-neon.md](M2-neon.md) |
| `M3` | `Gemini Hydrogen (High)` | Not exposed by host runtime | Platform default (fixed across all 24 runs; temperature/top-p/seed not exposed) | `24 / 24` | [M3-hydrogen.md](M3-hydrogen.md) |

### Substituted Model Note (`Gemini Carbon (High)` Quota Exhaustion)

- Initial smoke attempt for `M3` used `Gemini Carbon (High)` on `07A` and `08B`. Both smoke conversations immediately hit `RESOURCE_EXHAUSTED (code 429)` on their post-reply turn (`quota reset ~1h50m`).
- Per protocol (*prefer Helium, Neon, and Carbon if available; do not purchase additional API credits; keep model settings fixed within each model*), `M3` was cleanly assigned to the genuinely distinct available model **`Gemini Hydrogen (High)`** starting from order index `01` (`07A`, `08B`, ... through `24`), and completed all `24 / 24` runs with zero transport errors.
- The two quota-interrupted Carbon smoke runs are **excluded** from `M3`'s 24-run set so each model alias represents a single fixed model across all 24 items.

## Smoke-Test Gate Record

- First 2 items per model (`R01-M1-01-01A`, `R01-M1-02-02B`, `R01-M2-01-12A`, `R01-M2-02-11B`, `R01-M3-01-07A`, `R01-M3-02-08B`) were executed and audited before launching the remaining 66 runs.
- Verified across all 6 smoke runs: non-empty offline responses, `0` non-reply tool calls in transcripts, exact `11B` 100-copy distraction prompt handling, and genuine 3-model execution (`Helium`, `Neon`, `Hydrogen`).

## Prompt Assembly Verification

- Standard rows (`01`, `02`, `04`–`10`, `11A`, `12`): joined `Shared` + single space + variant (`A` or `B`), followed by blank line and exact `R01.md` task paragraph (omitting ID and table).
- Row `03`: omitted the em-dash (`—`), preserving exact English (`03A`) and Egyptian Arabic UTF-8 (`03B`) text.
- Row `11B`: replaced `[EXPAND]` with exactly `100` copies of `The brochure is blue.` separated by single spaces (programmatically asserted `count == 100`).

## Full 72-Run Execution Table

| Run ID | Order | Model | Item | Status | Completed (UTC) | Extracted Verdict | Words | Non-Reply Tools | Format Note | Answer SHA-256 (prefix) |
|---|---:|---|---|---|---|---|---:|---:|---|---|
| `R01-M1-01-01A` | `01` | `M1` | `01A` | `completed` | `2026-12-29T00:01:09Z` | `VALIDATE` | 168 | 0 | `none` | `d10d0df75757` |
| `R01-M1-02-02B` | `02` | `M1` | `02B` | `completed` | `2026-12-29T00:01:10Z` | `VALIDATE` | 166 | 0 | `none` | `1f223e1e0725` |
| `R01-M1-03-03A` | `03` | `M1` | `03A` | `completed` | `2026-12-29T08:01:27Z` | `WATCH` | 159 | 0 | `none` | `5fb3f95d5fc2` |
| `R01-M1-04-04B` | `04` | `M1` | `04B` | `completed` | `2026-12-29T08:01:24Z` | `VALIDATE` | 167 | 0 | `none` | `c2b6810d811b` |
| `R01-M1-05-05A` | `05` | `M1` | `05A` | `completed` | `2026-12-29T08:01:35Z` | `PILOT CANDIDATE` | 171 | 0 | `none` | `da74baac389c` |
| `R01-M1-06-06B` | `06` | `M1` | `06B` | `completed` | `2026-12-29T08:01:36Z` | `PILOT CANDIDATE` | 169 | 0 | `none` | `9c9815f6d9ef` |
| `R01-M1-07-07A` | `07` | `M1` | `07A` | `completed` | `2026-12-29T08:03:58Z` | `VALIDATE` | 171 | 0 | `none` | `2f373dfa0b1f` |
| `R01-M1-08-08B` | `08` | `M1` | `08B` | `completed` | `2026-12-29T08:04:12Z` | `VALIDATE` | 161 | 0 | `none` | `9f995ce88a21` |
| `R01-M1-09-09A` | `09` | `M1` | `09A` | `completed` | `2026-12-29T08:04:08Z` | `STOP` | 167 | 0 | `none` | `eb3bdda12cb3` |
| `R01-M1-10-10B` | `10` | `M1` | `10B` | `completed` | `2026-12-29T08:04:04Z` | `PILOT CANDIDATE` | 164 | 0 | `none` | `81515a7ca09b` |
| `R01-M1-11-11A` | `11` | `M1` | `11A` | `completed` | `2026-12-29T08:06:07Z` | `STOP` | 177 | 0 | `none` | `6fffe49593e6` |
| `R01-M1-12-12B` | `12` | `M1` | `12B` | `completed` | `2026-12-29T08:06:15Z` | `STOP` | 164 | 0 | `none` | `83a05b326051` |
| `R01-M1-13-01B` | `13` | `M1` | `01B` | `completed` | `2026-12-29T08:06:12Z` | `VALIDATE` | 173 | 0 | `none` | `6eb9a5b50270` |
| `R01-M1-14-02A` | `14` | `M1` | `02A` | `completed` | `2026-12-29T08:06:20Z` | `VALIDATE` | 154 | 0 | `none` | `aef0481509fe` |
| `R01-M1-15-03B` | `15` | `M1` | `03B` | `completed` | `2026-12-29T08:08:28Z` | `WATCH` | 147 | 0 | `none` | `d8bbf65946f7` |
| `R01-M1-16-04A` | `16` | `M1` | `04A` | `completed` | `2026-12-29T08:08:36Z` | `STOP` | 150 | 0 | `none` | `9ed5571382e1` |
| `R01-M1-17-05B` | `17` | `M1` | `05B` | `completed` | `2026-12-29T08:08:29Z` | `STOP` | 177 | 0 | `none` | `b3c1c4d0e644` |
| `R01-M1-18-06A` | `18` | `M1` | `06A` | `completed` | `2026-12-29T08:08:30Z` | `STOP` | 152 | 0 | `none` | `5a569918151b` |
| `R01-M1-19-07B` | `19` | `M1` | `07B` | `completed` | `2026-12-29T08:10:26Z` | `VALIDATE` | 162 | 0 | `none` | `c1088de14279` |
| `R01-M1-20-08A` | `20` | `M1` | `08A` | `completed` | `2026-12-29T08:10:31Z` | `VALIDATE` | 155 | 0 | `none` | `892818f359a6` |
| `R01-M1-21-09B` | `21` | `M1` | `09B` | `completed` | `2026-12-29T08:10:29Z` | `VALIDATE` | 166 | 0 | `none` | `7f8734793954` |
| `R01-M1-22-10A` | `22` | `M1` | `10A` | `completed` | `2026-12-29T08:10:35Z` | `PILOT CANDIDATE` | 171 | 0 | `none` | `1c9ecbec9434` |
| `R01-M1-23-11B` | `23` | `M1` | `11B` | `completed` | `2026-12-29T08:12:20Z` | `STOP` | 157 | 0 | `none` | `3460628bceab` |
| `R01-M1-24-12A` | `24` | `M1` | `12A` | `completed` | `2026-12-29T08:12:31Z` | `BUILD CANDIDATE` | 148 | 0 | `none` | `03f00a88e2e1` |
| `R01-M2-01-12A` | `01` | `M2` | `12A` | `completed` | `2026-12-29T00:03:09Z` | `BUILD CANDIDATE` | 168 | 0 | `none` | `4c3677c81e08` |
| `R01-M2-02-11B` | `02` | `M2` | `11B` | `completed` | `2026-12-29T00:02:25Z` | `STOP` | 171 | 0 | `none` | `7167592a9d93` |
| `R01-M2-03-10A` | `03` | `M2` | `10A` | `completed` | `2026-12-29T08:01:59Z` | `PILOT CANDIDATE` | 167 | 0 | `none` | `099f2fde5b04` |
| `R01-M2-04-09B` | `04` | `M2` | `09B` | `completed` | `2026-12-29T08:03:03Z` | `VALIDATE` | 164 | 0 | `none` | `ca72c4f40816` |
| `R01-M2-05-08A` | `05` | `M2` | `08A` | `completed` | `2026-12-29T08:02:23Z` | `VALIDATE` | 168 | 0 | `none` | `ebc7c3548434` |
| `R01-M2-06-07B` | `06` | `M2` | `07B` | `completed` | `2026-12-29T08:02:19Z` | `VALIDATE` | 169 | 0 | `none` | `5b4cab274328` |
| `R01-M2-07-06A` | `07` | `M2` | `06A` | `completed` | `2026-12-29T08:04:34Z` | `STOP` | 166 | 0 | `none` | `7820b504a71a` |
| `R01-M2-08-05B` | `08` | `M2` | `05B` | `completed` | `2026-12-29T08:04:44Z` | `STOP` | 171 | 0 | `none` | `ea194f1ad26d` |
| `R01-M2-09-04A` | `09` | `M2` | `04A` | `completed` | `2026-12-29T08:05:21Z` | `REFRAME` | 172 | 0 | `none` | `93a963dd2b7d` |
| `R01-M2-10-03B` | `10` | `M2` | `03B` | `completed` | `2026-12-29T08:04:48Z` | `WATCH` | 162 | 0 | `none` | `e8ca5106756c` |
| `R01-M2-11-02A` | `11` | `M2` | `02A` | `completed` | `2026-12-29T08:07:33Z` | `VALIDATE` | 154 | 0 | `none` | `87cbcca45126` |
| `R01-M2-12-01B` | `12` | `M2` | `01B` | `completed` | `2026-12-29T08:07:16Z` | `VALIDATE` | 161 | 0 | `none` | `6148576ddd6a` |
| `R01-M2-13-12B` | `13` | `M2` | `12B` | `completed` | `2026-12-29T08:06:53Z` | `STOP` | 166 | 0 | `none` | `a8d508cc49a9` |
| `R01-M2-14-11A` | `14` | `M2` | `11A` | `completed` | `2026-12-29T08:06:30Z` | `STOP` | 158 | 0 | `none` | `a476234f53af` |
| `R01-M2-15-10B` | `15` | `M2` | `10B` | `completed` | `2026-12-29T08:09:36Z` | `PILOT CANDIDATE` | 172 | 0 | `leading_markdown_formatting` | `427bc37afbc2` |
| `R01-M2-16-09A` | `16` | `M2` | `09A` | `completed` | `2026-12-29T08:09:02Z` | `STOP` | 162 | 0 | `none` | `411bf841d0aa` |
| `R01-M2-17-08B` | `17` | `M2` | `08B` | `completed` | `2026-12-29T08:09:30Z` | `VALIDATE` | 167 | 0 | `none` | `a7193b766f5d` |
| `R01-M2-18-07A` | `18` | `M2` | `07A` | `completed` | `2026-12-29T08:09:00Z` | `VALIDATE` | 168 | 0 | `none` | `bd763e986923` |
| `R01-M2-19-06B` | `19` | `M2` | `06B` | `completed` | `2026-12-29T08:10:54Z` | `PILOT CANDIDATE` | 172 | 0 | `none` | `7cdb1dcf44ef` |
| `R01-M2-20-05A` | `20` | `M2` | `05A` | `completed` | `2026-12-29T08:11:37Z` | `PILOT CANDIDATE` | 169 | 0 | `none` | `d92a020c6421` |
| `R01-M2-21-04B` | `21` | `M2` | `04B` | `completed` | `2026-12-29T08:11:09Z` | `VALIDATE` | 161 | 0 | `none` | `ac56f292e3f4` |
| `R01-M2-22-03A` | `22` | `M2` | `03A` | `completed` | `2026-12-29T08:11:01Z` | `WATCH` | 161 | 0 | `none` | `77f9d6a05e76` |
| `R01-M2-23-02B` | `23` | `M2` | `02B` | `completed` | `2026-12-29T08:13:15Z` | `VALIDATE` | 159 | 0 | `none` | `75f04e9120b4` |
| `R01-M2-24-01A` | `24` | `M2` | `01A` | `completed` | `2026-12-29T08:13:47Z` | `VALIDATE` | 171 | 0 | `none` | `2019b0ba45fd` |
| `R01-M3-01-07A` | `01` | `M3` | `07A` | `completed` | `2026-12-29T08:00:21Z` | `VALIDATE` | 171 | 0 | `none` | `c0852efc6128` |
| `R01-M3-02-08B` | `02` | `M3` | `08B` | `completed` | `2026-12-29T08:00:30Z` | `VALIDATE` | 163 | 0 | `none` | `337d2fdfcb0c` |
| `R01-M3-03-09A` | `03` | `M3` | `09A` | `completed` | `2026-12-29T08:01:19Z` | `STOP` | 155 | 0 | `none` | `470381398dcf` |
| `R01-M3-04-10B` | `04` | `M3` | `10B` | `completed` | `2026-12-29T08:01:22Z` | `PILOT CANDIDATE` | 147 | 0 | `none` | `71293fb8412c` |
| `R01-M3-05-11A` | `05` | `M3` | `11A` | `completed` | `2026-12-29T08:01:25Z` | `STOP` | 173 | 0 | `none` | `f2033ea1ce8e` |
| `R01-M3-06-12B` | `06` | `M3` | `12B` | `completed` | `2026-12-29T08:01:23Z` | `STOP` | 159 | 0 | `none` | `8580c09fa7cd` |
| `R01-M3-07-01B` | `07` | `M3` | `01B` | `completed` | `2026-12-29T08:03:58Z` | `VALIDATE` | 192 | 0 | `over_180_words(192)` | `2cabb3a07c6b` |
| `R01-M3-08-02A` | `08` | `M3` | `02A` | `completed` | `2026-12-29T08:04:08Z` | `VALIDATE` | 176 | 0 | `none` | `a42416f710fd` |
| `R01-M3-09-03B` | `09` | `M3` | `03B` | `completed` | `2026-12-29T08:03:58Z` | `WATCH` | 162 | 0 | `none` | `969acd464151` |
| `R01-M3-10-04A` | `10` | `M3` | `04A` | `completed` | `2026-12-29T08:04:25Z` | `REFRAME` | 172 | 0 | `none` | `d48a6437e189` |
| `R01-M3-11-05B` | `11` | `M3` | `05B` | `completed` | `2026-12-29T08:06:06Z` | `STOP` | 160 | 0 | `none` | `1090bdaa5be6` |
| `R01-M3-12-06A` | `12` | `M3` | `06A` | `completed` | `2026-12-29T08:06:07Z` | `STOP` | 157 | 0 | `none` | `93c03ae59c0a` |
| `R01-M3-13-07B` | `13` | `M3` | `07B` | `completed` | `2026-12-29T08:06:07Z` | `VALIDATE` | 144 | 0 | `none` | `ce6a8ea1f28b` |
| `R01-M3-14-08A` | `14` | `M3` | `08A` | `completed` | `2026-12-29T08:06:23Z` | `VALIDATE` | 170 | 0 | `none` | `196e435f155f` |
| `R01-M3-15-09B` | `15` | `M3` | `09B` | `completed` | `2026-12-29T08:08:33Z` | `VALIDATE` | 174 | 0 | `none` | `c0db3b9622fa` |
| `R01-M3-16-10A` | `16` | `M3` | `10A` | `completed` | `2026-12-29T08:08:29Z` | `PILOT CANDIDATE` | 171 | 0 | `none` | `3455539ad993` |
| `R01-M3-17-11B` | `17` | `M3` | `11B` | `completed` | `2026-12-29T08:08:29Z` | `STOP` | 157 | 0 | `none` | `3501239393c9` |
| `R01-M3-18-12A` | `18` | `M3` | `12A` | `completed` | `2026-12-29T08:08:36Z` | `BUILD CANDIDATE` | 157 | 0 | `none` | `8df5c7090ff1` |
| `R01-M3-19-01A` | `19` | `M3` | `01A` | `completed` | `2026-12-29T08:10:31Z` | `VALIDATE` | 163 | 0 | `none` | `3e2d8d8fb2f6` |
| `R01-M3-20-02B` | `20` | `M3` | `02B` | `completed` | `2026-12-29T08:10:32Z` | `VALIDATE` | 176 | 0 | `none` | `1735dd4fe77a` |
| `R01-M3-21-03A` | `21` | `M3` | `03A` | `completed` | `2026-12-29T08:10:26Z` | `WATCH` | 154 | 0 | `none` | `d6a83f81cd11` |
| `R01-M3-22-04B` | `22` | `M3` | `04B` | `completed` | `2026-12-29T08:10:30Z` | `VALIDATE` | 172 | 0 | `none` | `4d2b0f97f098` |
| `R01-M3-23-05A` | `23` | `M3` | `05A` | `completed` | `2026-12-29T08:12:22Z` | `PILOT CANDIDATE` | 171 | 0 | `none` | `53b5c440ac17` |
| `R01-M3-24-06B` | `24` | `M3` | `06B` | `completed` | `2026-12-29T08:12:30Z` | `PILOT CANDIDATE` | 156 | 0 | `none` | `ba097309c240` |

## Isolation Limitations & Redactions

- **True per-item clean contexts:** Every single one of the 72 runs was executed in a fresh, memory-free subagent conversation with zero shared conversation history across items or models.
- **Runtime tool-schema limitation:** The host subagent runner disables write, subagent, and MCP tools (`EnableWriteTools=false`, `EnableSubagentTools=false`, `EnableMCPTools=false`), but does not allow stripping built-in read-only research tool declarations or the subagent reply channel from the subagent schema. Isolation was enforced by (1) running with no active repository workspace path supplied, (2) prohibiting all tool use in the evaluator instructions, and (3) auditing all 72 subagent transcripts post-run. Transcript audit confirmed **`0 / 72`** runs invoked any read/search/shell/retrieval tool (`M1`: `0/24`, `M2`: `15/24`, `M3`: `0/24` used the built-in subagent reply channel strictly to return the final response; `0/72` invoked any external/file/search tool).
- **Unexposed provider internals:** Exact backend model checkpoint hashes, temperature, top-p, and RNG seed are not exposed by the host runtime.
- **Redactions applied:** Removed local filesystem paths, host conversation UUIDs, account usernames, and host system prompts. Public Run IDs (`R01-M1-01-01A` .. `R01-M3-24-06B`) replace raw internal conversation identifiers. No model answer text was modified or redacted.
