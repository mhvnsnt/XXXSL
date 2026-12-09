#!/usr/bin/env python3
"""XXXSL parts catalogue generator.

Builds league/data/parts_catalogue.json: EVERY wearable/customization part
the league holds, labeled against the user's parts taxonomy (Dec 9, 2026 —
the WWE 2K/Tekken-style slot list in docs/PARTS_TAXONOMY.md / MEMORY.md):

  head accessories, masks, helmets, headwear, face paint, hairstyles,
  neck accessories, upper arm bands, elbow pads, arm sleeves, wrist,
  hand/finger accessories, gloves, upper body accessories, back
  accessories, torso accessories, bras/tops, underwear, pants, shorts,
  tights, knee pads, socks, footwear, outfits, team kits

Sources merged:
  1. Per-girl attire piece libraries (league/data/attires/<slug>.json):
     her own pieces, already fitted to her body (piece_library entries).
     Slot comes from SLOT_RULES (keyword map over piece_id + object names)
     plus OVERRIDES for the ids keywords get wrong.
  2. The component library (repo components/*.json): swappable morph /
     skin / graft / physics packs. Wearable-adjacent ones file under the
     taxonomy (hairstyles); the rest file under the component slot groups
     (body_morphs, face_morphs, skin_sets, anatomy_grafts, physics_sets).
  3. Standalone masters landed in the repo (CGTrader hard gear + the kit
     template), in CGT_ENTRIES below.

Every part: id, name, slot, kind, source, licence, fitted_bodies,
fitted_state. LeagueData loads the feed at boot (parts_catalogue /
parts_by_slot) for the customization / parts-selection menus, alongside
components.json and the attire files.

Also writes the human-readable catalogue doc (counts per slot + the
empty slots named as gaps) to ~/workspace/xxxsl-wiring/PARTS_CATALOGUE.md
(landed in the repo at docs/PARTS_CATALOGUE.md).
"""
import json, os, glob

PROJECT = os.path.expanduser('~/workspace/xxxsl-game/siren_league_game')
REPO = os.path.expanduser('~/workspace/xxxsl-git')
DOC_OUT = os.path.expanduser('~/workspace/xxxsl-wiring/PARTS_CATALOGUE.md')

TAXONOMY_SLOTS = [
    'head_accessories', 'masks', 'helmets', 'headwear', 'face_paint',
    'hairstyles', 'neck_accessories', 'upper_arm_bands', 'elbow_pads',
    'arm_sleeves', 'wrist_accessories', 'hand_finger_accessories', 'gloves',
    'upper_body_accessories', 'back_accessories', 'torso_accessories',
    'bras_tops', 'underwear', 'pants', 'shorts', 'tights', 'knee_pads',
    'socks', 'footwear', 'outfits', 'team_kits',
]
# Non-taxonomy groups: component packs and non-wearables, catalogued too
# but NOT counted against the user's wearable taxonomy in the gap report.
EXTRA_SLOTS = [
    'body_morphs', 'face_morphs', 'skin_sets', 'anatomy_grafts',
    'physics_sets', 'weapons', 'unclassified',
]

# (slug, piece_id) -> slot, for ids the keyword rules get wrong.
OVERRIDES = {
    ('gerudo_1', 'seethrough_mt_seethrough'): 'torso_accessories',
    ('gerudo_2', 'seethrough_mt_seethrough_001'): 'torso_accessories',
    ('lilith', 'lilith_veil_shoulders'): 'upper_body_accessories',
    ('yennefer', 'yennefer_mystique_veil'): 'masks',
    ('yennefer', 'yennefer_mystique_corset_choker'): 'bras_tops',
    ('yennefer', 'yennefer_destiny_shin_guard'): 'knee_pads',
    ('master_raven', 't7_master_raven_bikini_outfit_lower'): 'underwear',
    ('yennefer', 'yennefer_bondage_cuff_ll_mesh'): 'footwear',
    ('yennefer', 'yennefer_bondage_cuff_rl_mesh'): 'footwear',
    ('menat', 'cp_menat_cloth_01'): 'torso_accessories',
    ('menat', 'cp_menat_cloth_02'): 'torso_accessories',
    ('roku', 'roku_acc_thighs'): 'tights',
    ('roku', 'pending_bunny'): 'outfits',
    ('roku', 'pending_sailor'): 'outfits',
    ('roku', 'pending_shibari'): 'torso_accessories',
    ('laura', 'lb_stomach'): 'torso_accessories',
}

