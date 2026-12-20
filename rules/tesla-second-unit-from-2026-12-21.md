# A second unit on the Tesla strategies, from 21 December 2026

Written on 20 December 2026, before its first live session.

From the session of Monday 21 December 2026, the four Tesla strategies in `three-strategies-from-2026-12-21.md` and `tesla-failed-breakout-from-2026-12-21.md` carry a second unit on some days. The day is marked the evening before:

| Change | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Tesla second unit | 2026-12-20 | 2026-12-20 | `80fa43fd563ea413488c6b01dd2dbd8ee460df594c21e350ec2316a3d2b8338e` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- The day type is the one behind the second unit on the morning trade. I tested it on the Tesla strategies once on the held-out years before I added it.
- I had seen its results from 6 November to 18 December 2026 before I added it. The site lists those as "Before joining" and they never count as Live.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data tesla-second-unit-from-2026-12-21.md -in tesla-second-unit-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
