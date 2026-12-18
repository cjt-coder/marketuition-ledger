# How C is counted from 21 December 2026

Written on 18 December 2026, before the change takes effect.

From the session of Monday 21 December 2026, the portfolio record counts C the way the Lab books it: half the position out at the first target, the rest held to the 4:00 PM ET close.

Sessions through 18 December 2026 stay as published, with C all out at the first target. Nothing else in how the record is counted changes.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data C-exit-from-2026-12-21.md -in C-exit-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
