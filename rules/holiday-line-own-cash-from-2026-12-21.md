# The holiday line holds only what my own cash covers, from 21 December 2026

Written on 20 December 2026, before the line's first live holiday.

From the session of Monday 21 December 2026, the holiday line buys only the funds my own cash covers, so it needs no loan. Until now the site counted ten funds at every holiday.

| Change | Rule fixed | SHA-256 of the rule file |
|---|---|---|
| Holiday line on own cash only | 2026-12-20 | `bde5a3a16623e8ea23edbb17f62eae46921aa193593e71710cd84b24be4e8b0a` |

- The rule file stays private. It holds the written rule, the account size it assumes, the code that picks the funds and a random value. If I publish it later, anyone can hash it and compare.
- Development and Held-out test now count the same funds: 628 of the 920 fund trades behind the earlier figures.
- I had seen all of those results before I made the change. It lowers the site's all-years total by 18.74 R.
- The reason is the loan. Its interest cost more than the extra funds earned.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data holiday-line-own-cash-from-2026-12-21.md -in holiday-line-own-cash-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
