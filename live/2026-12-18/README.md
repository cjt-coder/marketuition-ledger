# Session seals, 2026-12-18

These seals let anyone check that this session's trading record was fixed while the session ran, without the record being shown.

From before the open until after the close, a seal is added every 30 seconds. Each seal holds one commitment: a SHA-256 hash of the session's complete record at that moment, mixed with a fresh random value. The record holds the trading program's plan for each strategy it runs, each trade from its plan to its exit, whether or not an order went to the broker, and the program's orders and fills. After the close, one more seal adds the day's booked results for the whole book. Seals are made on a fixed clock and each commitment looks random, so the seals show nothing about the strategies: not the markets, not the number of trades, not when anything happened.

Each seal carries RFC 3161 timestamps from two independent timestamp authorities, DigiCert and Sectigo, and names the SHA-256 of the seal before it. The first seal of a session names the last seal of the session before. No seal can be changed, removed, inserted or back-dated without breaking the chain. Seals are published here about every minute.

The record itself stays private. If it is shown to a reviewer, every commitment can be recomputed from it, which proves the record existed, complete, at each seal's time.

## Check it yourself
1. `python3 verify.py` (standard library only) checks the numbering, the chain, the timing and every timestamp against its seal's exact bytes. The timestamp check needs OpenSSL 3; macOS's built-in LibreSSL cannot check these replies.
2. Timestamps by hand: `openssl ts -reply -in seal_0001.digicert.tsr -text` prints the authority's time; `openssl ts -verify -data seal_0001.json -in seal_0001.digicert.tsr -CAfile /etc/ssl/cert.pem` checks the signature.

## Opened on 18 December
This session's plans and model trades are opened in `open/opening.json`. The trading program's own execution records stay private: the opening lists them as hashes only, so the seals still show nothing was added, changed or dropped. To check the day yourself, follow [STEPS.md](STEPS.md).