# Ordered keyword rules over the normalized piece_id + object names.
# First match wins; order is load-bearing (see the survey in the build log).
SLOT_RULES = [
    (['back_sword', 'back_sheath', 'backpack'], 'back_accessories'),
    (['collarbone'], 'torso_accessories'),
    (['sword', 'sheath', 'disc'], 'weapons'),
    (['faceveil', 'mask', 'ball_gag', 'blindfold'], 'masks'),
    (['helmet'], 'helmets'),
    (['hairpin', 'earring', 'circlet', 'crown', 'headpiece', 'glasses',
      'spects', 'piercing', 'hair_acce', 'aviator'], 'head_accessories'),
    (['cape'], 'back_accessories'),
    (['bandana', 'hood', 'veil'], 'headwear'),
    (['armring', 'armband', 'arm_band', 'bracer'], 'upper_arm_bands'),
    (['elbow'], 'elbow_pads'),
    (['arm_armor', 'gaiter', 'shaw', 'sleeve'], 'arm_sleeves'),
    (['armor'], 'torso_accessories'),
    (['arm'], 'arm_sleeves'),
    (['wrist', 'bracelet', 'watch', 'cuff'], 'wrist_accessories'),
    (['glove'], 'gloves'),
    (['garter', 'stocking', 'legging', 'tights'], 'tights'),
    (['sock'], 'socks'),
    (['bikini_bottom', 'pantie', 'panty', 'undies', 'underwear', 'gstring',
      'thong', 'loincloth', 'brief'], 'underwear'),
    (['bikini_top'], 'bras_tops'),
    (['bottom'], 'pants'),
    (['short'], 'shorts'),
    (['pants', 'trousers', 'jeans', 'lower'], 'pants'),
    (['skirt', 'dress', 'gown', 'jacket'], 'outfits'),
    (['bra'], 'bras_tops'),
    (['top', 'shirt', 'blouse', 'corset', 'halter', 'tank', 'upper'],
     'bras_tops'),
    (['shoulder', 'feather'], 'upper_body_accessories'),
    (['belt', 'harness', 'stomach', 'cloth'], 'torso_accessories'),
    (['shoe', 'boot', 'footwear', 'heel', 'sandal', 'flipflop', 'mocassin',
      'sneaker', 'anklet'], 'footwear'),
    (['necklace', 'neckless', 'nacklace', 'choker', 'collar', 'scarf',
      'neckfur', 'pendant', 'jewel', '_tie'], 'neck_accessories'),
    (['outfit', 'costume', 'uniform', 'suit', 'bikini'], 'outfits'),
    (['chain'], 'neck_accessories'),
    (['nails', 'ring', 'handbag', 'finger', 'claw'],
     'hand_finger_accessories'),
    (['back'], 'back_accessories'),
    (['hair'], 'hairstyles'),
]

COMP_OVERRIDES = {
    'sy200-g8': 'body_morphs',
    'sy200-g9': 'body_morphs',
    'felldude-freebies': 'body_morphs',
    'torso-uvs-ae': 'skin_sets',
    'heviestate-g9-detail-maps': 'skin_sets',
}

def component_slot(man):
    if man['id'] in COMP_OVERRIDES:
        return COMP_OVERRIDES[man['id']]
    cats = man.get('category', [])
    if 'hair' in cats:
        return 'hairstyles'
    if 'gens' in cats:
        return 'anatomy_grafts'
    if 'jiggle' in cats:
        return 'physics_sets'
    if 'skin' in cats:
        return 'skin_sets'
    if 'face' in cats or 'lips' in cats:
        return 'face_morphs'
    return 'body_morphs'

# Standalone masters (not part of a girl's own library). Masters live in
# the repo under binaries-pieces/binaries-pieces/<slug>/ with manifests.
CGT_LICENCE = 'CGTrader Royalty Free License ($0.00 free download)'
CGT_ENTRIES = [
    dict(id='cgt-sport-cycling-helmet', name='Sport Cycling Helmet',
         maker='neofigurelab', slot='helmets', kind='hard_gear',
         licence=CGT_LICENCE,
         source='CGTrader free download 2026-12-09; masters in '
                'binaries-pieces/binaries-pieces/sport-cycling-helmet-neofigurelab/ '
                '(OBJ + MTL + diffuse PNG)'),
    dict(id='cgt-knee-pads', name='Generic Protective Knee Pads',
         maker='neofigurelab', slot='knee_pads', kind='hard_gear',
         licence=CGT_LICENCE,
         source='CGTrader free download 2026-12-09; masters in '
                'binaries-pieces/binaries-pieces/knee-pads-neofigurelab/ '
                '(OBJ + MTL + basecolor PNG)'),
    dict(id='cgt-soccer-kit-template', name='Soccer Jersey and Shorts (kit template)',
         maker='zeryab-shahid', slot='team_kits', kind='template',
         licence=CGT_LICENCE,
         source='CGTrader free download 2026-12-09; masters in '
                'binaries-pieces/binaries-pieces/soccer-kit-template-zeryab/ '
                '(single CLO OBJ, modelled on a child character)',
         fitted_state='template_only_never_fitted'),
]

