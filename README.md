# marketuition ledger

Public timestamps for https://marketuition.com.

Each release of the site publishes `manifest.json`, which lists the SHA-256 hash of every file the site serves (trade lists, packet, verifier, pages). A copy of each manifest is committed here when it is released, and `HASHES.txt` gains one line: date, the manifest's own SHA-256 and its path.

To check that a downloaded file has not changed since a given date: hash the file, find it in the manifest from that date, and compare. Git history and GitHub's push records show when each manifest first appeared here; earlier lines are never edited.

## Note, 2026-12-16
The first manifest of 2026-12-16 (`manifests/2026-12-16.json`) lists different forward trade counts for six sessions than every later manifest (2026-11-16: 8 vs 5; 11-19: 8 vs 7; 11-25: 6 vs 5; 12-01: 4 vs 2; 12-04: 4 vs 2; 12-10: 5 vs 4), and its session digests do not match the later files. The later manifests agree with each other and with the forward record as published. All files are kept unchanged.

Two manifests of 2026-12-17 (`manifests/2026-12-17T015804Z.json` and `manifests/2026-12-17T025116Z.json`) were taken down on 2026-12-18 because they described one strategy's rule. Their SHA-256 hashes stay in `HASHES.txt`, so any copy shown later can be checked against them.

## Note, 2026-12-19
From `manifests/2026-12-17T200605Z.json` on, six sessions list more forward trades than before (2026-11-16: 9 vs 5; 11-19: 8 vs 7; 11-25: 6 vs 5; 12-01: 4 vs 2; 12-04: 4 vs 2; 12-10: 6 vs 4). On 17 December I added the second unit and the same-minute add to the record, with their 12 trades back to 16 November. The release history on the site lists them by session. The very first manifest had already included the second unit; the manifests from 2026-12-16T225748Z to 2026-12-17T112535Z left it out. That accounts for the six differences in the note of 16 December.

`manifests/2026-12-17T112535Z.json` was live for part of 17 December. The site's release list leaves it out, because the next release was built from the manifest before it.

`HASHES.txt` had no lines for the seven manifests from 2026-12-17T112535Z to 2026-12-19T003603Z. I added them on 19 December. The commit history shows when each manifest first appeared here.
## Three strategies added for 2026-12-21
From the session of 21 December 2026, three Tesla strategies join the portfolio record: Tesla pullback, Tesla new high and Tesla new low. I fixed their rules and added them to the trading program on 19 December. `rules/three-strategies-from-2026-12-21.md` holds the SHA-256 of each rule file, with two timestamps.

The Development and Held-out results on the site now include them. The Live results do not change. Their trades from 6 November to 18 December 2026, counted before they joined, are listed on the site as "Before joining" and never count as Live.
## A fourth Tesla strategy added for 2026-12-21
From the same session one more Tesla strategy joins the portfolio record: Tesla failed breakout, a short that trades only after a rising month. I fixed its rule on 19 December 2026 and added it to the trading program on 20 December 2026 (UTC). `rules/tesla-failed-breakout-from-2026-12-21.md` holds the SHA-256 of its rule file, with two timestamps.

The Development and Held-out results on the site now include it, and 35 Tesla new low trades that came later on the same days no longer count. The Live results do not change.
## A holiday change, a second Tesla unit and Index trend, from 2026-12-21
From the same session the portfolio record changes in three more ways. The holiday line buys only the funds my own cash covers (`rules/holiday-line-own-cash-from-2026-12-21.md`). The four Tesla strategies carry a second unit on some days (`rules/tesla-second-unit-from-2026-12-21.md`). Index trend joins: a strategy on four index funds, two of them at half a unit (`rules/index-trend-from-2026-12-21.md`). I added the last two to the trading program on 20 December 2026 (UTC). Each note holds the SHA-256 of its rule file, with two timestamps.

