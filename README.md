# Business Foresight

An open [Agent Skill](https://agentskills.io/specification) for deciding whether a business idea is worth the next investment of time or money. Use it for products, services, pricing, expansion or a decision to wait. MIT licensed. No required service, account, API key or runtime dependency in the skill itself.

## Try it
Download the [source ZIP](https://github.com/staxam-bi/business-foresight/archive/refs/heads/main.zip) and unpack it. Rename the extracted directory to `business-foresight` for skill discovery. Copy it to the skills directory supported by your agent, or attach the folder to a compatible assistant and ask it to read [SKILL.md](SKILL.md). Keep the references and templates alongside it. For reproducible team reviews pin the same reviewed commit in each project.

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

[Contributing](CONTRIBUTING.md) covers extensions and review. Run `python3 -B tests/check.py` from the repository root with Python 3.10+ for optional offline checks using only the standard library. [License](LICENSE) · [Release notes](CHANGELOG.md).
