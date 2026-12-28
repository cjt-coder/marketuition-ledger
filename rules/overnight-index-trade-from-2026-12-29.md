# Overnight index trade: one index fund for one night, with a put underneath, from 29 December 2026

Written on 28 December 2026, before its first live evening.

From the evening of Tuesday 29 December 2026, the book includes Overnight index trade. It trades only when SPY is above its 200-day average and SPY, QQQ or IWM finishes in the lowest fifth of its range for the day. Just before the close it buys the weakest of the three. First it buys a put about 1.5% under the price that expires the next day, so the largest loss is set before the shares are bought. The shares are sold at the next open and the put right after.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Overnight index trade | 2026-12-22 | 2026-12-28 | `57ca6db9b551d1cae6fc8ae505c5a6d6730b0903c561b32c182ce3aae593aace` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I found the trade on the Development years and checked it on the Held-out years. I chose how far under the price the put sits after seeing both, so the Development and Held-out results here are flattered.
- Options come in whole contracts, so a night can lose more than one unit. The largest loss is set before the shares are bought. In the record so far it was 2.3 R on a middle night and 3.2 R at most.
- It leaves out evenings when Holiday effect buys, and sessions before or after a half day.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data overnight-index-trade-from-2026-12-29.md -in overnight-index-trade-from-2026-12-29.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
