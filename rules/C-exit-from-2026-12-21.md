# How C is counted from 21 December 2026

Written on 18 December 2026, before the change takes effect.

From the session of Monday 21 December 2026, the portfolio record counts C the way the Lab books it:

- Half the position leaves at the first target.
- The other half keeps the same stop and stays in until that stop trades or the regular session closes (4:00 PM ET, or 1:00 PM ET on an early-close day).
- Entries, stops and costs are counted exactly as before. If the stop trades before the first target, the whole position leaves there.

Sessions through 18 December 2026 stay as published, with C all out at the first target. Nothing else in how the record is counted changes.

Revised at 4:05 PM PT on 18 December 2026 to state the stop on the second half and the early-close time. The first wording, stamped at 3:58 PM PT, is in this file's history.

The two `.tsr` files beside this note are timestamps from DigiCert and Sectigo over this file's bytes. To check one: `openssl ts -verify -data C-exit-from-2026-12-21.md -in C-exit-from-2026-12-21.md.digicert.tsr -CAfile digicert.pem`, and the same for Sectigo, with the two roots named in `live/2026-12-18/STEPS.md`.
