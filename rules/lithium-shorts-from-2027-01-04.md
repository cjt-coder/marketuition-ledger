# Lithium shorts: US lithium stocks after a hard fall in China, from 4 January 2027

Written on 2 January 2027, before its first live session.

From the session of Monday 4 January 2027, the book includes Lithium shorts. Lithium futures trade in Guangzhou, China, and their day ends hours before the US market opens. When the main contract falls from its open to its close by at least its usual daily move over the past 60 days, I sell the US lithium stocks short in the opening auction. They're bought back the same day in the closing auction, or at a stop three quarters of a usual day's range above the entry.

| Strategy | Rule fixed | Added to the trading program (UTC date) | SHA-256 of the rule file |
|---|---|---|---|
| Lithium shorts | 2027-01-01 | 2027-01-02 | `3848dd25aacf360dc70ada9985e5165db87393a9ff98af8394ea1d3d32d6da38` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- I fixed the rule on half of the Development days, then tested it once on the Held-out years and once on the other half. The Chinese contract has only traded since July 2023, so there are no earlier results.
- A morning risks one unit, split evenly over the stocks. I trade every US lithium stock with $5 million of trading a day that can be borrowed, usually two to four of them.
- I tested the opposite trade too, buying after a hard rise. It made too little, so I don't trade it.
- For past days I assume that the stocks I can borrow today could be borrowed then.
- About one day in five is a short day.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data lithium-shorts-from-2027-01-04.md -in lithium-shorts-from-2027-01-04.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