The Development and Held-out results on the site now include all three changes. I had seen those results before I made the changes. The Live results do not change.
## Tesla late high and two add-ons, from 2026-12-21
From the same session three more strategies join the portfolio record. Tesla late high buys a new high of the day in the early afternoon (`rules/tesla-late-high-from-2026-12-21.md`). Two add-ons buy again after a dip trade (`rules/two-dip-add-ons-from-2026-12-21.md`). I added all three to the trading program on 21 December 2026 (UTC). Each note holds the SHA-256 of its rule files, with two timestamps.

The Development and Held-out results on the site now include them. I had seen those results before I made the change. The Live results do not change.
## Three add-ons and a second unit, from 2026-12-22
Four new parts join the portfolio record. Three are add-ons that put a second trade beside an open one: a morning short, a Tesla new high trade or a QQQ morning trade (`rules/three-add-ons-from-2026-12-22.md`). The fourth is a second unit on some Index trend shorts (`rules/index-trend-second-unit-from-2026-12-22.md`). I added them to the trading program on 21 December 2026 (UTC), after the close. The notes hold the SHA-256 of their rule files, each with two timestamps.

The Development and Held-out results on the site now include them. I had seen those results before I made the change. The Live results do not change.
## The Same-minute add, from 2026-12-22
From the same session my trading program places the Same-minute add, and the record counts it the way the program trades it (`rules/same-minute-add-from-2026-12-22.md`). Earlier sessions stay as published.
## Index failed comeback, from 2026-12-22
From the same session one more strategy joins the portfolio record. Index failed comeback sells an index fund short after an early drop, a climb back and a new turn down (`rules/index-failed-comeback-from-2026-12-22.md`). I added it to the trading program on 22 December 2026 (UTC), before the session.

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.
## Two new day trades, and a smaller size for Index trend on some days, from 2026-12-22
From the same session two more day trades join the portfolio record. Tesla turn day trades Tesla in the early afternoon on a day that turns, with a second unit when the first one works. Gap day long buys SPY or QQQ on a day that opens well up. Index trend, with its second unit, keeps its size only on days when the fund opens well up, and trades half as much on all other days. The note is `rules/day-trades-and-index-trend-days-from-2026-12-22.md`. I made the change in the trading program on 22 December 2026 (UTC), before the session.

A later release of the site will put both changes into the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.
## A release of the site on 2026-12-22
The Development and Held-out results on the site now include the changes of 22 December: Index failed comeback, Tesla turn day with its second unit, Gap day long, and Index trend at half its size on days when its fund does not open well up. I had seen those results before I made the changes.

From this release on I spread each strategy's costs evenly over its trades of a period. Daily results move by hundredths of an R and period totals stay. The Live total through 21 December reads +59.86 R instead of +59.85 R for that reason only.

From the session of 22 December on, a session's digest also covers a random key that I keep. It proves that the session's rows were fixed at that time and gives nothing away about them. I can hand out the key and the rows of a session later, and `python3 -I verify.py --session DATE FILE` checks them against the digest.
## One changed condition of Index failed comeback, from 2026-12-23
Index failed comeback may now also trade while Tesla turn day, its second unit or Gap day long is open on another ticker. Until now it traded only while nothing else was open. The note is `rules/index-failed-comeback-beside-day-trades-from-2026-12-23.md`. I made the change in the trading program on 22 December 2026, after the close and before the session.

A later release of the site will put the change into the Development and Held-out results. The Live results do not change.
## Correction of 2026-12-22
From this release on, two earlier sessions list one more forward trade than before: 2026-11-23 (3 vs 2) and 2026-12-16 (2 vs 1). Both trades belong to Short continuation add and both were losses, -1.03 R each after the site's costs. A daily script had not linked them to their parent trades, so they were missing from the record. I found the gap by comparing the site's rows with a second replay of the same rules.

The Live total through 21 December moves from +59.86 R to +57.80 R, and the total of all years from +3,617.57 R to +3,615.51 R. The digests of these two sessions change with it. The manifest lists them under `corrections`, by strategy, session and the trade's number in that session. The earlier manifests stay here unchanged.
## Same-day options beside index trades, from 2026-12-23
My trading program may now buy an option beside some of the book's trades on SPY, QQQ and IWM. It expires the same day and is sold when the trade gets out. The note is `rules/same-day-options-from-2026-12-23.md`. It says how the record will count these options. I made the change in the trading program on 23 December 2026 (UTC), after the close of 22 December and before the session.

