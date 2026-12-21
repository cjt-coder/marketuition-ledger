# Two add-ons to the dip trade, from 21 December 2026

Written on 21 December 2026, before their first live session.

From the session of Monday 21 December 2026, the book includes two add-ons to "Buying after a dip". Return-to-entry add buys again when a finished dip trade comes back to its entry price and stops falling. Pullback add buys the first pullback after a dip trade reaches its target. Each is its own trade with its own stop.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Return-to-entry add | 2026-12-21 | 2026-12-21 | `625c8406ef57b26c77fd04048d7d47b9b0a9ba350ff32e9afe5e767e180862d0` |
| Pullback add | 2026-12-21 | 2026-12-21 | `d506fc382b8179d8ef1071efd7fc5a4757de790ce9b34449147c1bc772c039fa` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- I fixed both on the Development years. I tested three versions once on the Held-out years and kept two, so the Held-out results here are flattered.
- I had seen their results from 6 November to 18 December 2026 before I added them. The site lists those as "Before joining" and they never count as Live.
- For these two, a dip trade counts as finished once its stop or its first target has traded.
- The trading program takes at most two of these add-on trades a day, and only when nothing else is open on that ticker.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data two-dip-add-ons-from-2026-12-21.md -in two-dip-add-ons-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
