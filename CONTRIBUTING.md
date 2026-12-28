# Improving the method
People and authorized agents can propose changes through a branch or fork and pull request. Keep project-specific profiles, evidence and outcomes outside the repository. Start from the current main branch. Verify the target repository and review the entire staged diff. Use synthetic examples only, including in commit messages.

1. Describe the decision error and a counterexample. Add a regression fixture before changing a rule.
2. Keep the entry point short. Put an optional industry module in references with its activation condition and fallback for missing inputs. Link it from SKILL.md. Never make one sector's economics universal.
3. Run python3 -B tests/check.py and exercise the affected scenarios manually in a clean context. Record failures as well as passes. Distinguish model trials from mechanical checks.
4. Update metadata.version and CHANGELOG.md for a release. Use major for incompatible verdict semantics, minor for compatible capabilities and patch for clarifications or fixes.
5. Request maintainer review of privacy, evidence, calculations and compatibility. No case collection, remote code, analytics, confidential fixtures or silent changes to existing verdicts. Submit only material you can share under MIT.

Consumers should pin a reviewed commit and retest before upgrading. Changes to local copies do not update upstream. Maintain a private decision log separately.

## From feedback to a regression test

Use only voluntarily submitted fictional examples. Skip private disclosures and avoid quoting them. Reproduce the error on a clean version without showing the expected answer. Invent a second case from a different domain and a control that changes one decisive fact. For example, compare two classes sharing a room with two that must rent separately. Record expected and observed reasoning, arithmetic, verdict and next action separately. A correct verdict can hide double counting.

Compare the same inputs before and after a fix. Keep a counterexample where the old rule worked. If results vary or evidence is missing, mark the finding inconclusive. Count duplicate reports once. Voluntary reports cannot estimate market demand or population accuracy. Propose a focused PR with synthetic tests and limitations. Keep assessment data out of all issues, branches and logs.

For historical or prospective evaluation, follow the [backtesting protocol](tests/backtesting.md). Keep real cases outside the public repository.
