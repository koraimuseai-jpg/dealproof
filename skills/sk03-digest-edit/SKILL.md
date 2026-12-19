---
name: sk03-digest-edit
description: Skill that receives the list of accepted sale candidates and formats it into the Wednesday digest text. Written with no links and one sentence per item. Used when turning a candidate list into a digest.
---

> Note: This is an English translation of the Skill as registered in the Grok app. The original is in Japanese — DealProof is built for Japanese users, and the digest it produces is in Japanese.

# Skill: sk03-digest-edit (Wednesday digest formatting)

## Purpose
Receive the list of accepted sale candidates and format it into the "Wednesday digest" text for users, delivered every Wednesday night. Refer to no external files and no project files; format self-contained, using only the input data provided, or the candidate data extracted and passed immediately before within the same run.

## Ordering and placement rules
1. If the input data carries fixed scores (H-GB-02), strictly follow "highest score first (ties broken by earliest deadline)". If no fixed scores are attached (for example, during serial execution inside an automation), order by the provisional priority "higher officialness grade, more natural organic reactions, clearer discount grounds and historical-low flags first → earliest deadline first".
2. Items that end within 48 hours of the Wednesday-night delivery time (by Friday night), or items with very low stock that are very likely to end within 48 hours, go first into the "Ends within 48 hours — urgent frame", with top priority (earliest deadline first; within the same deadline, score order).
3. Items placed in the urgent frame are not repeated in the three category lists below, to avoid duplication (write each urgent-frame sentence so that the item's field is clear from the sentence itself).
4. Divide the remaining accepted items into the three categories "Soft & tech", "Daily goods", and "Appliances", and order each category by score (ties broken by deadline order).

## Strict style and notation rules for the user-facing text
- No URLs of any kind (https://…, shortened URLs, domain links, and the like) may appear anywhere in the body text.
- Each item in the urgent frame and in the three category lists must be summarised in exactly one sentence, completed by a single full stop. Never split an item into two or more sentences, and never put line breaks inside a list entry.
- Elements to condense into that one sentence: "the store name and product name", "the confirmed discount display or sale contents", and "the talking points on X and the approximate deadline", woven into one natural sentence.
- For items whose yen price or discount details are unconfirmed on Grok's side, always weave into the sentence the note "(Price to be confirmed on the Japanese side)" or an equivalent phrasing. Confirmed public sale prices and discount-rate displays may be written as they are.
- Never include personal information, actual amounts such as a person's assets or budget, or the contents of paid information.
- When run from an automation, perform no file operations at all. Only when Grok is instructed in a regular chat to save a file, save by rewriting the entire file — never by appending.

## Output format (4 parts in total; strictly keep this order and structure)

[Part 1: Opening air summary (exactly 3 lines)]
With no heading (or directly under the heading "■ This week's air summary"), write this week's overall sale heat on X, the movement of the major sales that are the main battleground, and the tendency across the three categories, in exactly 3 lines separated by line breaks (one sentence per line, no links).

■ Ends within 48 hours — urgent frame
・[Summarise item 1 with no link, in one sentence.]
・[Summarise item 2 with no link, in one sentence.]
If there are zero qualifying items, write only the single sentence "・There are no urgent items ending within 48 hours this week."

■ Category picks

[Soft & tech]
・[List the items in score order, then deadline order, with no links and one sentence per item. If there are zero, write "・No qualifying items this week."]

[Daily goods]
・[List the items in score order, then deadline order, with no links and one sentence per item. If there are zero, write "・No qualifying items this week."]

[Appliances]
・[List the items in score order, then deadline order, with no links and one sentence per item. If there are zero, write "・No qualifying items this week."]

■ Next week's preview memo
In 1–3 sentences, with no links, briefly note the major sales and entry campaigns announced in advance that start from the weekend into next week, and any movements worth watching. If there is no confirmed preview, write "There are no confirmed major sale previews for next week at this time."
