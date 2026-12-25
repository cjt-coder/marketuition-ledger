# MDY leaves the day trades, and DIA pays its real costs, from 28 December 2026

Written on 24 December 2026, before the first session with the change.

From the session of Monday 28 December 2026, the book no longer buys or sells shares of MDY by day. On the quotes at the time of its trades, an order in MDY cost about 23 cents a share in and out in 2023 and 2024. The record charged two cents. The holiday trade in MDY stays.

Two kinds of MDY's signals can still lead to an option. When MDY gives a morning short or a dip to buy, and the same strategy has traded SPY, QQQ, IWM or DIA on the same side in the 30 minutes before, the trading program may buy an option on IWM that expires the same day: a put for the short, a call for the dip.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Same-day option on MDY's signals | 2026-12-22 | 2026-12-25 | `de261fec6afed0227e1853ef34996366f9e575a8ec46cc0f370dd6c34a44d73a` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- The change takes 490 trades out of the Development results and 117 out of the Held-out results. In the record they made +215.3 R and +55.4 R. At the measured costs that would have been about +131 R and +30 R. I had seen all of this before I made the change.
- Index failed comeback trades only while nothing else is open. Without MDY its list in the Development and Held-out results is chosen again by the same rule.
- An order in DIA cost about 3.8 cents a share in and out in the same two years. From the next release of the site, a trade in DIA is charged 0.005% of the share price on top of the two cents, in the Development and Held-out results too.
- Sessions through 24 December 2026 stay as published.
- The record will count these options like the ones in `same-day-options-from-2026-12-23.md`. The site does not show the options yet.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data mdy-leaves-the-day-trades-from-2026-12-28.md -in mdy-leaves-the-day-trades-from-2026-12-28.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
