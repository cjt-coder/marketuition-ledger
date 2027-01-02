# Fund shorts: closed-end funds that open too high, from 4 January 2027

Written on 2 January 2027, before its first live session.

From the session of Monday 4 January 2027, the book includes Fund shorts. A closed-end fund trades at its own price, apart from the bonds and stocks it owns. Shortly before the open, the prices of 18 large market funds tell me what each of about 60 closed-end funds should be worth. Up to 30 of them get an order to sell short in the opening auction, with a price limit half a usual day's range above that value, so most orders never fill. What fills is bought back the same day in the closing auction, or at a stop one usual day's range above the entry.

| Strategy | Rule fixed | Added to the trading program (UTC date) | SHA-256 of the rule file |
|---|---|---|---|
| Fund shorts | 2027-01-01 | 2027-01-02 | `651bf02a4a526c212e8707da6783858215f2517d2599f1a997927eddaeb05c2a` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I fixed the rule on half of the Development days, then tested it once on the Held-out years and once on the other half. The limit of 30 orders came after those tests.
- An order is a tenth of the fund's usual opening auction, at most $10,000, so this strategy doesn't grow with the account. Each fill risks about a quarter of a unit.
- It needs an early price of SPY, TLT and HYG. When one of them is missing, there are no orders that morning.
- The list of funds for a session is made the evening before, from data known that evening.
- No trade on half days.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data fund-shorts-from-2027-01-04.md -in fund-shorts-from-2027-01-04.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
