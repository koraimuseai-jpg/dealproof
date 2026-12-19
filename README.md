# DealProof — proof, not hype, for real sales

**DealProof is a working sale-verification system that runs entirely inside the free PC Grok app.** It reads the live "air" on X — organic replies and quotes from real shoppers — throws out affiliate pushes, deal bots, resale bait and engagement farming, then verifies every surviving candidate against the actual sales page (official store, real discount rate, deadline, stock) before scoring it with a published formula. **When nothing passes, it says so.** An honest "no candidates" is the product's signature, not a failure.

Built by a non-technical individual who designs systems with AI and verifies what the AI produces. Public sale information only; no personal data, ever.

## How it runs

Two entries — the twice-daily automations and a consultation at the reception bot — merge inside the Project, where the same two Skills always run in order: air-scan first, deal-check second. If nothing survives, the run ends with an honest "no qualifying candidates".

```mermaid
flowchart TB
    A["Entry A - Automations: scan X twice a day, noon and night"]
    B["Entry B - Ask the reception bot"]
    BOT["Reception bot: hears the request and shapes a consultation memo - reception only, no investigation"]
    MEMO["Consultation memo"]
    PROJ["DealProof Project: paste the memo into a new chat"]
    RULES["Project instructions: route the work, sk01 then sk02"]
    MERGE["Both entries merge in the Project"]
    S1["sk01 air-scan: collect candidates from live reactions on X, drop affiliate posts, templates and bots"]
    D1{"Any candidates left?"}
    NONE["No qualifying candidates - stated honestly, run ends"]
    S2["sk02 deal-check: verify price, discount rate, deadline and stock on the real sales page"]
    JPY["JPY price recovery in 3 steps: price-history service, Japanese storefronts, Japanese sale articles"]
    D2{"Discount rate confirmed as a number?"}
    NOSCORE["No score - a number is never guessed"]
    GATE{"Gate: verified deal, in stock, in time, authenticity 0.50 or more"}
    ZERO["Score 0"]
    SCORE["Score: 0 to 100 by the published formula"]
    NOTIFY["Notification: results arrive by email and in the app"]
    S3["sk03 digest-edit: Wednesday digest, slides and Markdown"]
    A --> MERGE
    B --> BOT --> MEMO --> PROJ --> RULES --> MERGE
    MERGE --> S1 --> D1
    D1 -->|none| NONE
    D1 -->|yes| S2
    S2 --> JPY --> D2
    D2 -->|no| NOSCORE
    D2 -->|yes| GATE
    GATE -->|fail| ZERO
    GATE -->|pass| SCORE
    SCORE --> NOTIFY
    SCORE --> S3
```

## Setup

Everything is set up inside the free PC Grok app: one Project, three Skills, one reception bot, three automations. The left lane is what the user does; the right lane is what Grok does with it.

```mermaid
flowchart TB
    subgraph USER["You do"]
        U0["Step 0 - Create one dedicated DealProof Project"]
        U1["Step 1 - Paste the Project instructions and save"]
        U2["Step 2 - Register the three Skills, full text pasted"]
        U3["Step 3 - Send one test consultation in a new Project chat"]
        U4["Step 4 - Create one reception bot, paste its description"]
        U5["Step 5 - Create the three automations"]
        U6["Step 6 - Run one full loop: bot, memo, scan, check, digest"]
        U0 --> U1 --> U2 --> U3 --> U4 --> U5 --> U6
    end
    subgraph GROK["Grok does"]
        G0["The Project becomes the workspace for all checks"]
        G1["Routes every memo in order: sk01 air-scan, then sk02 deal-check"]
        G2["sk01 air-scan, sk02 deal-check, sk03 digest-edit"]
        G3["Scans X and verifies on sales pages - or reports no qualifying candidates"]
        G4["Reception only: shapes consultations into memos, never investigates"]
        G5["Noon scan, night scan, Wednesday digest - instructions are self-contained"]
        G6["Scores and a digest come out, so the loop is proven"]
        G0 --> G1 --> G2 --> G3 --> G4 --> G5 --> G6
    end
    U0 -.-> G0
    U1 -.-> G1
    U2 -.-> G2
    U3 -.-> G3
    U4 -.-> G4
    U5 -.-> G5
    U6 -.-> G6
    U6 --> DONE["Setup complete"]
```

