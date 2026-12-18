#!/usr/bin/env python3
"""Check one opened trading day in this public ledger. Python 3.9+ standard library only.
The timestamp check needs OpenSSL 3 (macOS's built-in LibreSSL cannot check RFC 3161 replies).

Run it from the ledger folder:
  python3 -B openkit/check_day.py --ledger . --day 2026-12-18 \\
      --ca digicert=digicert.pem --ca sectigo=sectigo.pem --bars bars.csv --site-daily daily.csv

What it checks:
 1. Seals. live/DAY/seal_NNNN.json are numbered 1..N with none missing. Each names the SHA-256 of the seal
    before it. Seal 1 names the last seal of the session before, when that folder is present.
 2. Timestamps. Each seal's two RFC 3161 replies verify against that seal's exact bytes and the root
    certificate you give with --ca NAME=FILE. The time each authority signed is read from its reply.
 3. Opening. live/DAY/open/opening.json rebuilds every seal's commitment from the seal's nonce, its root and
    the link to the seal before. It rebuilds every root from its record hashes and every opened record's hash
    from its salt and the record. Each record hash a seal held is either opened or listed as kept private.
    Records are only ever added: nothing sealed is later changed or dropped.
 4. Report. Each record with the first seal that held it and both authorities' signed times, then each
    setup: when it was locked in, its levels, and when each later step was sealed.
 5. --bars (optional, one-minute bars you fetch yourself): when each trigger, target and stop traded.
 6. --site-daily (optional, the site's research/daily.json or a date,net_r CSV): the site's figure for the day.
RESULT PASS means steps 1 to 3 passed. LIMITED means the timestamps could not be checked here.
FAIL means a check failed.
"""
import argparse
import concurrent.futures
import csv
import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

NY = ZoneInfo('America/New_York')
UTC = dt.timezone.utc
FAILS = []