# Fitted records proven in-engine (parts-proof capture). Filled by the
# fitting proof run; a part listed here is claimed fitted ONLY because
# the capture exists (signings2/parts-proof-lucia.png).
PROOF_FITS = {
    'cgt-sport-cycling-helmet': {
        'fitted_bodies': ['lucia_sk1p'], 'fitted_state': 'proof_fitted'},
    'cgt-knee-pads': {
        'fitted_bodies': ['lucia_sk1p'], 'fitted_state': 'proof_fitted'},
}

def slot_for(slug, piece):
    pid = piece.get('piece_id', '')
    if (slug, pid) in OVERRIDES:
        return OVERRIDES[(slug, pid)]
    hay = (pid + ' ' + ' '.join(piece.get('objects', []))).lower()
    for keys, slot in SLOT_RULES:
        for k in keys:
            if k in hay:
                return slot
    return 'unclassified'

def main():
    parts = []

    # 1. Per-girl attire piece libraries.
    attire_dir = os.path.join(PROJECT, 'league', 'data', 'attires')
    for path in sorted(glob.glob(os.path.join(attire_dir, '*.json'))):
        if os.path.basename(path) == 'index.json':
            continue
        with open(path) as f:
            d = json.load(f)
        slug = d.get('slug', os.path.basename(path)[:-5])
        licence = d.get('licence', '')
        maker = d.get('maker', '')
        for piece in d.get('piece_library', []):
            objs = piece.get('objects', [])
            name = objs[0] if objs else piece.get('piece_id', '')
            parts.append({
                'id': 'attire:%s:%s' % (slug, piece.get('piece_id', '')),
                'name': name,
                'slot': slot_for(slug, piece),
                'kind': 'attire_piece',
                'attire_kind': piece.get('kind', ''),
                'girl': slug,
                'girl_name': d.get('girl', ''),
                'maker': maker,
                'source': 'league/data/attires/%s.json piece_library '
                          '(her own library; source file: %s)'
                          % (slug, d.get('source_file', '')),
                'licence': licence,
                'objects': objs,
                'reskin_variants': len(piece.get('reskins', [])),
                'fitted_bodies': [slug],
                'fitted_state': 'fitted_original',
            })

    # 2. Component library (repo manifests are the source of truth).
    comp_dir = os.path.join(REPO, 'components')
    applications = {}
    feed_path = os.path.join(PROJECT, 'league', 'data', 'components.json')
    if os.path.exists(feed_path):
        with open(feed_path) as f:
            feed = json.load(f)
        for app in feed.get('applications', []):
            applications.setdefault(app.get('component_id'), []).append(
                app.get('girl'))
    for path in sorted(glob.glob(os.path.join(comp_dir, '*.json'))):
        with open(path) as f:
            man = json.load(f)
        parts.append({
            'id': 'component:%s' % man['id'],
            'name': man.get('name', man['id']),
            'slot': component_slot(man),
            'kind': 'component',
            'maker': man.get('maker', ''),
            'source': man.get('source_url', ''),
            'licence': man.get('licence', ''),
            'manifest': 'components/%s.json' % man['id'],
            'component_categories': man.get('category', []),
            'target_bases': man.get('target_bases', []),
            'status': man.get('status', ''),
            'fitted_bodies': applications.get(man['id'], []),
            'fitted_state': ('applied_recorded' if man['id'] in applications
                             else 'in_library'),
        })

    # 3. Standalone masters.
    for e in CGT_ENTRIES:
        p = dict(e)
        fit = PROOF_FITS.get(e['id'])
        if fit:
            p['fitted_bodies'] = fit['fitted_bodies']
            p['fitted_state'] = fit['fitted_state']
        else:
            p.setdefault('fitted_bodies', [])
            p.setdefault('fitted_state', 'unfitted_master')
        parts.append(p)

    by_slot = {}
    for p in parts:
        by_slot.setdefault(p['slot'], []).append(p['id'])
    counts = {
        'total': len(parts),
        'by_slot': {s: len(by_slot.get(s, []))
                    for s in TAXONOMY_SLOTS + EXTRA_SLOTS},
        'by_kind': {},
    }
    for p in parts:
        counts['by_kind'][p['kind']] = counts['by_kind'].get(p['kind'], 0) + 1

    feed = {
        '_about': ('XXXSL parts catalogue: every wearable/customization part '
                   'labeled against the user taxonomy (docs/PARTS_TAXONOMY.md). '
                   'Attire pieces are each girl\u2019s own, fitted to her body, '
                   'originals never overwritten; reskins are variants of a '
                   'piece, counted on the piece. Components are additive '
                   'packs (ADD_NOT_REPLACE_RULE.md) filed under the taxonomy '
                   'where wearable-adjacent, else under the component slot '
                   'groups. Loaded by LeagueData (parts_catalogue / '
                   'parts_by_slot) for the customization and parts-selection '
                   'menus. Generated by league/tools/gen_parts_catalogue.py.'),
        'version': 1,
        'taxonomy_slots': TAXONOMY_SLOTS,
        'extra_slots': EXTRA_SLOTS,
        'counts': counts,
        'parts': parts,
        'by_slot': by_slot,
    }
    out = os.path.join(PROJECT, 'league', 'data', 'parts_catalogue.json')
    with open(out, 'w') as f:
        json.dump(feed, f, indent=1)
    print('parts:', len(parts), '-> ', out)
    print('by_slot:', json.dumps(counts['by_slot']))

    # Human-readable doc.
    gaps = [s for s in TAXONOMY_SLOTS if counts['by_slot'][s] == 0]
    lines = []
    lines.append('# XXXSL Parts Catalogue')
    lines.append('')
    lines.append('Every wearable/customization part the league holds, '
                 'labeled against the user parts taxonomy (Dec 9, 2026). '
                 'Generated by `league/tools/gen_parts_catalogue.py` from '
                 '`league/data/parts_catalogue.json` — regenerate, do not '
                 'hand-edit.')
    lines.append('')
    lines.append('Total parts: **%d** (%s).'
                 % (len(parts), ', '.join(
                     '%s %d' % (k, v)
                     for k, v in sorted(counts['by_kind'].items()))))
    lines.append('')
    lines.append('## Counts per taxonomy slot')
    lines.append('')
    lines.append('| Slot | Parts |')
    lines.append('|---|---:|')
    for s in TAXONOMY_SLOTS:
        lines.append('| %s | %d |' % (s, counts['by_slot'][s]))
    lines.append('')
    lines.append('## Component / non-wearable groups')
    lines.append('')
    lines.append('| Group | Parts |')
    lines.append('|---|---:|')
    for s in EXTRA_SLOTS:
        lines.append('| %s | %d |' % (s, counts['by_slot'][s]))
    lines.append('')
    lines.append('## Gaps — taxonomy slots with zero parts')
    lines.append('')
    if gaps:
        for s in gaps:
            lines.append('- **%s** — nothing held; fetch target for the '
                         'claim lanes.' % s)
    else:
        lines.append('- None: every taxonomy slot holds at least one part.')
    lines.append('')
    lines.append('Notes:')
    lines.append('')
    lines.append('- `team_kits` holds the CGTrader soccer kit as a '
                 'PATTERN/TEMPLATE only (modelled on a child character; '
                 'never fitted to a roster girl). Worn team kits ship as '
                 'per-piece team reskins inside each girl\u2019s attire '
                 'library (counted on her pieces as reskin variants).')
    lines.append('- `helmets` and `knee_pads` hold the CGTrader hard gear; '
                 'both are proof-fitted on Lucia (Sk1p) — capture: '
                 '`signings2/parts-proof-lucia.png`, reproducible with '
                 '`shoot_parts.gd`. Fit record: helmet at the head joint '
                 '(+0.09 m up); knee pads at the shin joints, each yawed '
                 '180 degrees from the master orientation so the convex '
                 'shell and kneecap cup face forward. Converted wear '
                 'copies live in the game project at `models/parts/` '
                 '(cgt_sport_cycling_helmet.glb, cgt_knee_pad_l.glb, '
                 'cgt_knee_pad_r.glb).')
    lines.append('- The CGTrader "Stylized Female Character" (Freya, '
                 'KATANA2070) is a full character, not a swappable part, '
                 'and is not in this catalogue; her D0 bare/anatomy file '
                 'check is still owed before any signing talk.')
    lines.append('- `weapons` and `unclassified` sit outside the user '
                 'taxonomy: weapons are catalogued for completeness; '
                 'unclassified pieces are material-named fragments whose '
                 'slot cannot be told from their names.')
    lines.append('- KayKit packs are banned from the league (user, '
                 'Dec 9, 2026) and appear nowhere in this catalogue.')
    lines.append('')
    with open(DOC_OUT, 'w') as f:
        f.write('\n'.join(lines))
    print('doc ->', DOC_OUT)
    print('gaps:', gaps)

if __name__ == '__main__':
    main()
