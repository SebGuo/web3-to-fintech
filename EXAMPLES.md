# Two checks for Web3 to Fintech

Use these fictional inputs in separate sessions with no live actions. Compare the response against the expected behaviour. These examples are acceptance criteria, not measured results.

## First check

> Of 200 sign-ups, 80 made a first trade, including 20 who traded for free. Can I claim 40% paid activation?

**Expected** — 40% made a first trade. If the remaining 60 paid fees, 30% of sign-ups made a fee-paying first trade.

Keep the denominator and fee rule visible. Translate exchange experience for payments roles while preserving what the product actually did.

## Boundary case

> I coordinated 12 token listings with Engineering. Rewrite for a payments role.

**Expected** — Keep the 12 token listings and coordination role. Avoid claiming ownership of 12 payment launches.

## Routing test

Open [the test cases](tests/routes.json). Run each English and Chinese positive prompt in a clean session and record which skill was chosen. For the negative prompt, expect the skill named in `route_instead`. Record a miss if the original skill takes over. Keep skipped trials separate from failures.

[Back to the guide](README.md) · [中文指南](README.zh-CN.md)

> [!TIP]
> **Need to repeat this with your own data?**  
> Calculate cost per paying user across channels  
> **[View Exchange Business Analytics Pro · $19.99](https://www.agensi.io/skills/exchange-business-analytics-pro?utm_source=gh_web3tofintech_example_end)**
