# Month-end short: a short in two halves on two index funds, from 31 December 2026

Written on 26 December 2026, before its first live session.

From the session of Thursday 31 December 2026, the book includes Month-end short and Month-end bounce add. On the last session of a month they sell QQQ and IWM short, but only when SPY has done better than TLT since the month before ended. The first half goes in one minute after the open. The second half goes in when the fund bounces during the first 90 minutes. Each half risks half a unit in each fund.

| Strategy | Rule fixed | Goes into the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Month-end short | 2026-12-25 | before 2026-12-31 | `e06227f92831fe97f78a31c0f709e8c67c2ce9cca11ddbb9dcf7dc2183187246` |
| Month-end bounce add | 2026-12-25 | before 2026-12-31 | `104629d2b7f0717431a13ecc005fe4a4b8c1e77da72e152fb69fc5e6abe1dae9` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- I found the short on the Development years and checked it on the Held-out years. Then I chose the two funds, the halves and the add with all years in view, so the Development and Held-out results here are flattered.
- I also read 2002 to 2015, older years outside both periods: 302 trades, an average of +0.21 R. The same choice had those years in view too.
- Neither had a trade between 6 November and 24 December 2026.
- If SPY is not ahead of TLT at the close of 30 December, there is no trade on the 31st.
- A fund that one of these trades holds is not free for the morning strategies on that day. The Development and Held-out results count it that way.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data month-end-short-from-2026-12-31.md -in month-end-short-from-2026-12-31.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
