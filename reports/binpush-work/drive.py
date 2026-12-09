import os, sys, json, subprocess, time

BASE = os.path.expanduser('~/workspace/xxxsl-binpush')
STAGE = os.path.join(BASE, 'binaries-chunks')
STATE_F = os.path.join(BASE, 'work', 'state.json')
LEDGER = os.path.expanduser('~/workspace/xxxsl-wiring/BINARY_PUSH_LEDGER.md')
GH = '/opt/hatch/bin/github'
OWNER, REPO, BRANCH = 'mhvnsnt', 'XXXSL', 'main'

def load_state():
    if os.path.exists(STATE_F):
        return json.load(open(STATE_F))
    return {}

def save_state(s):
    tmp = STATE_F + '.tmp'
    json.dump(s, open(tmp, 'w'), indent=1)
    os.replace(tmp, STATE_F)

def ledger(text):
    with open(LEDGER, 'a') as f:
        f.write(text)
    print(text, flush=True)

def run(cmd, timeout=600):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, '', 'TIMEOUT'
    except Exception as e:
        return -2, '', f'EXC {e}'

def parse_sha(stdout):
    try:
        d = json.loads(stdout)
        t = d['result']['content'][0]['text']
        j = json.loads(t)
        return j['object']['sha']
    except Exception:
        return None

def push_paths(relpaths, message):
    """Push staged files (repo-relative paths) in one snapshot call. Retry once."""
    pf = os.path.join(BASE, 'work', 'paths.bin')
    with open(pf, 'wb') as f:
        for rp in relpaths:
            f.write(rp.encode() + b'\x00')
    cmd = [GH, 'push-files', '--owner', OWNER, '--repo', REPO, '--branch', BRANCH,
           '--message', message, '--source-dir', BASE, '--paths-file', pf]
    for attempt in (1, 2):
        rc, out, err = run(cmd)
        sha = parse_sha(out) if rc == 0 else None
        if rc == 0 and sha:
            return sha
        print(f'push attempt {attempt} failed rc={rc} out={out[:300]} err={err[:300]}', flush=True)
        time.sleep(5)
    return None

def read_tool(name, args):
    rc, out, err = run([GH, 'call-read-tool', '--name', name, '--arguments-json', json.dumps(args)], timeout=300)
    if rc != 0:
        return None
    try:
        return json.loads(out)['result']['content']
    except Exception:
        return None

def verify_slug(slug, state):
    """Compare remote dir listing sizes + manifest sha against local manifest."""
    man = json.load(open(os.path.join(STAGE, slug, 'manifest.json')))
    content = read_tool('get_file_contents', {'owner': OWNER, 'repo': REPO, 'path': f'binaries-chunks/{slug}'})
    if not content:
        return False, 'dir read failed'
    try:
        listing = json.loads(content[0]['text'])
    except Exception:
        return False, 'dir listing unparsable'
    remote = {e['name']: e.get('size') for e in listing if e['type'] == 'file'}
    expected = {}
    if 'files' in man:  # recovery group manifest
        for fe in man['files']:
            for p in fe['pieces']:
                expected[p['file']] = p['b64_size']
    else:
        for p in man['pieces']:
            expected[p['file']] = p['b64_size']
    expected['manifest.json'] = os.path.getsize(os.path.join(STAGE, slug, 'manifest.json'))
    bad = []
    for name, size in expected.items():
        if remote.get(name) != size:
            bad.append(f'{name}: remote={remote.get(name)} expected={size}')
    extra = [n for n in remote if n not in expected]
    if bad:
        return False, '; '.join(bad[:5])
    # manifest content check: read it back and compare whole-file sha field(s)
    mc = read_tool('get_file_contents', {'owner': OWNER, 'repo': REPO, 'path': f'binaries-chunks/{slug}/manifest.json'})
    mtext = ''
    if mc:
        for item in mc:
            r = item.get('resource') or {}
            if r.get('text'):
                mtext = r['text']
            elif item.get('text') and 'sha256' in item.get('text', ''):
                mtext = item['text']
    sha_ok = man.get('sha256', '') in mtext if man.get('sha256') else all(fe['sha256'] in mtext for fe in man.get('files', []))
    if not sha_ok:
        return False, 'manifest sha not found in read-back'
    note = f'all {len(expected)} files size-match; manifest sha verified'
    if extra:
        note += f'; extra remote files: {extra}'
    return True, note

def ensure_ledger_header(state):
    if not os.path.exists(LEDGER):
        ledger('# Binary Push Ledger — mhvnsnt/XXXSL main, binaries-chunks/\n\n'
               'Reassembly per slug: see manifest.json in each slug directory.\n')
    if not state.get('_stage2_header'):
        ledger('\n## Stage 2 — big files, 8 MiB pieces, one .b64 per piece\n')
        state['_stage2_header'] = True
        save_state(state)

def do_manifest(slug, state):
    st = state.setdefault(slug, {'pieces': {}})
    if st.get('manifest_sha'):
        return True
    sha = push_paths([f'binaries-chunks/{slug}/manifest.json'],
                     f'Binary liberation stage 2: manifest for {slug}')
    if not sha:
        ledger(f'- {slug}: MANIFEST PUSH FAILED after retry')
        return False
    st['manifest_sha'] = sha
    save_state(state)
    print(f'{slug} manifest -> {sha[:12]}', flush=True)
    return True

def do_piece(slug, pname, state, message=None):
    st = state.setdefault(slug, {'pieces': {}})
    if pname in st['pieces']:
        return True
    sha = push_paths([f'binaries-chunks/{slug}/{pname}'],
                     message or f'Binary liberation stage 2: {slug} {pname}')
    if not sha:
        ledger(f'- {slug}: PIECE {pname} PUSH FAILED after retry')
        return False
    st['pieces'][pname] = sha
    save_state(state)
    print(f'{slug} {pname} -> {sha[:12]}', flush=True)
    return True

def finish_slug(slug, state, label):
    st = state.setdefault(slug, {'pieces': {}})
    if st.get('complete'):
        return
    ok, note = verify_slug(slug, state)
    man = json.load(open(os.path.join(STAGE, slug, 'manifest.json')))
    npieces = man.get('piece_count') or sum(fe['piece_count'] for fe in man.get('files', []))
    shas = [st.get('manifest_sha', '')] + list(st['pieces'].values())
    ledger(f'- **{label}** (`{slug}`): {npieces} pieces, {man["total_size"]} bytes total. '
           f'Commits: {", ".join(s[:12] for s in shas if s)}. '
           f'Verified: {"YES — " + note if ok else "NO — " + note}')
    st['complete'] = True
    st['verified'] = ok
    save_state(state)

if __name__ == '__main__':
    print('drive.py library loaded ok')
