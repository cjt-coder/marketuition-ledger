# Tesla late high: a strategy on Tesla, from 21 December 2026

Written on 21 December 2026, before its first live session.

From the session of Monday 21 December 2026, the book includes Tesla late high. It buys Tesla when it makes a new high of the day in the early afternoon, after at least an hour without one.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Tesla late high | 2026-12-20 | 2026-12-21 | `5c8029852374fcb248b5b9be5c479eec74f3392ebc8e416b3b54e6987a3a5139` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- It repeats the idea of Tesla new high later in the day. I had already seen Tesla new high do well on the Held-out years, so the Held-out result here is flattered.
- I had seen its results from 6 November to 18 December 2026 before I added it. The site lists those as "Before joining" and they never count as Live.
- The trading program takes one Tesla position at a time.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data tesla-late-high-from-2026-12-21.md -in tesla-late-high-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
