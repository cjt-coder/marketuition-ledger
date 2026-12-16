# marketuition ledger

Public timestamps for https://marketuition.com.

Each release of the site publishes `manifest.json`, which lists the SHA-256 hash of every file the site serves (trade lists, packet, verifier, pages). A copy of each manifest is committed here when it is released, and `HASHES.txt` gains one line: date, the manifest's own SHA-256 and its path.

To check that a downloaded file has not changed since a given date: hash the file, find it in the manifest from that date, and compare. Git history and GitHub's push records show when each manifest first appeared here; earlier lines are never edited.
