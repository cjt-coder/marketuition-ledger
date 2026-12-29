# Late-day short: index funds sold short near the low of the day, from 29 December 2026

Written on 28 December 2026, before its first live session.

From the session of Tuesday 29 December 2026, the book includes Late-day short. It trades SPY, QQQ, IWM and DIA between 2:50 and 3:30 PM New York time, and only when at least two of them stand in the lowest tenth of their range for the day. A fund is sold short when it is one of those and is down between 0.3 and 1 times its usual daily range. If it closed well above its 20-day average the day before, there is no trade. The stop sits a tenth of the usual daily range above the price. What is still open at 3:55 PM is bought back. Each fund risks half a unit.

| Strategy | Rule fixed | Added to the trading program (UTC date) | SHA-256 of the rule file |
|---|---|---|---|
| Late-day short | 2026-12-28 | 2026-12-29 | `f3c92380aa6ba3563fb132c07147f6a9f30fdb049c6627342ac7881829881afb` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I found the short on half of the Development days and tested it on the other half, on the Held-out years and on 2003 to 2015. I had seen a version with twice the stop on all of them before I chose this stop, so the Development and Held-out results here are flattered.
- On 2003 to 2015, older years outside both periods, it had 887 trades with an average of +0.30 R. Without the best 5% of those trades the average is slightly below zero. That test bought back at the closing price, five minutes later than the program does.
- A fund that another strategy holds is not free for this short, and while the short is open its fund is not free for others.
- No trade on half days.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data late-day-short-from-2026-12-29.md -in late-day-short-from-2026-12-29.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