### What is already proven (measured, not claimed)

- **Running in production on the free plan.** Three automations — a noon scan, a night scan, and a Wednesday digest (JST) — have run daily since 2026-12-03. The system does not invent sales to fill the page.
- **Strict, but real deals pass.** The gate is deliberately hard — of 12 daily-scan notifications inspected, 10 honestly reported zero candidates. But it is not so strict that nothing gets through: on the night scan of 2026-12-07 it caught the Amazon Echo Time at 25% off, verified the yen price and the same-day 23:59 deadline on the sales page, and scored it 59.85. Remnant II on Steam at 90% off (score 54.62, deadline read correctly) passed the same way. Both discount rates were confirmed as numbers in JPY — no guessing.
- **A transparent score.** Every deal is scored 0–100 from reaction volume/naturalness, discount depth, urgency and authenticity, with hard gates (untrusted seller, out of stock, passed deadline, or too much spam signal = 0). The formula is in this repo (`scorer.py`) and reproduces the recorded scores: a worked example at exactly 56.49, and a live AirPods Pro 3 trial at 69.54 (9 replies, 98 quotes, naturalness 0.72, no spam flags, official storefront and deadline confirmed).
- **Only Grok can be the sensor.** Reading the live, organic reaction layer of X — replies, quotes, how natural the conversation is — is the one stage no other agent in my stack could do. That is why DealProof is built on Grok and only Grok: three Skills (air-scan, deal-check, digest-edit) inside a Project, Automations for the daily rhythm, and a reception Bot as the public front door.


### Built around Grok's measured limits

I mapped the free tier's walls by testing, then designed around each one: automations cannot read Project files, so every automation instruction is fully self-contained, generated from one rule file in the Project; Bots cannot use Skills or files, so investigation lives in the Project and the Bot only receives and organises consultations — its description field, which I verified actually steers its behaviour, carries its whole role; file "append" requests overwrite, so the rule is full-file rewrite; a fourth daily automation hit the free usage limit, so the cadence is two scans plus a weekly digest — and on 2026-12-17 the free plan's usage limit stopped Project chats outright during setup work (the reception Bot kept chatting), which is itself the clearest measure of a system actually being used to the edge of the free tier; and Grok's browser presents a US delivery location, so JPY prices are recovered in three steps (price-history services by ASIN, the same product's Japanese storefronts, prices quoted in Japanese media) — and if a discount still cannot be confirmed numerically, it is recorded as unconfirmed, never estimated.

### The next step needs Ultra

The verification engine is proven on the free plan. What it cannot do yet is become an app other people can open: building and publishing with Grok Build sits behind the paid wall I hit while testing Bots. With Ultra I would publish DealProof as a Grok Build app — the reception Bot as its live front door, connector-based price history, locale packs so the same verification adapts to each country's stores and currency, plus a taste profile (designed) that turns "I vaguely want something cheap" into a personal effective price. Same rule throughout: proof, not hype.

*Coordination and verification of this build were assisted by Muse; Grok is the system's irreplaceable sensor.*

### A note on language

DealProof is built for Japanese users. The Skills and Project instructions registered in the Grok app are in Japanese, and the weekly digest the system produces is written in Japanese. Everything in this repository is provided in English for review: the Skills and the Project instructions are faithful English translations of the registered originals, and the scoring formula, criteria, and thresholds are unchanged.

### This repository

- `skills/` — English translations of the three Skills registered in the Grok app (SKILL.md format): `sk01-air-scan` (X air scan), `sk02-deal-check` (sales-page verification and scoring inputs), `sk03-digest-edit` (weekly digest)
- `project-instructions.md` — the Project's always-on instructions, in English translation (routes consultation memos and scan results through sk01 → sk02)
- `scorer.py` — the published scoring formula, deterministic and dependency-free. Run: `python3 scorer.py data/candidates.json out/scored.json`
- `data/candidates.json` — recorded trial candidates (a worked example and the 2026-12-06 live trial)
- `out/scored.json` — scored production examples (2026-12-07 and 2026-12-12 night scans)
- `docs/japan-context.md` — the Japanese shopping context DealProof runs in: the stores that matter, points as part of the price, tax-included yen, and why yen prices need three-step recovery

Public sale information only. No personal data.
