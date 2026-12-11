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

Sport layer (user order Dec 9, 2026 — per-sport gear organization the
way commercial sports games do it): every part also carries `sports`
(the sport families the piece belongs to, plus the meta tags
`all_sport` / `casual`) and `sport_default_for` (the sports whose
correct BASE gear this piece is). The user's rule: each sport has its
own correct base gear — a cycling helmet is cycling gear, NOT a
football helmet or a football default; cross-sport swaps are player
choice, never the base. Defaults are therefore rare and strict: a part
is a per-sport default only when it IS that sport's base gear.
Sports on record for the game (GAME_STATUS_AND_PHASES.md sports-modes
row + the per-sport derived stat lines): football (league primary),
basketball, soccer, swimming, golf, fighting; plus cycling, the event
sport the user named when ruling the helmet's home. Attire pieces also
carry `team_kit_variant`: true when the piece holds a `__reskin_team`
colourway — the league's football kit is worn as team reskins of her
pieces over the kit_ref textures in her attire file's `uniform` block,
not as separate kit meshes.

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

# Genesis 9 outfit packs claimed FREE on RenderHub 2026-12-11. The Genesis 9
# base is NOT yet fetched, so none of these is fitted and no mesh-on-pilot
# proof exists: fitted_state says so honestly on every piece. Source zips in
# ~/workspace/goals/xxxsl-women-s-sports-league-game/hidden_files/renderhub-2026-12-11/files/
# (piece lists from unzip -l inspection 2026-12-11; big files not extracted
# into the game). Kathy Tai Chi is an ADDON: materials + textures only, zero
# geometry (.dsf) in the zip — the base outfit it recolours is NOT in hand.
G9_LICENCE = 'RenderHub free download 2026-12-11 (licence record-only; licences do not decide inclusion)'
G9_FIT = 'pending_genesis9_base_not_fitted'
G9_NOTE = ('Genesis 9 outfit piece; Genesis 9 base not yet fetched, so not '
           'fitted to any girl and no mesh-on-pilot proof exists. Fit job '
           'starts when the G9 base lands.')
G9_ENTRIES = [
    dict(id='g9-sexy-pleated-swimsuit', name='Sexy Pleated Swimsuit (Genesis 9)',
         maker='zer', slot='outfits', kind='g9_outfit', licence=G9_LICENCE,
         source='sexy_pleated_swimsuit_outfit_for_genesis_9.zip sha256 02c2de359f7f2f5b79d29837e8e9514fb2b9821786484ea3f55cd7e05f983b29; wearable: zer Pleated swimsuit G9.duf + 25 material presets, 122 .dsf, 62 textures',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-trainee-shirt', name='Trainee Shirt (Genesis 9)',
         maker='KuraiKya', slot='bras_tops', kind='g9_outfit', licence=G9_LICENCE,
         source='trainee_outfit_for_genesis_9_freebie.zip sha256 b291525ebaf20337ee4310d802dccfa99ded3603138056d9edef09c8259c5724; wearable: Trainee Shirt.duf (set also has Load All preset)',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-trainee-jeans', name='Trainee Jeans (Genesis 9)',
         maker='KuraiKya', slot='pants', kind='g9_outfit', licence=G9_LICENCE,
         source='trainee_outfit_for_genesis_9_freebie.zip; wearable: Trainee Jeans.duf',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-trainee-sneakers', name='Trainee Sneakers (Genesis 9)',
         maker='KuraiKya', slot='footwear', kind='g9_outfit', licence=G9_LICENCE,
         source='trainee_outfit_for_genesis_9_freebie.zip; wearable: Trainee Sneakers.duf',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-trainee-suspenders', name='Trainee Suspenders (Genesis 9)',
         maker='KuraiKya', slot='torso_accessories', kind='g9_outfit', licence=G9_LICENCE,
         source='trainee_outfit_for_genesis_9_freebie.zip; wearable: Trainee Supenders.duf (maker spelling)',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-london-streetwear-tanktop', name='London Streetwear TankTop (Genesis 9)',
         maker='KuraiKya', slot='bras_tops', kind='g9_outfit', licence=G9_LICENCE,
         source='london_streetwear_outfit_for_genesis_9.zip sha256 491a6b9d0587b3a33e1395f6f31c1f5798745a27407c10956788f05635c0266e (nested My Library.zip); wearable: London Streetwear TankTop.duf (set also has Load All preset)',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-london-streetwear-pants', name='London Streetwear Pants (Genesis 9)',
         maker='KuraiKya', slot='pants', kind='g9_outfit', licence=G9_LICENCE,
         source='london_streetwear_outfit_for_genesis_9.zip; wearable: London Streetwear Pants.duf',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-london-streetwear-shoes', name='London Streetwear Shoes (Genesis 9)',
         maker='KuraiKya', slot='footwear', kind='g9_outfit', licence=G9_LICENCE,
         source='london_streetwear_outfit_for_genesis_9.zip; wearable: London Streetwear Shoes.duf',
         target_base='Genesis 9', fit_note=G9_NOTE),
    dict(id='g9-kathy-tai-chi-top-materials', name='Kathy Tai Chi Top materials x5 (Genesis 9 addon, no geometry)',
         maker='KuraiKya', slot='bras_tops', kind='g9_outfit', licence=G9_LICENCE,
         source='kathy_tai_chi_outfit_for_genesis_9_addon.zip sha256 388e70f4827335e5cba485acc833b8934a44638746c087998038c74dedd2ce0f; Material/Top Default Top 01 + Material 02-05 .duf + textures only, ZERO .dsf geometry in zip',
         target_base='Genesis 9',
         fit_note='ADDON materials only: the Kathy Tai Chi base outfit geometry is NOT in this zip (confirmed by listing, zero .dsf) and its presence elsewhere is unconfirmed. ' + G9_NOTE),
    dict(id='g9-kathy-tai-chi-pants-materials', name='Kathy Tai Chi Pants materials x5 (Genesis 9 addon, no geometry)',
         maker='KuraiKya', slot='pants', kind='g9_outfit', licence=G9_LICENCE,
         source='kathy_tai_chi_outfit_for_genesis_9_addon.zip; Material/Pants Default Pants 01 + Material 02-05 .duf + textures only, ZERO .dsf geometry in zip',
         target_base='Genesis 9',
         fit_note='ADDON materials only: the Kathy Tai Chi base outfit geometry is NOT in this zip (confirmed by listing, zero .dsf) and its presence elsewhere is unconfirmed. ' + G9_NOTE),
]

