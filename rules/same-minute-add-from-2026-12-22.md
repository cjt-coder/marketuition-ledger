# How the Same-minute add is traded and counted from 22 December 2026

Written on 21 December 2026, before the change takes effect.

From the session of Tuesday 22 December 2026, my trading program places the Same-minute add. The portfolio record counts it from then on the way the program trades it:

- Its stop stays where the morning trade's first stop was. Until now it moved together with the stop of the morning trade.
- What is still open closes at 3:50 PM ET. Until now it closed with the session.
- Entries, the target and costs are counted as before, one add a day at most.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Same-minute add | 2026-12-21 | 2026-12-21 | `5b467ec9eb5953fa2d3e9f519b34f6cb3456af8286b2c999e7f7e6a76d79e7b5` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- Sessions through 21 December 2026 stay as published. Until then this add was counted in the record, and the program did not place it.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data same-minute-add-from-2026-12-22.md -in same-minute-add-from-2026-12-22.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
