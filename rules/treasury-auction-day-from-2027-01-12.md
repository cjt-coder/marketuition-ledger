# Treasury auction day: a long in TLT after a sale of long government bonds, from 12 January 2027

Written on 27 December 2026, before its first live session.

From the session of Tuesday 12 January 2027, the book includes Treasury auction day. It trades only on days when the US Treasury sells 10-year notes or 30-year bonds, with bids due at 1:00 PM ET. From 1:02 PM it buys TLT if the price breaks the high of 12:30 to 12:59 PM. It takes one trade a day at most, risks one unit and closes by 3:55 PM.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Treasury auction day | 2026-12-26 | 2026-12-27 | `937773a2f308b5beefeba124f6227ad735881704a470985d8797f5879a0cc81c` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I found the trade on the Development years. I picked this version after seeing the Held-out years too, so the Development and Held-out results here are flattered.
- I also read 2009 to 2015, older years outside both periods: 108 trades, an average of +0.22 R. After that I changed how the order goes out, and I did not read those years again.
- In 2025 and 2026 it has made nothing: 26 trades, 0.0 R in all.
- The last of those was on 8 December 2026, a loss of 1.1 R. It came before the strategy joins, so the record does not count it.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data treasury-auction-day-from-2027-01-12.md -in treasury-auction-day-from-2027-01-12.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
