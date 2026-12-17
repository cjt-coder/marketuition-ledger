# Live trade seals, 2026-12-17

During the session, each new fill of the live trading program was sealed here within minutes: a seal lists one salted SHA-256 hash per fill, so it reveals nothing while trades are open. Each seal file carries RFC 3161 timestamp replies from DigiCert and Sectigo, and each seal links to the one before it.

After the close, `reveal.json` publishes every fill (ticker, long or short, entry or exit, fill time, fill price) with its salt. Nothing else is ever published: no share counts, position sizes, stops, targets, strategy names or account data.

## Check it yourself
1. Timestamp: `openssl ts -reply -in seal_001.digicert.tsr -text` shows the time; `openssl ts -verify -data seal_001.json -in seal_001.digicert.tsr -CAfile <your CA bundle>` checks it.
2. Fills: for each fill in `reveal.json`, SHA-256 of (salt, a newline, then the fill as compact JSON with sorted keys) equals one leaf in the seals; `verify.py` in this folder does it for every seal.
3. Order: each seal names the SHA-256 of the seal before it, and the commit history shows when each was pushed.
