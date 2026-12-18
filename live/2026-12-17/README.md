# Live trade seals, 2026-12-17

This folder lets anyone check, without trusting the trader, that this session's trades and their exit orders were on record while the trades were still open.

During the session, a new seal was added each time the live trading program's record changed. A seal lists one salted SHA-256 hash per record, so it reveals nothing while trades are open. Each seal carries RFC 3161 timestamp replies from two independent timestamp authorities, DigiCert and Sectigo, and names the SHA-256 of the seal before it.

The sealed records are:
- each entry fill: ticker, long or short, fill time and fill price;
- each bracket the program sent to the broker: its stop and target levels;
- each later stop or target move, and any close or cancel the program sent;
- the running count of broker fills, so the minute of each exit is on record.

The first seal covers the day's first four entry fills, sealed while all four trades were open. After that, the program's record was checked every two minutes.

The records were opened here after the close on 2026-12-17 and taken down on 2026-12-18. The seals and their timestamps are unchanged. Nothing else is published: no share counts, position sizes, entry rules, strategy names, account data or dollar results.

## Check it yourself
1. Records: `python3 verify.py` (standard library only) checks each seal's chain and digest, checks every timestamp against the seal's exact bytes, and, for any opened record, recomputes its hash and prints the first seal that held it. The timestamp check needs OpenSSL 3; macOS's built-in LibreSSL cannot check these replies.
2. Timestamps by hand: `openssl ts -reply -in seal_001.digicert.tsr -text` prints the authority's time; `openssl ts -verify -data seal_001.json -in seal_001.digicert.tsr -CAfile /etc/ssl/cert.pem` checks the signature.
3. Outcomes: for any opened record, compare its stop and target levels with public 1-minute price history for the day.
