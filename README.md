# marketuition ledger

Public timestamps for https://marketuition.com.

Each release of the site publishes `manifest.json`, which lists the SHA-256 hash of every file the site serves (trade lists, packet, verifier, pages). A copy of each manifest is committed here when it is released, and `HASHES.txt` gains one line: date, the manifest's own SHA-256 and its path.

To check that a downloaded file has not changed since a given date: hash the file, find it in the manifest from that date, and compare. Git history and GitHub's push records show when each manifest first appeared here; earlier lines are never edited.

## Note, 2026-12-16
The first manifest of 2026-12-16 (`manifests/2026-12-16.json`) lists different forward trade counts for six sessions than every later manifest (2026-11-16: 8 vs 5; 11-19: 8 vs 7; 11-25: 6 vs 5; 12-01: 4 vs 2; 12-04: 4 vs 2; 12-10: 5 vs 4), and its session digests do not match the later files. The later manifests agree with each other and with the forward record as published. All files are kept unchanged.

Two manifests of 2026-12-17 (`manifests/2026-12-17T015804Z.json` and `manifests/2026-12-17T025116Z.json`) were taken down on 2026-12-18 because they described one strategy's rule. Their SHA-256 hashes stay in `HASHES.txt`, so any copy shown later can be checked against them.

## Rule change from 2026-12-21
From the session of 21 December 2026, the portfolio record counts C the way the Lab books it: half out at the first target, the other half held until its stop trades or the session closes. Earlier sessions stay as published. The note and its two timestamps, made on 18 December 2026, are in `rules/`.