def fail(msg):
    FAILS.append(msg)
    print('FAIL ' + msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'))


def seqnum(p):
    m = re.fullmatch(r'seal_(\d+)\.json', p.name)
    return int(m.group(1)) if m else None


def utc(s):
    t = dt.datetime.fromisoformat(s.strip().replace('Z', '+00:00'))
    return (t if t.tzinfo else t.replace(tzinfo=UTC)).astimezone(UTC)


def et(t, seconds=True):
    return t.astimezone(NY).strftime('%H:%M:%S' if seconds else '%H:%M')


def session_open(day):
    return dt.datetime.combine(dt.date.fromisoformat(day), dt.time(9, 30), NY).astimezone(UTC)


def num(x):
    return ('%.4f' % x).rstrip('0').rstrip('.') if isinstance(x, (int, float)) else str(x)


def tsa_time(ossl, tsr):
    out = subprocess.run([ossl, 'ts', '-reply', '-in', str(tsr), '-text'], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith('Time stamp:'):
            s = re.sub(r'\.\d+', '', line.split(':', 1)[1].strip())
            try:
                return dt.datetime.strptime(s, '%b %d %H:%M:%S %Y GMT').replace(tzinfo=UTC)
            except ValueError:
                return None
    return None


def check_token(ossl, seal_file, tsr, cafile):
    r = subprocess.run([ossl, 'ts', '-verify', '-data', str(seal_file), '-in', str(tsr), '-CAfile', str(cafile)],
                       capture_output=True, text=True)
    return 'Verification: OK' in (r.stdout + r.stderr), tsa_time(ossl, tsr)


def label(rec, day):
    k, lst = rec.get('kind'), rec.get('list')
    base = session_open(day)
    def at_min(m):
        return et(base + dt.timedelta(minutes=float(m)), False) if isinstance(m, (int, float)) else '?'
    if k == 'ARM':
        side = 'long' if rec.get('side') == 1 else 'short'
        kind = {'STOP': ('buy' if side == 'long' else 'sell') + '-stop entry'}.get(rec.get('entry_type'), 'entry')
        extra = ''.join(x for x in (
            ('; %s-minute chart' % rec['bar_size']) if rec.get('bar_size') else '',
            ('; setup bar %s ET' % at_min(rec['setup_minute'])) if rec.get('setup_minute') is not None else ''))
        return ('LOCKED IN: %s, %s %s, stop %s, target %s; may trigger until %s ET%s'
                % (side, kind, num(rec.get('entry')), num(rec.get('stop')), num(rec.get('target')),
                   at_min(rec.get('expiry')), extra))
    if k == 'REPLACE_STOP':
        return 'stop moved to %s' % num(rec.get('new_stop'))
    if k == 'REPLACE_TARGET':
        return 'target confirmed at %s' % num(rec.get('new_target'))
    if k == 'fill':
        return 'TRIGGERED: model entry at %s (trigger %s)' % (num(rec.get('px')), num(rec.get('entry')))
    if k == 'CANCEL':
        return 'canceled: %s' % rec.get('reason')
    if k == 'CLOSE':
        return 'rest closed: %s' % rec.get('reason')
    if k == 'exit':
        return ('EXIT: part out at %s in the %s ET bar, rest held to %s ET; the model book\'s own figure %+.2f R'
                % (num(rec.get('partial_price')), at_min(rec.get('partial_minute')),
                   et(base + dt.timedelta(seconds=float(rec.get('observed_exit_time') or 0)), False), rec.get('R') or 0))
    if lst:
        return '%s: %s' % (lst.replace('_', ' '), rec.get('reason'))
    if rec.get('record') == 'opening':
        return 'OPENING ENTRY: %s session, strategy lines %s, recording from %s ET' % (
            rec.get('mode'), ', '.join(rec.get('model_lines') or []), et(utc(rec['start_at_utc'])))
    return canon(rec)[:120]


def when(rec):
    for key in ('wall_utc', 'time_utc', 'start_at_utc'):
        if isinstance(rec.get(key), str):
            return utc(rec[key])
    return None


def read_bars(paths):
    bars = {}
    for path in paths:
        with open(path, encoding='utf-8-sig', newline='') as f:
            rows = csv.reader(f)
            head = [re.sub('[^a-z0-9]', '', h.lower()) for h in next(rows)]
            tcol = next((i for i, h in enumerate(head) if h in ('minuteutc', 'timeutc', 'timestamp', 'datetime', 'time',
                                                                'minute', 'timeet', 'datetimeet', 'minuteet')), None)
            if tcol is None or not {'open', 'high', 'low', 'close'} <= set(head):
                sys.exit('bars: %s needs a time column and open, high, low, close' % path)
            is_et = head[tcol].endswith('et')
            scol = next((i for i, h in enumerate(head) if h in ('symbol', 'ticker')), None)
            for row in rows:
                if not row:
                    continue
                r = dict(zip(head, row))
                t = dt.datetime.fromisoformat(row[tcol].strip().replace('Z', '+00:00'))
                if t.tzinfo is None:
                    t = t.replace(tzinfo=NY if is_et else UTC)
                sym = (row[scol] if scol is not None else Path(path).stem).strip().upper()
                bars[sym, t.astimezone(UTC).replace(second=0, microsecond=0)] = tuple(float(r[k]) for k in ('open', 'high', 'low', 'close'))
    return bars


def site_figure(path, day):
    text = Path(path).read_text(encoding='utf-8-sig')
    if text.lstrip().startswith('{'):
        d = json.loads(text)
        if 'sessions' in d and 'actual' in d and day in d['sessions']:
            i = d['sessions'].index(day)
            cum = [float(x) for x in d['actual']['by_session']]
            return cum[i + 1] - cum[i]
        return None
    for row in csv.DictReader(text.splitlines()):
        keys = {k.lower().strip(): v for k, v in row.items()}
        if (keys.get('date') or keys.get('day')) == day:
            return float(keys.get('net_r') or keys.get('net'))
    return None


def main():
    ap = argparse.ArgumentParser(description='Check one opened trading day in this public ledger.')
    ap.add_argument('--ledger', default='.', type=Path)
    ap.add_argument('--day', required=True, help='YYYY-MM-DD')
    ap.add_argument('--ca', action='append', default=[], metavar='NAME=FILE')
    ap.add_argument('--bars', action='append', default=[], type=Path)
    ap.add_argument('--site-daily', type=Path)
    ap.add_argument('--openssl', default=shutil.which('openssl'))
    a = ap.parse_args()
    day, D = a.day, a.ledger / 'live' / a.day
    files = sorted((p for p in D.glob('seal_*.json') if seqnum(p)), key=seqnum)
    if not files:
        sys.exit('no seals in %s' % D)
    if 'leaves' in json.loads(files[0].read_bytes()):
        sys.exit('This day uses the earlier seal format. Run: python3 -B %s' % (D / 'verify.py'))
    print('== 1. Seals, %s' % day)
    seals, prev = [], None
    for i, f in enumerate(files, 1):
        b = f.read_bytes()
        s = json.loads(b)
        if seqnum(f) != i or s.get('seq') != i:
            fail('%s: expected seal %d here' % (f.name, i))
        if i == 1:
            ps = s.get('previous_session')
            cand = sorted((p for p in (D.parent / ps).glob('seal_*.json') if seqnum(p)), key=seqnum) if ps else []
            if not ps:
                print('seal 1 starts the chain')
            elif not cand:
                print('seal 1 names session %s; that folder is not here, so that link is not checked' % ps)
            elif sha(cand[-1].read_bytes()) != s.get('previous_seal_sha256'):
                fail('seal 1 does not name the last seal of session %s' % ps)
            else:
                print('seal 1 names the last seal of session %s (%s): ok' % (ps, cand[-1].name))
        elif s.get('previous_seal_sha256') != prev:
            fail('%s does not name the seal before it' % f.name)
        prev = sha(b)
        seals.append((f, s, utc(s['sealed_at_utc'])))
    times = [t for _, _, t in seals]
    if any(b <= a_ for a_, b in zip(times, times[1:])):
        fail('seal times do not always increase')
    print('%d seals in an unbroken chain, %s to %s ET' % (len(seals), et(times[0]), et(times[-1])))
    first = times[0]
    points = int((times[-1] - first).total_seconds() // 30) + 1
    slots = {int((t - first).total_seconds() // 30) for t in times}
    empty = [first + dt.timedelta(seconds=30 * k) for k in range(points) if k not in slots]
    late = [(f.name, int((t - first).total_seconds()) % 30) for f, _, t in seals if int((t - first).total_seconds()) % 30]
    print('30-second clock: %d points; %d had no seal of their own (the next seal covers them)%s' % (
        points, len(empty), (': ' + ', '.join(et(t) for t in empty[:12]) + ' ET') if empty else ''))
    if late:
        print('seals off the clock point: ' + ', '.join('%s +%d s' % x for x in late[:12]))

    print('\n== 2. Timestamps')
    cas = dict(x.split('=', 1) for x in a.ca)
    names = sorted(cas) or sorted({p.name.split('.')[1] for p in D.glob('seal_*.*.tsr')})
    stamps, limited = {}, False
    ver = subprocess.run([a.openssl, 'version'], capture_output=True, text=True).stdout.strip() if a.openssl else ''
    if not ver or 'LibreSSL' in ver:
        limited = True
        print('timestamps not checked: needs OpenSSL 3 (found: %s). Install OpenSSL 3 and pass --openssl PATH.' % (ver or 'none'))
    else:
        jobs = {}
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            for f, s, _ in seals:
                for n in names:
                    tsr = D / ('%s.%s.tsr' % (f.stem, n))
                    if not tsr.exists():
                        fail('%s has no %s timestamp' % (f.name, n))
                        continue
                    jobs[pool.submit(check_token, a.openssl, f, tsr, cas.get(n, '/etc/ssl/cert.pem'))] = (s['seq'], n, f.name)
            for fut, (seq, n, fname) in jobs.items():
                ok, t = fut.result()
                if not ok:
                    fail('%s: the %s timestamp does not verify against this seal and root' % (fname, n))
                stamps[seq, n] = t
        worst = max((abs((stamps[s['seq'], n] - t).total_seconds()) for _, s, t in seals for n in names
                     if stamps.get((s['seq'], n))), default=0)
        print('%s with %s; %s; largest gap between a seal\'s own time and an authority\'s signed time: %d s' % (
            ', '.join('%s %d of %d verified' % (n, sum(1 for (q, m), v in stamps.items() if m == n and v), len(seals))
                      for n in names), ver, 'each root given with --ca' if cas else 'roots from /etc/ssl/cert.pem', worst))

    print('\n== 3. Opening')
    op = json.loads((D / 'open' / 'opening.json').read_text(encoding='utf-8'))
    ticks = op['ticks']
    if [t['seq'] for t in ticks] != list(range(1, len(seals) + 1)):
        fail('opening.json does not list one nonce and root for each seal')
    roots = {}
    for r in op['roots']:
        lv = r['leaves']
        if lv != sorted(set(lv)) or sha('\n'.join(lv).encode()) != r['root']:
            fail('a root does not rebuild from its record hashes')
        roots[r['root']] = set(lv)
    for (f, s, _), t in zip(seals, ticks):
        link = s.get('previous_seal_sha256') or 'none'
        if sha((t['nonce'] + '\n' + t['root'] + '\n' + link).encode()) != s['commitment']:
            fail('%s: its commitment does not rebuild from the opening' % f.name)
        if t['root'] not in roots:
            fail('%s: its root is not listed' % f.name)
    opened = {}
    for rec in op['records']:
        if sha((rec['salt'] + '\n' + canon(rec['record'])).encode()) != rec['leaf']:
            fail('an opened record does not match its hash')
        opened[rec['leaf']] = rec
    private = {w['leaf']: w for w in op.get('kept_private', [])}
    held = set().union(*roots.values()) if roots else set()
    if held - set(opened) - set(private):
        fail('%d sealed record hashes are neither opened nor listed as kept private' % len(held - set(opened) - set(private)))
    if (set(opened) | set(private)) - held:
        fail('the opening lists records no seal ever held')
    firsts, seen = {}, set()
    for t in ticks:
        cur = roots.get(t['root'], set())
        if not seen <= cur:
            fail('seal %d drops a record held by an earlier seal' % t['seq'])
        for leaf in cur - seen:
            firsts[leaf] = t['seq']
        seen = cur
    print('%d commitments rebuilt; %d roots; %d records opened; %d kept private as hashes; records only ever added'
          % (len(ticks), len(roots), len(opened), len(private)))

    print('\n== 4. Records, by when each was first sealed (times New York)')
    sealed_at = {s['seq']: t for _, s, t in seals}
    def stamp_text(seq):
        own = ', '.join('%s %s' % (n, et(stamps[seq, n])) for n in names if stamps.get((seq, n)))
        return 'seal %d at %s%s' % (seq, et(sealed_at[seq]), (' (signed: %s)' % own) if own else '')
    rows = sorted(list(opened.values()) + list(private.values()), key=lambda r: (firsts.get(r['leaf'], 0), r.get('set', '')))
    for r in rows:
        rec = r.get('record')
        if rec is None:
            print('  [%s] kept private (hash only) | %s' % (r.get('set'), stamp_text(firsts[r['leaf']])))
            continue
        w = when(rec)
        who = ('%s %s' % (rec.get('line', ''), rec.get('chart', ''))).strip()
        print('  %s%s %s | %s' % (('[%s] ' % who) if who else '', et(w) if w else '', label(rec, day), stamp_text(firsts[r['leaf']])))

    print('\n== 5. Setups')
    book = [r['record'] for r in opened.values() if r.get('set') == 'book']
    bars = read_bars(a.bars) if a.bars else None
    for arm in sorted((x for x in book if x.get('kind') == 'ARM'), key=lambda x: x['wall_utc']):
        line, chart, side = arm.get('line'), arm.get('chart'), arm.get('side')
        mine = sorted((x for x in book if x.get('line') == line and x.get('chart') == chart), key=lambda x: x['wall_utc'])
        leaf_of = {canon(r['record']): r['leaf'] for r in opened.values()}
        seq = firsts[leaf_of[canon(arm)]]
        print('%s on %s, %s: locked in %s ET; first held by %s' % (line, chart, 'long' if side == 1 else 'short',
                                                                   et(utc(arm['wall_utc'])), stamp_text(seq)))
        print('  trigger %s, stop %s, target %s' % (num(arm['entry']), num(arm['stop']), num(arm['target'])))
        fill = next((x for x in mine if x.get('kind') == 'fill'), None)
        cancel = next((x for x in mine if x.get('kind') == 'CANCEL'), None)
        ext = next((x for x in mine if x.get('kind') == 'exit'), None)
        if bars is None:
            print('  give --bars to check when the trigger, target and stop traded')
            continue
        start = utc(arm['wall_utc']).replace(second=0, microsecond=0)
        mins = sorted(t for (s, t) in bars if s == chart and t >= start)
        if not mins:
            print('  no bars for %s after the lock-in' % chart)
            continue
        hit = lambda t, lvl, up: bars[chart, t][1] >= lvl if up else bars[chart, t][2] <= lvl
        long_ = side == 1
        end = utc(cancel['wall_utc']) if cancel else mins[-1] + dt.timedelta(minutes=1)
        trig = next((t for t in mins if t < end and hit(t, arm['entry'], long_)), None)
        if trig is None:
            print('  bars: the trigger did not trade before %s ET: not triggered, as recorded' % et(end, False))
            continue
        same = trig == sealed_at[seq].replace(second=0, microsecond=0)
        print('  bars: the trigger traded in the %s ET bar%s' % (et(trig, False),
              ' (the same minute as the seal: one-minute bars cannot show which came first; trade prints can)' if same
              else ' (after the seal)' if trig > sealed_at[seq] else ' (BEFORE the seal)'))
        stops = [arm['stop']] + [x['new_stop'] for x in mine if x.get('kind') == 'REPLACE_STOP']
        tgt = next((t for t in mins if t >= trig and hit(t, arm['target'], long_)), None)
        stop_lvl = max(stops) if long_ else min(stops)
        touched = next((t for t in mins if t >= trig and hit(t, stop_lvl, not long_)), None)
        ext_lvl = (min if long_ else max)(bars[chart, t][2 if long_ else 1] for t in mins if t >= trig)
        print('  bars: target %s %s; stop %s %s (most adverse price from the trigger to the close: %s)' % (
            num(arm['target']), ('first traded in the %s ET bar' % et(tgt, False)) if tgt else 'did not trade',
            num(stop_lvl), ('traded in the %s ET bar' % et(touched, False)) if touched else 'never traded through the close',
            num(ext_lvl)))
        if fill and ext and tgt and ext.get('partial_price') is not None:
            close = bars[chart, mins[-1]][3]
            unit = arm['entry'] - next((x['raw_level'] for x in mine if x.get('kind') == 'REPLACE_STOP'), arm['stop'])
            gross = (0.5 * (ext['partial_price'] - fill['px']) + 0.5 * (close - fill['px'])) * (1 if long_ else -1) / abs(unit)
            first = (ext['partial_price'] - fill['px']) * (1 if long_ else -1) / abs(unit)
            print('  bars, before costs (1 R = %s, from the trigger to the stop the plan moves to):' % num(abs(unit)))
            print('    all out at the first target: %+.2f R' % first)
            print('    half out at the first target, half held to the %s ET close of %s: %+.2f R'
                  % (et(mins[-1] + dt.timedelta(minutes=1), False), num(close), gross))
    if a.site_daily:
        v = site_figure(a.site_daily, day)
        print('\n== 6. The site\'s record for %s: %s' % (day, ('%+.2f R after costs' % v) if v is not None else 'not found in that file'))
    result = 'FAIL' if FAILS else 'LIMITED' if limited else 'PASS'
    print('\nRESULT %s%s' % (result, (' (%d failed checks)' % len(FAILS)) if FAILS else ''))
    sys.exit(0 if result == 'PASS' else 3 if result == 'LIMITED' else 1)


if __name__ == '__main__':
    main()
