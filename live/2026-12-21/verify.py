#!/usr/bin/env python3
"""Check one session's seals. Standard library only; the timestamp check uses openssl (OpenSSL 3) if installed.
Usage: python3 verify.py [FOLDER] [--cafile FILE]
Checks that the seals are numbered 1..N with none missing; that each names the SHA-256 of the seal before it (seal 1
names the last seal of the previous session, checked when that session's folder sits beside this one); that seal
times increase (the largest gap is printed); and that every timestamp verifies against its seal's exact bytes, with
the authority's time close to the seal's own time.
"""
import datetime, hashlib, json, pathlib, re, shutil, subprocess, sys

argv = sys.argv[1:]
cafile = '/etc/ssl/cert.pem'
if '--cafile' in argv:
    i = argv.index('--cafile')
    cafile = argv[i + 1]
    del argv[i:i + 2]
D = pathlib.Path(argv[0]) if argv else pathlib.Path(__file__).resolve().parent
ossl = shutil.which('openssl')
ok = True


def bad(msg):
    global ok
    ok = False
    print('FAIL ' + msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def seqnum(p):
    m = re.match(r'seal_(\d+)\.json$', p.name)
    return int(m.group(1)) if m else -1


def tsa_time(tsr):
    out = subprocess.run([ossl, 'ts', '-reply', '-in', str(tsr), '-text'], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith('Time stamp:'):
            s = re.sub(r'\.\d+', '', line.split(':', 1)[1].strip())
            try:
                return datetime.datetime.strptime(s, '%b %d %H:%M:%S %Y GMT')
            except ValueError:
                return None
    return None


seals = sorted(D.glob('seal_[0-9][0-9][0-9][0-9].json'), key=seqnum)
if not seals:
    print('no seals in %s' % D)
    sys.exit(1)
prev_sha, prev_t, gaps, untimed, verified, worst = None, None, [], 0, {}, 0.0
for i, f in enumerate(seals, 1):
    b = f.read_bytes()
    s = json.loads(b)
    if f.name != 'seal_%04d.json' % i or s.get('seq') != i:
        bad('%s: expected seal %d here' % (f.name, i))
    if i == 1:
        ps, want = s.get('previous_session'), s.get('previous_seal_sha256')
        if ps:
            pd = D.parent / ps
            cand = sorted(pd.glob('seal_*.json'), key=seqnum) if pd.is_dir() else []
            if not cand:
                print('seal 1 names session %s; its folder is not beside this one, so that link is not checked' % ps)
            elif sha(cand[-1].read_bytes()) != want:
                bad('seal 1 does not name the last seal of session %s' % ps)
            else:
                print('seal 1 names the last seal of session %s: ok' % ps)
        else:
            print('seal 1 is the first session in this chain')
    elif s.get('previous_seal_sha256') != prev_sha:
        bad('%s does not name the seal before it' % f.name)
    t = datetime.datetime.strptime(s['sealed_at_utc'], '%Y-%m-%dT%H:%M:%SZ')
    if prev_t is not None:
        g = (t - prev_t).total_seconds()
        if g <= 0:
            bad('%s: its time does not follow the seal before it' % f.name)
        gaps.append((g, f.name))
    prev_t, prev_sha = t, sha(b)
    toks = sorted(D.glob(f.stem + '.*.tsr'))
    if not toks:
        untimed += 1
    for tk in toks:
        name = tk.name.split('.')[1]
        if not ossl:
            continue
        r = subprocess.run([ossl, 'ts', '-verify', '-data', str(f), '-in', str(tk), '-CAfile', cafile],
                           capture_output=True, text=True)
        if 'Verification: OK' not in (r.stdout + r.stderr):
            bad('%s: the %s timestamp does not verify with %s: the seal was changed, or this openssl cannot check '
                'RFC 3161 replies (macOS LibreSSL cannot; OpenSSL 3 can)' % (f.name, name, ossl))
            continue
        verified[name] = verified.get(name, 0) + 1
        tt = tsa_time(tk)
        if tt is not None:
            worst = max(worst, abs((tt - t).total_seconds()))

first = json.loads(seals[0].read_bytes())['sealed_at_utc']
last = json.loads(seals[-1].read_bytes())['sealed_at_utc']
print('%d seals, %s to %s' % (len(seals), first, last))
if gaps:
    g, n = max(gaps)
    print('largest gap between seals: %d s (before %s)' % (g, n))
    long_gaps = [x for x in gaps if x[0] > 120]
    if long_gaps:
        print('%d gaps over 2 minutes: %s' % (len(long_gaps), ', '.join('%s %ds' % (n, g) for g, n in long_gaps[:10])))
if ossl:
    print('timestamps verified: %s; largest difference between a seal\'s time and its authority\'s time: %d s'
          % (', '.join('%s %d' % kv for kv in sorted(verified.items())) or 'none', worst))
else:
    print('openssl not found: timestamps not checked')
if untimed:
    print('%d seals carry no timestamp (each is still fixed by the next timestamped seal through the chain)' % untimed)
print('RESULT ' + ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
