# Two new day trades, and a smaller size for Index trend on some days, from 22 December 2026

Written on 22 December 2026 (UTC), before their first live session.

From the session of Tuesday 22 December 2026, the book includes two more day trades:

- Tesla turn day trades Tesla in the early afternoon, long or short, on a day that turns against a stretched move of the last weeks. It adds a second unit when the first one is working.
- Gap day long buys SPY or QQQ on a day that opens well up, once the price breaks the high of the first hour.

From the same session, the strategy in `index-trend-from-2026-12-21.md` keeps its size only on days when the fund opens well up. On all other days it trades half as much. This also holds for its second unit. Nothing else about it changes.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Tesla turn day | 2026-12-21 | 2026-12-22 | `6bd03a200ed4bf0a7ec3c249472213fa6cc900e195caf46704dc6255a66dc7f0` |
| Tesla turn day second unit | 2026-12-21 | 2026-12-22 | `ae7036c4a35cf2036c6a066c6a900f7dc3a84eb5411a59b8e8194b4b5e000e51` |
| Gap day long | 2026-12-21 | 2026-12-22 | `2312d46e2d36655ab15974bdb345383e5dca4a3e26dca23b35c1c1e27a27d8af` |
| Index trend, size by the open | 2026-12-21 | 2026-12-22 | `2954820bb9e1572de3713c4f8b4b45d920f8556a9ee3eef4eb9bd7cdf0b6e58c` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- I fixed all of these rules on the Development years and tested them on the Held-out years before I made the change. I tried several versions of Gap day long there and kept one, so its Held-out result is flattered. I had already seen the Held-out result of Index trend as a whole.
- I had seen the results from 6 November to 21 December 2026 before I made the change. The site will list the two new trades there as "Before joining" and they never count as Live.
- Sessions of Index trend through 21 December 2026 stay as published.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data day-trades-and-index-trend-days-from-2026-12-22.md -in day-trades-and-index-trend-days-from-2026-12-22.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
