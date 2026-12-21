# Three add-ons to open trades, from 22 December 2026

Written on 21 December 2026, before their first live session.

From the session of Tuesday 22 December 2026, the book includes three add-ons. Each waits until a trade of its parent strategy has moved in its favor and pulled back, and then opens a second trade beside it, with its own stop and its own target.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Morning pullback short | 2026-12-21 | 2026-12-21 | `9138508ab58d563986295712306e5ecba29afc0d1141bdbf1db790fd3e417082` |
| Tesla new high add | 2026-12-21 | 2026-12-21 | `5386a6b2f52d77d78dede966e1b7241446762544dbedf38bb8e784e090fff7b0` |
| QQQ morning long add | 2026-12-21 | 2026-12-21 | `85045ae75efd3b56072208afc8ae09ecfb98aac9d3b010220c095498baae4b87` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- I fixed them on the Development years. I tested five add-ons once on the Held-out years and kept three, so the Held-out results here are flattered.
- After that test I changed how the QQQ add-on enters, so that none of the three leaves an order waiting in the market. It made less with the new entry than with the first one, in both periods.
- I had seen their results from 6 November to 21 December 2026 before I added them. The site lists those as "Before joining" and they never count as Live.
- The trading program can hold the add-on and its parent on the same ticker at the same time.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data three-add-ons-from-2026-12-22.md -in three-add-ons-from-2026-12-22.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
