# DealProof diagrams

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
