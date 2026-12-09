import os, sys, json, time, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prep, drive

BASE = drive.BASE
STAGE = drive.STAGE
SRC_ROOT = os.path.expanduser('~/workspace/xxxsl-recovery/sources')
INTAKE = os.path.expanduser('~/workspace/xxxsl-recovery/intake-2026-12-06')
SIZE_F = os.path.join(BASE, 'work', 'piece_size.json')

def get_size():
    if os.path.exists(SIZE_F):
        return json.load(open(SIZE_F))['bytes']
    return 2 * 1024 * 1024

def set_size(n):
    json.dump({'bytes': n}, open(SIZE_F, 'w'))
    print(f'*** piece size now {n}', flush=True)

def push(relpaths, message):
    pf = os.path.join(BASE, 'work', 'paths.bin')
    with open(pf, 'wb') as f:
        for rp in relpaths:
            f.write(rp.encode() + b'\x00')
    cmd = [drive.GH, 'push-files', '--owner', drive.OWNER, '--repo', drive.REPO,
           '--branch', drive.BRANCH, '--message', message,
           '--source-dir', BASE, '--paths-file', pf]
    rc, out, err = drive.run(cmd, timeout=420)
    sha = drive.parse_sha(out) if rc == 0 else None
    if not sha and 'TIMEOUT' in err:
        # A timed-out push may still have landed. Check remote sizes.
        ok = True
        for rp in relpaths:
            content = drive.read_tool('get_file_contents', {'owner': drive.OWNER, 'repo': drive.REPO, 'path': rp})
            remote_size = None
            if content:
                for item in content:
                    r = item.get('resource') or {}
                    if r.get('text') is not None:
                        remote_size = len(r['text'])
            local_size = os.path.getsize(os.path.join(BASE, rp))
            if remote_size != local_size:
                ok = False
                break
        if ok:
            print(f'TIMEOUT but landed: {relpaths}', flush=True)
            return 'timeout-landed', ''
    return sha, (out + ' ' + err)

def push_retry(relpaths, message):
    sha, err = push(relpaths, message)
    if sha:
        return sha, ''
    time.sleep(5)
    sha, err = push(relpaths, message)
    return sha, err

def prep_single(src, slug):
    prep.PIECE = get_size()
    d = os.path.join(STAGE, slug)
    shutil.rmtree(d, ignore_errors=True)
    man = prep.prep_file(src, slug)
    man['slug'] = slug
    man['reassembly'] = prep.REASSEMBLY
    json.dump(man, open(os.path.join(d, 'manifest.json'), 'w'), indent=1)
    return man

def reset_slug_state(state, slug):
    state[slug] = {'pieces': {}, 'piece_size': get_size()}
    drive.save_state(state)

def push_slug_pieces_single(slug, man, state):
    """One piece per call. Returns True, False, or '413'."""
    st = state[slug]
    if not st.get('manifest_sha'):
        sha, err = push_retry([f'binaries-chunks/{slug}/manifest.json'],
                              f'Binary liberation stage 2: manifest for {slug}')
        if not sha:
            return '413' if '413' in err else False
        st['manifest_sha'] = sha
        drive.save_state(state)
        print(f'{slug} manifest -> {sha[:12]}', flush=True)
    for p in man['pieces']:
        if p['file'] in st['pieces']:
            continue
        sha, err = push_retry([f'binaries-chunks/{slug}/{p["file"]}'],
                              f'Binary liberation stage 2: {slug} {p["file"]}')
        if not sha:
            return '413' if '413' in err else False
        st['pieces'][p['file']] = sha
        drive.save_state(state)
        print(f'{slug} {p["file"]} -> {sha[:12]} ({len(st["pieces"])}/{man["piece_count"]})', flush=True)
    return True

def cleanup_pieces(slug):
    d = os.path.join(STAGE, slug)
    if os.path.isdir(d):
        for fn in os.listdir(d):
            if fn.endswith('.b64'):
                os.remove(os.path.join(d, fn))