# Sport vocabulary: the sports on record for the game (see docstring).
SPORTS = ['football', 'basketball', 'soccer', 'swimming', 'golf',
          'fighting', 'cycling']
# Meta tags, used ONLY when genuinely true: all_sport = the piece is
# sport-neutral gear/wear that serves every sport (body-layer component
# packs, training/gym wear); casual = non-sport wardrobe (her own
# street/fantasy wear — not sport gear at all).
SPORT_META = ['all_sport', 'casual']

# Full-catalogue-id -> (sports, sport_default_for) for the parts whose
# sport cannot be told from the generic rules below. Defaults are
# strict: only the cycling helmet is a per-sport base-gear default
# today (the user's own example). The soccer kit is a TEMPLATE (never
# fitted), so it is soccer family but nobody's wearable default; the
# generic knee pads are protective wear across the league's field and
# court sports but are not a team's issued base piece; the shin guard
# is soccer protective gear held inside one girl's own library.
SPORT_OVERRIDES = {
    'cgt-sport-cycling-helmet': (['cycling'], ['cycling']),
    'cgt-knee-pads': (['football', 'basketball'], []),
    'cgt-soccer-kit-template': (['soccer'], []),
    'attire:yennefer:yennefer_destiny_shin_guard': (['soccer'], []),
    'g9-sexy-pleated-swimsuit': (['swimming'], []),
    'g9-trainee-shirt': (['all_sport'], []),
    'g9-trainee-jeans': (['all_sport'], []),
    'g9-trainee-sneakers': (['all_sport'], []),
    'g9-trainee-suspenders': (['all_sport'], []),
}

# Per-sport base-kit notes for the feed's sport_layer block: where each
# sport's correct base gear actually lives today, stated honestly.
SPORT_BASE_NOTES = {
    'football': 'Base kit = her team kit: kit_ref textures (uniform '
                'block in her attire file) worn as __reskin_team '
                'colourway variants of her own pieces — no separate '
                'kit meshes exist. Football helmets and visors: GAP '
                '(claim targets in reports/FREE_CLAIM_SWEEP_LIST.md).',
    'basketball': 'No basketball-specific gear held yet. Base = team '
                  'kit colourway; the generic knee pads are tagged '
                  'basketball protective but are not an issued default.',
    'soccer': 'Base pattern = cgt-soccer-kit-template (TEMPLATE ONLY, '
              'never fitted to a roster girl). One shin guard held '
              'inside a girl\u2019s own library; not league-issued.',
    'swimming': 'No swim gear held. Water physics is vendored and '
                'races are planned; bikinis are the league alternate '
                'layer / casual wear, NOT tagged swimming.',
    'golf': 'No golf gear held; golf is a physics stub in-project.',
    'fighting': 'Base = D0 plus her own gear pieces. The BJJ gi is the '
                'fighting uniform (BJJ_GI_SYSTEM.md) but no gi mesh is '
                'held yet, so no fighting default part exists today.',
    'cycling': 'Base head gear = cgt-sport-cycling-helmet — the only '
               'per-sport default part in the catalogue today. It is '
               'cycling gear only: never a football helmet, never a '
               'football default (user rule, Dec 9, 2026).',
}

