# A fourth Tesla strategy that joins on 21 December 2026

Written on 20 December 2026 (UTC), before its first live session.

From the session of Monday 21 December 2026, one more Tesla strategy joins the portfolio record, beside the three in `three-strategies-from-2026-12-21.md`:

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Tesla failed breakout | 2026-12-19 | 2026-12-20 | `8b10f23389414b4bcd1a13bd53b0c66e58d40ce3c94e481c38a44c4a8cc7adf1` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- This is my third version of the idea, and I tested each one on the held-out years. The site says so on the strategy's page.
- I had seen its results from 6 November to 18 December 2026 before I added it. The site lists those as "Before joining" and they never count as Live.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data tesla-failed-breakout-from-2026-12-21.md -in tesla-failed-breakout-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