The site does not show the options yet. A later release adds them.
## Index trend buys on fewer days, from 2026-12-24
From the session of 24 December 2026 Index trend buys only on days when its fund opens well up. Its shorts do not change. The note is `rules/index-trend-buys-on-fewer-days-from-2026-12-24.md`. That Thursday closes early and Index trend never trades on such a day, so the first session the change can touch is Monday 28 December 2026.

A later release of the site will put the change into the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Amazon failed breakdown, from 2026-12-28
From this session one more strategy joins the portfolio record. Amazon failed breakdown buys Amazon after a narrowing pattern breaks down and the break fails (`rules/amazon-failed-breakdown-from-2026-12-28.md`). I added it to the trading program before the session.

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## MDY leaves the day trades, and DIA pays its real costs, from 2026-12-28
From the session of 28 December 2026 the book no longer buys or sells shares of MDY by day, because its orders cost about 23 cents a share and the record charged two. Some of its signals can buy a same-day option on IWM instead. The note is `rules/mdy-leaves-the-day-trades-from-2026-12-28.md`.

The next release of the site takes MDY's day trades out of the Development and Held-out results and charges DIA 0.005% of the share price on top of the two cents. I had seen those results before I made the change. The Live results through 24 December stay as published.

## Overnight index trade, from 2026-12-29
From this evening one more strategy joins the portfolio record. When SPY is above its 200-day average and SPY, QQQ or IWM finishes near the low of its day, Overnight index trade buys the weakest of the three with a put underneath, and sells at the next open (`rules/overnight-index-trade-from-2026-12-29.md`).

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Late-day short, from 2026-12-29
From this session one more strategy joins the portfolio record. When at least two of SPY, QQQ, IWM and DIA stand near the low of the day between 2:50 and 3:30 PM New York time, Late-day short sells them short with a tight stop and buys them back at 3:55 PM (`rules/late-day-short-from-2026-12-29.md`).

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Month-end short in two halves, from 2026-12-31
From this session two more strategies join the portfolio record. Month-end short sells QQQ and IWM short on the last session of a month when SPY has done better than TLT in that month, and Month-end bounce add sells the second half on a bounce (`rules/month-end-short-from-2026-12-31.md`). Both go into the trading program before that session.

The next release of the site will add them to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Three related-company strategies, from 2027-01-04
From this session Related companies, Second-order companies and Related companies, wider circle join the portfolio record. Shortly before the open they look for companies that stand far from their last close, and trade smaller companies tied to them in the same direction, from the opening auction to the closing auction (`rules/related-companies-from-2027-01-04.md`).

The next release of the site will add them to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Fund shorts, from 2027-01-04
From this session Fund shorts joins the portfolio record. It sells closed-end funds short in the opening auction when they open too high for what they own, and buys them back in the closing auction (`rules/fund-shorts-from-2027-01-04.md`).

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Lithium shorts, from 2027-01-04
From this session Lithium shorts joins the portfolio record. It sells US lithium stocks short in the opening auction after lithium has fallen hard in China that day, and buys them back in the closing auction (`rules/lithium-shorts-from-2027-01-04.md`).

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Treasury auction day, from 2027-01-12
From this session one more strategy joins the portfolio record. Treasury auction day buys TLT on days when the US Treasury sells 10-year notes or 30-year bonds, once the price breaks its high from the half hour before the sale closes (`rules/treasury-auction-day-from-2027-01-12.md`). It is already in the trading program.

The next release of the site will add it to the Development and Held-out results. I had seen those results before I made the change. The Live results do not change.

## Rule change from 2026-12-21
From the session of 21 December 2026, the portfolio record counts C the way the Lab books it: half out at the first target, the other half held until its stop trades or the session closes. Earlier sessions stay as published. The note and its two timestamps, made on 18 December 2026, are in `rules/`.