def do_single(src, slug, label, state):
    while True:
        st = state.get(slug)
        if st and st.get('complete'):
            return True
        if not st or st.get('piece_size') != get_size():
            man = prep_single(src, slug)
            reset_slug_state(state, slug)
        else:
            man = json.load(open(os.path.join(STAGE, slug, 'manifest.json')))
        r = push_slug_pieces_single(slug, man, state)
        if r == '413':
            cur = get_size()
            if cur <= 256 * 1024:
                drive.ledger(f'- **{label}** (`{slug}`): FAILED - 413 even at {cur}-byte pieces')
                return False
            set_size(cur // 2)
            reset_slug_state(state, slug)
            continue
        if r is False:
            drive.ledger(f'- **{label}** (`{slug}`): FAILED - push error recorded, continuing')
            return False
        drive.finish_slug(slug, state, label)
        cleanup_pieces(slug)
        return True

def do_recovery_group(group, items, state):
    slug = 'recovery-' + group.replace('_', '-')
    label = f'Recovery library: {group} ({len(items)} files)'
    while True:
        st = state.get(slug)
        if st and st.get('complete'):
            return True
        if not st or st.get('piece_size') != get_size():
            prep.PIECE = get_size()
            d = os.path.join(STAGE, slug)
            shutil.rmtree(d, ignore_errors=True)
            os.makedirs(d, exist_ok=True)
            fentries = []
            for fi, (full, rel) in enumerate(items):
                m = prep.prep_file(full, slug, piece_prefix=f'f{fi:02d}-piece-',
                                   orig_name=os.path.basename(full), relpath='sources/' + rel)
                fentries.append(m)
            gman = {'slug': slug, 'group': group,
                    'source_root': 'xxxsl-recovery/sources/' + group,
                    'file_count': len(fentries),
                    'total_size': sum(e['total_size'] for e in fentries),
                    'files': fentries, 'reassembly': prep.REASSEMBLY}
            json.dump(gman, open(os.path.join(d, 'manifest.json'), 'w'), indent=1)
            reset_slug_state(state, slug)
            st = state[slug]
        else:
            gman = json.load(open(os.path.join(STAGE, slug, 'manifest.json')))
        if not st.get('manifest_sha'):
            sha, err = push_retry([f'binaries-chunks/{slug}/manifest.json'],
                                  f'Binary liberation stage 2: manifest for {slug}')
            if not sha:
                if '413' in err:
                    set_size(get_size() // 2)
                    reset_slug_state(state, slug)
                    continue
                drive.ledger(f'- **{label}** (`{slug}`): MANIFEST FAILED')
                return False
            st['manifest_sha'] = sha
            drive.save_state(state)
            print(f'{slug} manifest -> {sha[:12]}', flush=True)
        allpieces = []
        for fe in gman['files']:
            for p in fe['pieces']:
                allpieces.append(p)
        pending = [p for p in allpieces if p['file'] not in st['pieces']]
        failed = False
        i = 0
        while i < len(pending):
            batch = []
            total = 0
            while i < len(pending) and total + pending[i]['b64_size'] <= 2900000:
                batch.append(pending[i])
                total += pending[i]['b64_size']
                i += 1
            if not batch:
                batch = [pending[i]]
                i += 1
            rels = [f'binaries-chunks/{slug}/{p["file"]}' for p in batch]
            sha, err = push_retry(rels, f'Binary liberation stage 2: {slug} pieces x{len(batch)}')
            if not sha:
                if '413' in err:
                    set_size(get_size() // 2)
                    reset_slug_state(state, slug)
                    failed = '413'
                else:
                    drive.ledger(f'- **{label}** (`{slug}`): PIECE BATCH FAILED at {batch[0]["file"]}')
                    failed = True
                break
            for p in batch:
                st['pieces'][p['file']] = sha
            drive.save_state(state)
            print(f'{slug} batch x{len(batch)} -> {sha[:12]} ({len(st["pieces"])}/{len(allpieces)})', flush=True)
        if failed == '413':
            continue
        if failed:
            return False
        drive.finish_slug(slug, state, label)
        cleanup_pieces(slug)
        return True

def count_complete(state):
    return sum(1 for v in state.values() if isinstance(v, dict) and v.get('complete'))

def one_pass(state, groups, intake):
    for group in sorted(groups):
        print(f'=== recovery group {group} ===', flush=True)
        try:
            do_recovery_group(group, groups[group], state)
        except Exception as e:
            print(f'group {group} raised {e}', flush=True)
    print('=== gif ===', flush=True)
    try:
        do_single(os.path.join(INTAKE, 'roku-gifdoozer.gif'), 'roku-gifdoozer-gif',
                  'Roku GIF (roku-gifdoozer.gif)', state)
    except Exception as e:
        print(f'gif raised {e}', flush=True)
    for fname, slug, label in intake:
        print(f'=== {slug} ===', flush=True)
        try:
            do_single(os.path.join(INTAKE, fname), slug, label, state)
        except Exception as e:
            print(f'{slug} raised {e}', flush=True)

def main():
    state = drive.load_state()
    drive.ensure_ledger_header(state)
    groups = {}
    for dirpath, dirs, files in os.walk(SRC_ROOT):
        for fn in sorted(files):
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, SRC_ROOT)
            group = rel.split(os.sep)[0] if os.sep in rel else '.'
            groups.setdefault(group, []).append((full, rel))
    intake = [
        ('lucia-sk1p.blend', 'intake-lucia-sk1p-blend', 'Intake: Lucia (Sk1p) .blend'),
        ('valentina.blend', 'intake-valentina-blend', 'Intake: Valentina .blend'),
        ('roku-cabot-v2.blend', 'intake-roku-cabot-v2-blend', 'Intake: Roku Cabot V2 .blend'),
        ('mandy.rar', 'intake-mandy-rar', 'Intake: Mandy .rar'),
        ('vicki.rar', 'intake-vicki-rar', 'Intake: Vicki .rar'),
        ('lucia-hobossy.rar', 'intake-lucia-hobossy-rar', 'Intake: Lucia (hobossy) .rar'),
        ('roku-gifdoozer.blend', 'intake-roku-gifdoozer-blend', 'Intake: Roku (gifdoozer) .blend'),
    ]
    total_slugs = len(groups) + 1 + len(intake)
    for p in range(1, 7):
        before = count_complete(state)
        print(f'##### PASS {p} (complete {before}/{total_slugs}) #####', flush=True)
        one_pass(state, groups, intake)
        after = count_complete(state)
        print(f'##### PASS {p} done (complete {after}/{total_slugs}) #####', flush=True)
        if after >= total_slugs:
            break
        if after == before and p >= 2:
            drive.ledger(f'\nStage 2 driver stopped after pass {p}: no progress in a full pass '
                         f'({after}/{total_slugs} slugs complete). Incomplete slugs remain '
                         f'resumable from state.json by re-running run_all.py.\n')
            break
    drive.ledger('\nStage 2 run finished (see entries above). Texture packs: not yet present locally - skipped, still owed.\n')
    print('ALL DONE', flush=True)

if __name__ == '__main__':
    main()
