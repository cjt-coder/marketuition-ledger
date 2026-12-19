# Three strategies that join on 21 December 2026

Written on 19 December 2026, before their first live session.

From the session of Monday 21 December 2026, three Tesla strategies join the portfolio record:

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Tesla pullback | 2026-12-19 | 2026-12-19 | `bdba74cf225296c400a6426b6fc13858c354e2186319c32dc6b49314060dc64e` |
| Tesla new high | 2026-12-19 | 2026-12-19 | `913df4f30f545e8126c44be8652cfc26b84b0df3a58877083f8380a1d7160fe5` |
| Tesla new low | 2026-12-19 | 2026-12-19 | `2b18573c1a64168fb677c87a0b1dc42f0466123c3d06f5f76d7401ef9e7d6d58` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- I wrote down 13 rules, tested them once on the held-out years and kept these three. The site says so on each strategy's page.
- I had seen their results from 6 November to 18 December 2026 before I added them. The site lists those as "Before joining" and they never count as Live.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data three-strategies-from-2026-12-21.md -in three-strategies-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
