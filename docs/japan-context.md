# Context: DealProof is built and run in Japan

I live in Japan, and DealProof's first locale is Japan. That shapes
what "a real deal" means here, so this page states the assumptions
the system runs on.

## Where people actually shop

The stores that matter for everyday deals in Japan are Rakuten
Ichiba, Amazon.co.jp, Yahoo! Shopping and Mercari, plus each
maker's official store. A sale post on X is only a lead; DealProof
verifies it on the actual sales page of one of these stores.

## Points are part of the price

In Japan, a large share of a discount often arrives as loyalty
points (Rakuten Points, PayPay Points, d Points and similar)
rather than as a lower sticker price. A headline like "50% back"
usually means points, not half price. DealProof therefore treats
the sticker price and the points separately, and never merges
them into a discount rate it cannot show as a number.

## Prices are tax-included yen

Consumer prices in Japan are shown tax-included, in yen. Grok's
browser, however, presents a US delivery location, so Japanese
prices often do not appear directly. DealProof recovers the yen
price in three steps — price-history services, the same product's
Japanese storefronts, and prices quoted in Japanese sale
articles — and if the discount still cannot be confirmed as a
number, it records it as unconfirmed. It never estimates.

## Sale seasons are events

Japan's big sale moments are calendar events with entry rules and
point multipliers (for example Rakuten's seasonal sales and
PayPay's campaigns). That is why every verified deal carries its
deadline and stock state, and why an honest "no qualifying
candidates" on a quiet day is the correct answer, not a failure.
