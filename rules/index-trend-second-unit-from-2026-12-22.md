# A second unit on some Index trend shorts, from 22 December 2026

Written on 21 December 2026, before its first live session.

From the session of Tuesday 22 December 2026, the shorts of the strategy in `index-trend-from-2026-12-21.md` carry a second unit when one condition is met. The condition is known before each trade.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Index trend second unit | 2026-12-21 | 2026-12-21 | `a24561c54829d05c65a6a0569f0e6012590d23b8c6272ec017ed040321b23b15` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I fixed the rule on the Development years and tested it once on the Held-out years before I added it. I had already seen the Held-out result of Index trend as a whole.
- I had seen its results from 6 November to 21 December 2026 before I added it. The site lists those as "Before joining" and they never count as Live.
- When my account has no room for two units, the trading program sends one. The record counts both.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data index-trend-second-unit-from-2026-12-22.md -in index-trend-second-unit-from-2026-12-22.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
