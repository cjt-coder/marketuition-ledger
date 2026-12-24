# Index trend buys on fewer days, from 24 December 2026

Written on 24 December 2026, before the first session with the change.

From the session of Thursday 24 December 2026, the strategy in `index-trend-from-2026-12-21.md` buys only on days when its fund opens well up, at the full size it already has on those days. Its shorts do not change: full size on days when the fund opens well up, half of it on all other days.

That Thursday closes early, and Index trend never trades on such a day. The first session the change can touch is Monday 28 December 2026.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Index trend, the days it buys | 2026-12-23 | 2026-12-24 | `638fa088e419f19ef4e98348d646e64a063426b097b202a94b7106823effbc42` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- The change takes 840 longs out of the Development results. Together they made +28.0 R in the record and were up in 4 of the 8 years. The longs that stay earned far more on fewer trades.
- It takes 200 longs out of the Held-out results. Together they lost 8.2 R. I had seen that before I made the change, so the Held-out result of Index trend is flattered.
- Sessions through 23 December 2026 stay as published.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data index-trend-buys-on-fewer-days-from-2026-12-24.md -in index-trend-buys-on-fewer-days-from-2026-12-24.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
