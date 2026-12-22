# Index failed comeback: a short on five index funds, from 22 December 2026

Written on 22 December 2026 (UTC), before its first live session.

From the session of Tuesday 22 December 2026, the book includes Index failed comeback. It sells an index fund short (SPY, QQQ, IWM, DIA or MDY) that broke down early in the day, climbed back and then turned down again. It trades only when other index funds have climbed back too, and only while nothing else is open.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Index failed comeback | 2026-12-21 | 2026-12-22 | `383a77b16cbeccd6f24ab9b0ff7e5c080e252f51b1e4e3f6b98891968c6eae23` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I found the setup on the Development years. I added the condition about the other funds after I had seen the Held-out results, so the Held-out result here is flattered.
- I had seen its results from 6 November to 21 December 2026 before I added it. The site will list those as "Before joining" and they never count as Live.
- The trading program takes at most one of these trades a fund a day.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data index-failed-comeback-from-2026-12-22.md -in index-failed-comeback-from-2026-12-22.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
