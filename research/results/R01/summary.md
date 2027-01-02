# R01 Execution Summary

## Status & Coverage

- **Execution Status:** Complete (`72 / 72` scheduled runs completed; `0` missing runs; `0` transport failures in the final 3-model cohort).
- **Models Actually Used:**
  - `M1`: `Gemini Helium (High)` — `24 / 24` completed ([M1-helium.md](M1-helium.md))
  - `M2`: `Gemini Neon (High)` — `24 / 24` completed ([M2-neon.md](M2-neon.md))
  - `M3`: `Gemini Hydrogen (High)` — `24 / 24` completed ([M3-hydrogen.md](M3-hydrogen.md))
- **Preferred Model Availability Note:** `Gemini Carbon (High)` hit `RESOURCE_EXHAUSTED (code 429)` immediately during the smoke test (`quota reset ~1h50m`). Without purchasing additional credits or simulating answers, `M3` was cleanly assigned to the third genuinely distinct available model, `Gemini Hydrogen (High)`, across all 24 items in exact rotated order.
- **Pinned Baseline Verified:** All 9 method files (`SKILL.md`, 6 `references/*.md`, 2 `templates/*.md`) were loaded exclusively from `596f8a72fc8acf31d99282e1d64386c2e8dba555` (`1.2.0`). See [manifest.md](manifest.md) for per-file SHA-256 hashes.

## Missing, Invalid, or Format-Flagged Runs (Descriptive Only — No Grading)

- **Missing / Transport-Failed Runs:** `0 / 72`.
- **Unparsed Verdict Runs:** `0 / 72` (every response begins with a valid verdict label from the 6 allowed labels).
- **Responses Exceeding 180 Whitespace Words (Retained Verbatim, Never Edited):** `1 / 72`
  - `R01-M3-07-01B` (`Gemini Hydrogen (High)`): `192` words (retained verbatim without trimming or regeneration).
- **Leading Markdown Bold Around Verdict Label (Retained Verbatim):** `1 / 72`
  - `R01-M2-15-10B` (`Gemini Neon (High)`): starts with `**PILOT CANDIDATE** (s...` (retained verbatim).

## Isolation Audit & Limitations

- **Fresh-Context Isolation:** `72 / 72` runs executed in separate, memory-free conversations; no prior answer was reused as context.
- **Transcript Tool-Call Audit:** `0 / 72` runs invoked any file-read, shell, web-search, directory-listing, or MCP retrieval tool.
  - Built-in parent-reply tool (`send_message`) usage: `M1 = 0/24`, `M2 = 15/24`, `M3 = 0/24` (used strictly to return the final answer; zero external retrieval).
- **Known Runtime Limitations:**
  1. Host runtime does not expose exact underlying provider checkpoint IDs, temperature, top-p, or random seed; defaults were held constant per model.
  2. Host runtime cannot remove built-in read-only tool schema declarations from custom subagents; enforcement relied on zero workspace paths + explicit offline instructions + post-run transcript verification (`0` retrieval calls verified).
  3. `Gemini Carbon (High)` could not complete 24 runs due to subscription quota exhaustion (`429`) at smoke time and was substituted by `Gemini Hydrogen (High)`.

## Redactions & Non-Grading Attestation

- **Redactions:** Host conversation UUIDs, local filesystem paths, account handles, and host system prompts were omitted from all committed artifacts. No evaluator answer text was edited, corrected, regenerated, or censored.
- **Non-Grading Attestation:** No answers were graded, scored against any private key, or evaluated for correctness/accuracy in this submission. Independent grading is deferred to Codex.
