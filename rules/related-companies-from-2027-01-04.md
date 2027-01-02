# Related companies, Second-order companies and Related companies, wider circle: three morning trades in smaller companies, from 4 January 2027

Written on 2 January 2027, before their first live session.

From the session of Monday 4 January 2027, the book includes three related strategies. Shortly before the open they look for companies that stand at least one usual day's range away from their last close, with real trading behind the move. They then trade smaller companies tied to the mover, in the same direction, long or short. Every order goes into the opening auction with a price limit, so a stock that has already made most of the move is left alone. What fills is closed the same day in the closing auction, or at a stop one usual day's range from the entry.

- Related companies trades up to ten smaller companies in the mover's own line of business. Each line of business on one side risks one unit, split evenly over its stocks.
- Second-order companies trades up to ten in another line of business with a known tie to the mover, such as a supplier or a customer, and neighbouring retailers. Each line of business on one side risks half a unit. It stays out of a line that Related companies trades on the same side that morning.
- Related companies, wider circle adds medium-sized and small movers, smaller followers, companies whose annual reports describe the same business, and recent listings. Each line of business on one side risks one unit, split evenly over its stocks. It leaves out every stock the other two chose that morning and every line they trade on the same side, and sends at most twelve orders.

| Strategy | Rule fixed | Added to the trading program (UTC date) | SHA-256 of the rule file |
|---|---|---|---|
| Related companies | 2026-12-30 | 2027-01-02 | `9d65d4963cb1c71e102620b9bfe1aa60ba22d4296c26412500ea22525292a10b` |
| Second-order companies | 2026-12-30 | 2027-01-02 | `32eacdd345a745282f6f28a0d7f14daa874ad33788c5ea3835ba0981a2f40fa2` |
| Related companies, wider circle | 2027-01-01 | 2027-01-02 | `8275e595935b50bab30492c196a6d754872a5968d736c4803deec08d6c629d05` |

- The rule files stay private. Each holds the written rule, the code and a random value. If I publish one later, anyone can hash it and compare.
- Related companies: I fixed the rule on half of the Development days, then tested it once on the Held-out years and once on the other half. I added the stop after those tests.
- Second-order companies: a wider version failed on the Held-out years. I kept only the ties that had paid there, so its Held-out result is flattered. I then tested the ties I kept once more, on the half of the Development days I hadn't used.
- Related companies, wider circle: I fixed the rule on half of the Development days, then tested it once on the Held-out years and once on the other half. The limit of twelve orders came after those tests.
- The list of tied companies for a session is made the evening before, from data known that evening.
- No trade on half days.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data related-companies-from-2027-01-04.md -in related-companies-from-2027-01-04.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
