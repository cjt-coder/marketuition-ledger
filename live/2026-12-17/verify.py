#!/usr/bin/env python3
"""Check one day's live trade seals. Standard library only; uses openssl, if installed, for the timestamps.

Usage: python3 verify.py [folder] [--cafile PATH]
Checks every seal's chain and digest, each RFC 3161 timestamp reply against the seal's exact bytes, and, once
reveal.json is published, recomputes every record's leaf and prints the first seal that contained it.
"""
import hashlib, json, pathlib, re, shutil, subprocess, sys

argv = sys.argv[1:]
cafile = None
if '--cafile' in argv:
    i = argv.index('--cafile')
    cafile = argv[i + 1]
    del argv[i:i + 2]
D = pathlib.Path(argv[0]) if argv else pathlib.Path(__file__).resolve().parent
if cafile is None:
    for c in ('/etc/ssl/cert.pem', '/etc/ssl/certs/ca-certificates.crt', '/etc/pki/tls/certs/ca-bundle.crt'):
        if pathlib.Path(c).exists():
            cafile = c
            break
ossl = shutil.which('openssl')
ok = True


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'))


def bad(msg):
    global ok
    ok = False
    print('FAIL', msg)


seals = sorted(D.glob('seal_[0-9][0-9][0-9].json'))
if not seals:
    print('no seals found in', D)
    sys.exit(1)
first_seen, prev = {}, None
for sf in seals:
    raw = sf.read_bytes()
    s = json.loads(raw)
    if prev is None:
        if s.get('previous_seal_sha256') is not None:
            bad('%s: the first seal names a predecessor' % sf.name)
    elif s.get('previous_seal_sha256') != sha(prev):
        bad('%s: does not name the seal before it' % sf.name)
    if s.get('leaves_digest') != sha('\n'.join(s['leaves']).encode()):
        bad('%s: leaves digest does not match' % sf.name)
    if s.get('event_count') != len(s['leaves']):
        bad('%s: record count does not match' % sf.name)
    times = []
    for tsr in sorted(D.glob(sf.stem + '.*.tsr')):
        name = tsr.name.split('.')[1]
        if not ossl:
            times.append('%s (openssl not found: not checked)' % name)
            continue
        text = subprocess.run([ossl, 'ts', '-reply', '-in', str(tsr), '-text'], capture_output=True, text=True).stdout
        m = re.search(r'^Time stamp: (.+)$', text, re.M)
        stamp = m.group(1).strip() if m else '?'
        if cafile:
            v = subprocess.run([ossl, 'ts', '-verify', '-data', str(sf), '-in', str(tsr), '-CAfile', cafile],
                               capture_output=True, text=True)
            good = 'Verification: OK' in (v.stdout + v.stderr)
            if not good:
                bad('%s: the %s timestamp does not verify with %s: the seal was changed, or this openssl cannot '
                    'check RFC 3161 replies (macOS LibreSSL cannot; OpenSSL 3 can)' % (sf.name, name, ossl))
            times.append('%s %s%s' % (name, stamp, '' if good else ' (not verified)'))
        else:
            times.append('%s %s (no CA bundle: signature not checked)' % (name, stamp))
    if not times:
        bad('%s: no timestamp replies' % sf.name)
    print('seal %03d: %d records; timestamps: %s' % (s['seq'], len(s['leaves']), '; '.join(times) or 'none'))
    for leaf in s['leaves']:
        first_seen.setdefault(leaf, s['seq'])
    prev = raw

last = json.loads(prev)
rv = D / 'reveal.json'
if rv.exists():
    r = json.loads(rv.read_bytes())
    shown = set()
    print('\nRevealed records, with the first seal that held each:')
    for rec in r['records']:
        leaf = sha((rec['salt'] + '\n' + canon(rec['public'])).encode())
        shown.add(leaf)
        if leaf not in first_seen:
            bad('a revealed record matches no seal: %s' % canon(rec['public']))
            continue
        print('  seal %03d  %s' % (first_seen[leaf], canon(rec['public'])))
    hidden = [x for x in last['leaves'] if x not in shown]
    if hidden:
        print('%d sealed records are not revealed' % len(hidden))
else:
    print('\nreveal.json is not published yet: the records stay sealed until after the close.')
print('\nRESULT', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
