# Business Foresight

An open [Agent Skill](https://agentskills.io/specification) for deciding whether a business idea is worth the next investment of time or money. Use it for products, services, pricing, expansion or a decision to wait. MIT licensed. No required service, account, API key or runtime dependency in the skill itself.

## Install from GitHub

Use Node.js 22.20+ and Git. From the project directory, choose one command. The [Vercel CLI](https://github.com/vercel-labs/skills) runs via npm and fetches this repository. No separate STAXAM npm package is required.

```sh
# Codex
npx skills@1.12.2 add staxam-bi/business-foresight --skill business-foresight -a codex

# Claude Code
npx skills@1.12.2 add staxam-bi/business-foresight --skill business-foresight -a claude-code
```

Append `-g` for a user-wide installation. Check with `npx skills@1.12.2 list` (add `-g` for global). Reopen the agent and try the fictional prompt below. The CLI version is pinned. The commands fetch the current default branch.

**Trust boundary.** npx runs third-party software. The CLI documents anonymous telemetry and security audit requests. To disable both before running it, use `export DISABLE_TELEMETRY=1` in Bash or `$env:DISABLE_TELEMETRY="1"` in PowerShell. npm and GitHub still receive network requests. Review changes before updating.

### Git-only option

For a reviewed snapshot without npm, clone into a fresh directory, inspect the files and copy only SKILL.md, LICENSE, references and templates into the agent's business-foresight folder. Use a different reviewed commit for a newer version.

```sh
git clone https://github.com/staxam-bi/business-foresight.git
git -C business-foresight checkout --detach 1cb3fa3cf3607bedb794eb237815ad7c0df6c0cc
```

## Try it
Alternatively, download the [source ZIP](https://github.com/staxam-bi/business-foresight/archive/refs/heads/main.zip) and unpack it. Rename the extracted directory to `business-foresight` for skill discovery. Copy it to the skills directory supported by your agent, or attach the folder to a compatible assistant and ask it to read [SKILL.md](SKILL.md). Keep the references and templates alongside it. For reproducible team reviews pin the same reviewed commit in each project.

> Use business-foresight offline. A repair shop is considering prepaid maintenance visits. It can handle eight additional visits each month. Compare a service plan, individual bookings and no change. Show the assumptions that would reverse your decision.

Start with a sentence or use the [optional intake](templates/intake.md). Ask for a quick screen, full assessment, comparison or opportunity discovery. The agent should explain the verdict, evidence limits, breakpoints and cheapest useful next test. See [synthetic scenarios](tests/scenarios.md) and the [report format](templates/assessment.md).

## What's included
- Buyer behavior, alternatives, distribution and comparable pricing
- Scenario analysis, platform risk, demand and budget shocks
- Unit economics, cash timing, support and operating capacity
- Staged tests, counterevidence and decision rules

The method supports judgment under uncertainty. It has no calibrated success probability. Check local obligations and material figures independently. Host behavior varies. Use synthetic examples first.

## Privacy and contribution
The skill is Markdown. It has no telemetry, remote instructions, submission endpoint or access to your assessment. Your agent provider may process inputs. Read [privacy](PRIVACY.md) before sharing anything. Never file a real case here.

[Report a method error](https://github.com/staxam-bi/business-foresight/issues/new?template=method.yml) voluntarily with an invented example. Your GitHub identity and text will be public.

[Contributing](CONTRIBUTING.md) covers extensions and review. Run `python3 -B tests/check.py` from the repository root with Python 3.10+ for optional offline checks using only the standard library. [License](LICENSE) · [Release notes](CHANGELOG.md).
