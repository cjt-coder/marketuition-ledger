# Amazon failed breakdown: a long on Amazon, from 28 December 2026

Written on 24 December 2026, before its first live session.

From the session of Monday 28 December 2026, the book includes Amazon failed breakdown. It buys Amazon when a narrowing price pattern breaks down, the break fails, and price climbs back above where it broke. It buys only above the day's opening price.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Amazon failed breakdown | 2026-12-23 | 2026-12-25 | `f94a09d24d2ea2a2093f4432814be5db1cdaf42778678f7a8009a10bd8aaff78` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I found the setup on the Development years. I tried several versions on the Held-out years and kept one, so the Held-out result here is flattered.
- After I had chosen it I also read 2016, an older year outside both periods: 30 trades, an average of −0.23 R.
- I had seen its results from 6 November to 24 December 2026 before I added it. The site will list those as "Before joining" and they never count as Live.
- The trading program takes at most one of these trades a day, and none on days with an early close.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data amazon-failed-breakdown-from-2026-12-28.md -in amazon-failed-breakdown-from-2026-12-28.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
