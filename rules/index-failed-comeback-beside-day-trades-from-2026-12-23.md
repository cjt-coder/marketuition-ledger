# Index failed comeback: one condition changes from 23 December 2026

Written on 22 December 2026, before the first session with the change.

From the session of Wednesday 23 December 2026, the strategy in `index-failed-comeback-from-2026-12-22.md` may also trade while one of the three newest day trades is open on another ticker: Tesla turn day, its second unit or Gap day long. Until now it traded only while nothing else was open. All older strategies still keep it out, and nothing else about it changes.

| Strategy | Rule fixed | Added to the trading program | SHA-256 of the rule file |
|---|---|---|---|
| Index failed comeback, one condition | 2026-12-21 | 2026-12-22 | `94d55e91a7cfc25503dca64d445f9e9d52cf57b907a6e7ead0974a12cfce686a` |

- The rule file stays private. It holds the written rule, the code and a random value. If I publish it later, anyone can hash it and compare.
- The old condition was tested before those three trades joined the book, and they started to block some of its trades. On the Development years the change brings back 32 trades with an average of +0.32 R. That is a small sample.
- I had already seen the Held-out result of the strategy as a whole.
- Sessions through 22 December 2026 stay as published.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data index-failed-comeback-beside-day-trades-from-2026-12-23.md -in index-failed-comeback-beside-day-trades-from-2026-12-23.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
