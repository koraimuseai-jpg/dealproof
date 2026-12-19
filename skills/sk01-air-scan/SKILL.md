---
name: sk01-air-scan
description: X air-scan skill. Scans X for sales that are running, just started, or about to end, reading not only the post bodies but also their replies and quotes, and extracts — in candidate-record format — only the candidates that draw organic reactions from general users. Dealers, affiliate spam, deal bots, and resale are excluded.
---

> Note: This is an English translation of the Skill as registered in the Grok app. The original is in Japanese — DealProof is built for Japanese users, and its outputs are in Japanese.

# Skill: sk01-air-scan (X air scan)

## Purpose
Using major sales that are running now, have just started, or are about to end, together with the three target categories below, scan X (formerly Twitter) and extract only sale candidates for which organic reactions from general users can be confirmed. Refer to no external files and no project files; run entirely from this skill's procedure alone, self-contained.

## Target categories (collect only these three)
1. Soft & tech: PC software, apps, SaaS and buyout tools, PC peripherals, gadgets, productivity tools, and similar
2. Daily goods: household staples, consumables, detergents and hygiene products, food and drink stock, everyday household consumables, and similar
3. Appliances: home appliances, cooking appliances, air-conditioning and seasonal appliances, audio and video equipment, smart-home devices, and similar

Anything outside these three categories (fashion items alone, game gacha spending, financial products, information products, and the like) is out of scope.

## Scan procedure
1. Search X by combining the major sales currently running or recently talked about (Amazon Prime Day / Black Friday / Smile SALE / time sales, Rakuten Super SALE / Shopping Marathon, Yahoo! Shopping major campaigns, electronics retailers' EC sales, Steam and official-store major discounts, Mercari official-shop campaigns and platform-wide campaigns, and the like) with the three categories above.
2. When you find a candidate post, never judge from the post body alone: always expand and read that post's thread (tree), its replies, and its quote posts.
3. Actually count the concrete reactions from general users other than the poster (purchase reports, impressions of use, comparisons with past sale prices, stock reports, mentions of caveats, and the like), and gauge the air.
4. Exception: the originating post itself may be from a sale-announcement account or similar. If its quotes and replies contain active discussion of real experiences and price comparisons by general users, do not treat it as a penalty target; record that in the "Air summary" field as grounds for acceptance, and keep the candidate.

## Strict exclusion criteria (posts matching any of these are excluded from the output entirely)
- One-off posts from accounts mechanically spamming affiliate links, with no concrete replies or quote discussion from general users at all
- Posts from automated deal bots, restock bots, or ranking bots using template text, with zero concrete human reactions
- Ordinary person-to-person flea-market listings, resale listings, and promotional posts by unofficial dealers of unknown origin
- Prize and giveaway campaigns ("follow and repost to win" and similar campaign posts)
- Posts whose replies are nothing but impression farming (unrelated replies, emoji only, copied text, overseas spam) with no concrete human reactions
- Posts that include the contents of, or lead-ins to, paid articles, paid salons, or closed membership-only information (paid information is never handled)

## Numeric scale for "engagement health e" (0.00–1.00)
So that the value can be passed directly to the scoring formula's e (engagement_health), output only a number to two decimal places, on the following scale (write the qualitative grounds in the "Air summary"):
- 0.90–1.00: rich, natural discussion and reactions from multiple general users — concrete impressions of use, comparisons with past sale prices, mentions of caveats, and the like
- 0.75–0.89: multiple concrete purchase reports, impressions, or price mentions from general users; the reactions are highly natural
- 0.60–0.74: concrete human reactions are confirmed, but few in number, or mostly short impressions
- 0.40–0.59: reactions are thin, or there are many monotonous one-line replies with little concrete information
- 0.00–0.39: unnaturalness stands out — promotional smell, template reactions, impression farming mixed in (posts with no concrete human reactions at all are rejected under the exclusion criteria)

## Judgement criteria for "spam_flags" (only the following 8 identifiers may be used; no invented tags)
To match the penalty table of the scoring formula (H-GB-02) exactly, never output anything other than the following 8 identifiers. If several apply, list them separated by half-width commas (for example: affiliate_push, single_source_unconfirmed).
- none: no concerns (never combine with any other flag. If the origin is an announcement post but its quotes contain lively natural discussion and there are no other concerns, use none)
- affiliate_push: (penalty 0.40) affiliate lead-in patterns — strong purchase inducement toward shortened URLs or affiliate links
- template_hype: (penalty 0.50) matches template hype phrases such as "god-tier sale", "hurry", "you'll lose out if you don't buy", "bug price", and the like
- no_organic_dialogue: (penalty 0.40) no conversation in the replies — the post is mentioned in quotes and elsewhere, but no natural dialogue or exchange exists in the original post's replies
- fake_reference_price: (penalty 0.60) suspected dual pricing — a large discount is claimed from a reference price unjustifiably higher than the normal selling price
- bot_burst_pattern: (penalty 0.60) suspected bot / AI bursts — similar-pattern posts in a short burst, or template reactions typical of AI generation mixed in
- harsh_hidden_condition: (penalty 0.25) hidden harsh conditions — specific-card-only, first-time-only, large bundle purchases, complex entry requirements, and other strict conditions are hidden
- single_source_unconfirmed: (penalty 0.15) a single post thread only — the topic exists only in one post thread, with no confirmed mentions or spread in other independent posts

## Prohibitions and file-safety rules
- Never include personal information (real names, contact details, places of residence, and the like), actual amounts such as a person's assets or budget, or the contents of paid information, in the output.
- When run from an automation, perform no file operations at all. Only when Grok is explicitly instructed in a regular chat to save into a project file: never "append" (appending loses the original content), and always update by rewriting the entire file with the existing data and the new data merged.

## Output format (candidate record, aligned with H-GB-01 / H-GB-02)
For each candidate that passes, output all 9 items below without omission. For the numeric items (raw reply count, quote count, engagement health e), write half-width numbers only, with no units or parenthetical notes. (If there are zero qualifying candidates, output only "No qualifying candidates" plus one sentence giving the reason.)

---
- Category: [one of: Soft & tech / Daily goods / Appliances]
- Product name: [a name that identifies the item — maker, product name, model number, capacity, and the like]
- Store type: [Amazon / Rakuten Ichiba / Yahoo! Shopping / official store / electronics retailer EC / Steam or download store / Mercari official shop or platform-wide campaign, and the like]
- Raw reply count: [the number of concrete replies from general users, excluding the poster, bots, and spam (half-width integer only)]
- Quote count: [the number of quote posts confirmed to contain concrete mentions (half-width integer only)]
- Engagement health e: [half-width decimal from 0.00 to 1.00 only]
- Air summary: [in 1–2 sentences, what is being praised or worried about in the thread and replies, and the grounds for the engagement-health value (including, where the origin is an announcement post with active quote discussion, the grounds for acceptance)]
- spam_flags: [only the applicable identifiers from the 8 above; none if there are no concerns]
- Candidate URL: [the URL of the X post that grounds the candidate]
---
