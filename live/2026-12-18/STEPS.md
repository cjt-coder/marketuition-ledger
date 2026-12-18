# Check Friday, 18 December 2026

## What you can confirm

- **9:44:02 AM ET**: the C plan on DIA locks in. Long, buy-stop trigger 490.40, stop 489.94, target 491.78, live until 10:00 AM ET. Seal 139 holds it, and DigiCert and Sectigo both signed seal 139 at 9:44:34 AM ET.
- **9:45:02 AM ET**: the M plan on SPY locks in. Short, trigger 714.68, stop 716.41, target 704.30, live until 10:02 AM ET. It never triggered.
- **The bars**: C's trigger traded in the 9:44 bar and its first target in the 9:48 bar. Its stop never traded.
- **The result**: the site's record takes C all out at the first target, +4.88 R after costs. The Lab's half-and-hold (half out at the first target, half held to the 4:00 PM close) makes +11.40 R after costs. The model book's own records, opened here, follow the half-and-hold.

Every record in the day's seals is accounted for. The trading program's own execution records stay private: the opening lists them as hashes only, so you can still confirm that nothing was added, changed or dropped after it was sealed.

## Steps

1. Get the ledger and go into it:
   `git clone https://github.com/cjt-coder/marketuition-ledger.git && cd marketuition-ledger`
2. Check the checker. `shasum -a 256 openkit/check_day.py` must print the `sha256` the site lists for check_day.py in https://marketuition.com/research/days.json. The checker needs only Python 3.9 or later.
3. Get both timestamp roots from their issuers and check their fingerprints:
   - DigiCert Trusted Root G4: `curl -o digicert.pem https://cacerts.digicert.com/DigiCertTrustedRootG4.crt.pem`
     SHA-256 fingerprint 55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88
   - USERTrust RSA Certification Authority (Sectigo): `curl -o usertrust.crt http://crt.usertrust.com/USERTrustRSACertificationAuthority.crt && openssl x509 -inform DER -in usertrust.crt -out sectigo.pem`
     SHA-256 fingerprint E7:93:C9:B0:2F:D8:AA:13:E2:1C:31:22:8A:CC:B0:81:19:64:3B:74:9C:89:89:64:B1:74:6D:46:C3:D4:CB:D2
   - Check each one: `openssl x509 -in digicert.pem -noout -fingerprint -sha256`
4. Get one-minute bars for DIA and SPY for the day, 9:30 AM to 4:00 PM ET, from any market data source. Save them as `bars.csv` with the columns `symbol,time_utc,open,high,low,close`. `time_utc` is the start of each minute in UTC, for example `2026-12-18T14:44:00Z` for the 9:44 AM ET bar.
5. Save the site's daily record: `curl -o daily.csv https://marketuition.com/research/daily.json`. The file is JSON, and the checker reads it as it is.
6. You need OpenSSL 3 to check the timestamps. macOS ships LibreSSL, which cannot check them: run `brew install openssl@3`, then add `--openssl "$(brew --prefix openssl@3)/bin/openssl"` to the command below. Most Linux systems already have OpenSSL 3.
7. Run:
   `python3 -B openkit/check_day.py --ledger . --day 2026-12-18 --ca digicert=digicert.pem --ca sectigo=sectigo.pem --bars bars.csv --site-daily daily.csv`

The last line should read `RESULT PASS`. `LIMITED` means the timestamps could not be checked on your machine. `FAIL` names the check that failed.

## What the checker does

1. **Seals.** All 892 seals in `live/2026-12-18/` are numbered with none missing, and each names the seal before it. Seal 1 names the last seal of 17 December.
2. **Timestamps.** Each seal has two signed timestamps, one from DigiCert and one from Sectigo. Each must verify against that seal's exact bytes and the root you fetched. The time each authority signed comes from its own reply.
3. **Opening.** `open/opening.json` rebuilds every seal from its random nonce, the hashes of the records it held and the seal before it. Each opened record must match its hash exactly, so one changed digit fails. Records were only ever added: nothing sealed was later changed or dropped.
4. **Records.** It lists each record with the first seal that held it and both authorities' signed times.
5. **Bars.** For each plan, it reports when the trigger, the first target and the stop traded in your bars, and recounts the result before costs.
6. **Site.** It reads the site's own figure for the day.

## Notes

- **Same minute.** The C plan was first sealed at 9:44:34 AM ET, and its trigger traded in the 9:44 bar. Minute bars cannot show which came first inside that minute. Trade prints with seconds can.
- **Clock gaps.** The seals run every 30 seconds from 8:35:34 AM to 4:05:04 PM ET. Eight of those 900 points had no seal of their own, all between 1:49 and 2:47 PM ET. Ten seals came 1 to 13 seconds after their point. The next seal covers each gap, and a later seal cannot change what an earlier one holds.
- **Figures.** The checker's recount from your bars comes before costs. The site's record and the Lab's figures take out costs and use the Lab's fill prices. The model book's exit record shows +11.25 R, with the second half out at 3:59 PM ET. The Lab's +11.40 R uses the 4:00 PM closing price.
