# Index trend: a strategy on four index funds, from 21 December 2026

Written on 20 December 2026, before its first live session.

From the session of Monday 21 December 2026, the book includes Index trend. It trades four index funds with the day's trend, long or short, two of them at half a unit.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Index trend | 2026-12-20 | 2026-12-20 | `05b8f7665a3e01d70ad1acc8722f8e2171ad0dff1ddf0b453382b34253b30aa4` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I fixed the entries on the Development years. I chose the funds and the half sizes after seeing every result, the Held-out test included.
- I had seen its results from 6 November to 18 December 2026 before I added it. The site lists those as "Before joining" and they never count as Live.
- The trading program keeps one position per fund. When an older strategy already holds a fund, Index trend does not trade it.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data index-trend-from-2026-12-21.md -in index-trend-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
