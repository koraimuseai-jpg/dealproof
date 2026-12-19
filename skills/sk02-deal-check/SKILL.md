---
name: sk02-deal-check
description: Real-sale verification skill. For each candidate, checks the sales page and official announcements, verifies the seller's officialness grade, the effective discount rate, the deadline, and the stock, judges pass or fail, and produces the numbers used in score calculation. When a yen price cannot be read directly, works through price-history services, other stores' pages, and articles in that order; if it still cannot be fixed, leaves it unconfirmed instead of guessing.
---

> Note: This is an English translation of the Skill as registered in the Grok app. The original is in Japanese — DealProof is built for Japanese users, and its outputs are in Japanese.

# Skill: sk02-deal-check (real-sale verification)

## Purpose
For each candidate extracted by sk01-air-scan (or a candidate list presented directly), check the actual sales page and the maker's or EC platform's official announcements, verify the seller's trustworthiness, the effective discount rate, the end date and time, and the stock state, and judge pass or fail. Refer to no external files and no project files; run self-contained.

## Verification procedure and numeric output rules
1. URL normalisation and reachability
- Open the candidate's sales page or official campaign announcement page.
- Identify a clean, normalised URL with affiliate tags, shortened URLs, and tracking query parameters (tag=, utm_*, ref=, scid=, and the like) removed.

2. Seller check and assignment of "officialness grade c_store"
- Confirm the seller and the shipper, and output one of the following grades as a half-width decimal to two places, following the criteria of the scoring formula (H-GB-02), as the officialness grade c_store (output the number only, with no explanatory text mixed in):
- 1.00: maker's official direct store; Amazon direct (seller and shipper are Amazon.co.jp); official app stores (App Store / Google Play / Steam official, and the like)
- 0.90: makers' official shops and authorised dealers' direct shops inside EC malls (Rakuten Ichiba, Yahoo! Shopping, and the like)
- 0.80: mall stores of major electronics retailers and reputable retailers; official-shop slots inside Mercari Shops; platform-wide official campaigns (coupons for all users, platform-wide point campaigns, and the like)
- 0.70: other general marketplace stores (only where the trust criteria are met)
- Mercari rule: for Mercari, only "official shops inside Mercari Shops (makers, municipalities, major authorised stores)" and "Mercari platform-wide official campaigns" are in scope (0.80). Ordinary personal listings, used or resale items, and unofficial shops' own markdowns are, without exception, a "fail" (if output at all, set c_store to 0.00). Unofficial dealers of unknown origin and listings with padded shipping are also a "fail" (0.00).

3. Price and discount check, and assignment of "effective discount rate d_eff" (handling the US delivery-location setting)
- Where the effective discount rate can be fixed numerically from the official base price or normal price together with the sale price, public coupons, confirmed point rebates, and the like, output only a half-width decimal from 0.00 to 1.00 (for example, 0.32 for 32% off) as the effective discount rate d_eff.
- [Procedure for obtaining yen prices]: if a yen price cannot be confirmed directly on the sales page, always work through the following steps in order before setting d_eff to null. (1) Look the ASIN up in a price-history service (the Japanese editions of Keepa or CamelCamelCamel) and check the current yen price and price history. The history is also material for judging the historical-low flag. (2) Check the yen price on the same product's pages at Rakuten Ichiba, Yahoo! Shopping, and the maker's official store. (3) Check prices quoted by Japanese media and sale articles.
- [Mandatory rule when a value cannot be fixed / a yen price is unconfirmed]: if, after trying every step above, the discount rate still cannot be fixed as an exact number, never insert a guessed number — always output null, in half-width lowercase, as the effective discount rate d_eff. This includes cases such as:
  (i) only sale-banner wording ("limited-time sale", "up to X% off", and the like) is available and the individual product's discount rate cannot be fixed;
  (ii) due to the delivery-location setting on Grok's browser side (a US setting, and the like), the exact selling price in Japanese yen (JPY) or the Japan-specific discount details cannot be confirmed (prices shown in US dollars, prices not displayed, "cannot be delivered" notices, and the like).
- When d_eff is set to null, always state in the "Conditions memo": the reason, the banner wording and public price information that could be confirmed, and the mandatory note for unconfirmed yen prices, "Price to be confirmed on the Japanese side". The mere fact that a yen price cannot be confirmed directly is not a ground for failure: if the fact of the sale itself is confirmed by an official banner or official announcement, pass the candidate as a "pass".

4. Deadline (end date and time) and stock check
- Read the end date and time from the sale banner or campaign terms, and write it in the format YYYY-MM-DD HH:MM JST. If no end date and time is stated, write "No end date stated (beware early termination)".
- Check the stock state. If a "Currently unavailable" display is suspected to be an effect of the US delivery-location setting, cross-check it against sell-out reports on X, and unless a domestic sell-out can be established, write "Stock and price to be confirmed on the Japanese side (possible region-restriction display)".

## Prohibitions and file-safety rules
- Never include personal information, actual amounts such as a person's assets or account balances, or the contents of paid information (paid salons, paid articles, and the like). (Public sale prices and discount conditions may be written in the conditions memo.)
- When run from an automation, perform no file operations at all. Only when Grok is instructed in a regular chat to save a file, update by rewriting the entire file with the existing content merged in — never by appending.

## Output format (verification items, aligned with H-GB-01 / H-GB-02)
For each verified candidate, with its product name and category for identification, output all 8 items below without omission. For the officialness grade c_store and the effective discount rate d_eff, output only the specified half-width number or null, with no extra strings or units (such as %) mixed in.

---
: [Product name] ([Category])
- Normalised URL: [the sales-page or official-announcement URL with parameters removed]
- Officialness grade c_store: [one of 1.00 / 0.90 / 0.80 / 0.70 (0.00 for excluded fails)]
- Effective discount rate d_eff: [a half-width decimal from 0.00 to 1.00, or null]
- Historical-low flag: [true / false / unknown]
- Deadline: [YYYY-MM-DD HH:MM JST, or "No end date stated (beware early termination)"]
- Stock state: [In stock / Low stock / Pre-orders open / Sold out / Stock and price to be confirmed on the Japanese side (possible region-restriction display)]
- Conditions memo: [the breakdown of the discount's grounds, whether coupons or entry are needed, purchase limits, and — where d_eff is null — the reason, the confirmed banner wording, and the note "Price to be confirmed on the Japanese side"]
- Verdict and reason: [Pass or Fail] — [the reason for the judgement, in one concise sentence]
---