def sport_for(p):
    """(sports, sport_default_for) for one built part dict."""
    pid = p['id']
    if pid in SPORT_OVERRIDES:
        s, d = SPORT_OVERRIDES[pid]
        return list(s), list(d)
    if p['kind'] == 'component':
        # Body-layer packs (morphs, skins, grafts, physics, hair):
        # worn under every sport's kit — sport-neutral by construction.
        return ['all_sport'], []
    if p['slot'] in ('weapons', 'unclassified'):
        # Not wearable sport gear (weapons; material-named fragments).
        return [], []
    # Attire pieces (her own wardrobe) and any remaining kinds.
    hay = (pid + ' ' + p.get('name', '')).lower()
    if p.get('attire_kind') == 'bikini':
        return ['casual'], []
    if 'gym_' in pid or 'gym ' in hay:
        # Training wear (Mei's gym set): serves every sport's training.
        return ['all_sport'], []
    if 'swimsuit' in hay or 'swim' in hay:
        return ['swimming'], []
    if 'boxing' in hay:
        return ['fighting'], []
    return ['casual'], []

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
            p = {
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
                'team_kit_variant': any(
                    str(r.get('id', '')).endswith('__reskin_team')
                    for r in piece.get('reskins', [])),
                'fitted_bodies': [slug],
                'fitted_state': 'fitted_original',
            }
            p['sports'], p['sport_default_for'] = sport_for(p)
            parts.append(p)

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
        p = {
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
        }
        p['sports'], p['sport_default_for'] = sport_for(p)
        parts.append(p)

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
        p['sports'], p['sport_default_for'] = sport_for(p)
        parts.append(p)

    # 4. Genesis 9 outfit packs (pending G9 base — registered, not fitted).
    for e in G9_ENTRIES:
        p = dict(e)
        p.setdefault('fitted_bodies', [])
        p.setdefault('fitted_state', G9_FIT)
        p['sports'], p['sport_default_for'] = sport_for(p)
        parts.append(p)

    by_slot = {}
    for p in parts:
        by_slot.setdefault(p['slot'], []).append(p['id'])
    by_sport = {}
    for p in parts:
        for s in p['sports']:
            by_sport.setdefault(s, []).append(p['id'])
    counts = {
        'total': len(parts),
        'by_slot': {s: len(by_slot.get(s, []))
                    for s in TAXONOMY_SLOTS + EXTRA_SLOTS},
        'by_kind': {},
        'by_sport': {s: len(by_sport.get(s, []))
                     for s in SPORTS + SPORT_META},
        'sport_defaults': {s: sum(1 for p in parts
                                  if s in p['sport_default_for'])
                           for s in SPORTS},
        'team_kit_variant_pieces': sum(
            1 for p in parts if p.get('team_kit_variant')),
    }
    for p in parts:
        counts['by_kind'][p['kind']] = counts['by_kind'].get(p['kind'], 0) + 1

    sport_layer = {}
    for s in SPORTS:
        sport_layer[s] = {
            'base_note': SPORT_BASE_NOTES[s],
            'default_parts': [p['id'] for p in parts
                              if s in p['sport_default_for']],
            'tagged_parts': len(by_sport.get(s, [])),
        }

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
                   'menus. Generated by league/tools/gen_parts_catalogue.py. '
                   'Sport layer (v2): every part carries `sports` + '
                   '`sport_default_for` (per-sport base-gear defaults, '
                   'strict — see docs/CUSTOMIZATION_MENUS.md); LeagueData '
                   'exposes parts_by_sport / parts_in_sport / '
                   'parts_default_for_sport for the uniform-selection '
                   'menus.'),
        'version': 2,
        'taxonomy_slots': TAXONOMY_SLOTS,
        'extra_slots': EXTRA_SLOTS,
        'sports': SPORTS,
        'sport_meta': SPORT_META,
        'sport_layer': sport_layer,
        'counts': counts,
        'parts': parts,
        'by_slot': by_slot,
        'by_sport': by_sport,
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
    lines.append('## Sport layer — parts per sport tag')
    lines.append('')
    lines.append('Every part carries `sports` (its sport families, plus '
                 'the meta tags `all_sport` / `casual`) and '
                 '`sport_default_for` (the sports whose correct BASE '
                 'gear it is). Per the user\u2019s rule (Dec 9, 2026) '
                 'each sport has its own correct base gear; cross-sport '
                 'swaps are player choice, never the base, so defaults '
                 'are rare and strict. Menu organization: '
                 '`docs/CUSTOMIZATION_MENUS.md`.')
    lines.append('')
    lines.append('| Sport tag | Parts | Base-gear defaults |')
    lines.append('|---|---:|---:|')
    for s in SPORTS:
        lines.append('| %s | %d | %d |'
                     % (s, counts['by_sport'][s],
                        counts['sport_defaults'][s]))
    for s in SPORT_META:
        lines.append('| %s (meta) | %d | — |' % (s, counts['by_sport'][s]))
    lines.append('')
    lines.append('Per-sport base-gear defaults held today:')
    lines.append('')
    any_default = False
    for s in SPORTS:
        ids = sport_layer[s]['default_parts']
        if ids:
            any_default = True
            lines.append('- **%s**: %s' % (s, ', '.join(ids)))
    if not any_default:
        lines.append('- None.')
    lines.append('')
    lines.append('Pieces carrying a team-kit colourway variant '
                 '(`__reskin_team` — the football kit worn over her own '
                 'pieces): **%d**.' % counts['team_kit_variant_pieces'])
    lines.append('')
    for s in SPORTS:
        lines.append('- *%s base:* %s' % (s, SPORT_BASE_NOTES[s]))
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
