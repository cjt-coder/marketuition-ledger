# Same-day options beside index trades, from 23 December 2026

Written on 23 December 2026 (UTC), before the first live session with them.

From the session of Wednesday 23 December 2026, my trading program may buy an option beside some of the book's trades on SPY, QQQ and IWM: a put beside a short, a call beside a long. The option expires the same day. It is sold when the trade gets out, and before the close in any case. There is at most one a day on each fund. The trades themselves do not change.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Same-day option beside index trades | 2026-12-22 | 2026-12-23 | `4523b3da068f24972341a2cdc644c5f02b8be7370c9f8c009c0dd1c742e65ff2` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- The most an option can lose is what it cost.
- The record will count each option as its own trade, from public option prices. Bought at the average price of the first minute that traded after the trade's entry, sold at the average price of the first minute that traded after its exit, less 2.66 cents a share each way.
- I fixed the rule on the Development years. Their option prices are modeled up to January 2024 and real from February 2024 on. I tested it once on the Held-out years with real prices. I had already seen the Held-out results of the trades it goes with.
- I had seen its results from 6 November to 21 December 2026 before I added it. They never count as Live.
- The program can leave an option out, for example when the quote is poor or the day's loss limit is near. The record counts it anyway.
- The site does not show the options yet. A later release adds them.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data same-day-options-from-2026-12-23.md -in same-day-options-from-2026-12-23.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
