#!/usr/bin/env python3
"""XXXSL component library generator.

Source of truth: the REGISTRY below (one entry per component pack).
Outputs:
  - <repo>/components/<id>.json        one manifest per component
  - league/data/components.json        game feed (project + repo copy)

A "component" is a swappable body/face part pack: morph dial sets, geografts,
physics/jiggle sets, skin sets. Components are ADDITIVE: applying one adds
dials/keys to a girl, never overwrites her own. A component only becomes part
of a girl's build as a deliberate, recorded dial setting in APPLICATIONS
(physique lock) with provenance + licence.
"""
import json, os, sys

PROJECT = os.path.expanduser('~/workspace/xxxsl-game/siren_league_game')
REPO = os.path.expanduser('~/workspace/xxxsl-git')

# status: in_hand | incoming | queued_browser | owned_user_disk | catalogued
REGISTRY = [
 dict(id='sy200-g8', name='SY 200 Free Morphs Genesis 8', maker='SickleYield',
      category=['bust','waist','hip','booty','belly','muscle','height','face','gens'],
      target_bases=['G8F','G8M'], dial_range=[-0.5, 1.0], price_usd=0.0,
      licence='Free for commercial and non-commercial use, incl. merchant-resource use (maker terms on the release page). Raw morph files may not be redistributed.',
      source_url='https://www.deviantart.com/sickleyield/art/SY-200-Free-Morphs-Genesis-8-756465264',
      status='in_hand', file='binaries-pieces/sy200-g8-morphs (SY200-Free-Morphs-Genesis8_SickleYield.zip, 400 .dsf dials)',
      changes='400 DSF morph dials for Genesis 8: full-body FBMs, per-part PBMs (breasts, glutes, hips, waist, belly, arms, legs), head/face PHMs (eyes, lips, nose), incl. a genital-crease morph. The league standard dial library for G8F girls.',
      picture=None),
 dict(id='sy-big-booty-g9', name='SY Big Booty Genesis 9', maker='SickleYield',
      category=['booty','hip'], target_bases=['G9'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Merchant resource: may be baked into commercial projects (maker terms, DeviantArt release post). 3DShards store licence: Standard.',
      source_url='https://3dshards.com/product/sy-big-booty-genesis-9/',
      status='queued_browser', file=None,
      changes='Five gender-neutral Genesis 9 morphs for larger, customizable hips and buttocks. Morphs 3 and 4 also shift hip position (bone adjustment note from the maker).',
      picture='signings2/comp-sy-big-booty-g9.jpg'),
 dict(id='sy200-g9', name='SY 200 Free Morphs Merchant Resource G9', maker='SickleYield',
      category=['bust','waist','hip','booty','belly','muscle','height','face'],
      target_bases=['G9'], dial_range=[-0.5, 1.0], price_usd=0.0,
      licence='Merchant resource (maker terms): dial, export to OBJ, re-import as your own morph for commercial or non-commercial use.',
      source_url='https://www.deviantart.com/sickleyield/art/SY-Free-Morphs-Merchant-Resource-G9-942186079',
      status='queued_browser', file=None,
      changes='~200 utility body morphs + 8 preset dials for Genesis 9, incl. two female body bases. The G9 sibling of sy200-g8.',
      picture=None),
 dict(id='bimbo-lips', name='Bimbo Lips Morphs', maker='XR71',
      category=['lips','face'], target_bases=['G8F','G9F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence (Extended Use per the diversity-hunt verification).',
      source_url='https://www.renderhub.com/xr71/bimbo-lips-morphs',
      status='incoming', file='RenderHub lane pull (boss "get the components", 2026-12-08)',
      changes='Exaggerated bimbo lip morphs (face component; pairs with heavy/bimbo body builds). G8F and G9 versions both free.',
      picture='signings2/comp-bimbo-lips.jpg'),
 dict(id='gymbo-female-bodybuilder', name='Female Bodybuilder Body Morph for Genesis 8/8.1 Female', maker='Gymbo',
      category=['muscle'], target_bases=['G8F','G8.1F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence (Extended Use per the diversity-hunt verification).',
      source_url='https://www.renderhub.com/gymbo/female-bodybuilder-body-morph-for-genesis-88-1-female',
      status='incoming', file='RenderHub lane pull (boss "get her", 2026-12-08)',
      changes='Full female-bodybuilder muscle morph for G8/8.1F.',
      picture='signings2/comp-gymbo-female-bodybuilder.jpg'),
 dict(id='gymbo-fantasy-fbb', name='Fantasy Sized FBB Morph', maker='Gymbo',
      category=['muscle'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence (Extended Use per the diversity-hunt verification).',
      source_url='https://www.renderhub.com/gymbo/fantasy-sized-fbb-for-genesis-8-female',
      status='incoming', file='RenderHub lane pull (boss "get her", 2026-12-08)',
      changes='Exaggerated fantasy-scale female bodybuilder morph.',
      picture='signings2/div-c6-gymbo-fantasy-fbb.jpg'),
 dict(id='gymbo-fitness-body', name='Fitness Body Morph for Genesis 8/8.1 Female', maker='Gymbo',
      category=['muscle','bust','booty'], target_bases=['G8F','G8.1F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence.',
      source_url='https://www.renderhub.com/gymbo/fitness-body-morph-for-genesis-881-female',
      status='queued_browser', file=None,
      changes='HD muscular fitness full-body morph with SEPARATE breast morph and SEPARATE butt morph dials (Parameters > Gymbo > Fitness Body). Different product from the bodybuilder morph.',
      picture=None),
 dict(id='itf-dev-kit-g9', name='ITF Dev Kit for Genesis 9 - Volume 1', maker='InTheFlesh',
      category=['gens','skin','face'], target_bases=['G9'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence ($0.00 verified on the product page 2026-12-03).',
      source_url='https://www.renderhub.com/intheflesh/itf-dev-kit-for-genesis-9-volume-1',
      status='queued_browser', file=None,
      changes='THE free gens answer for G9: "G9 Gens Female" genitalia GEOGRAFT + "G9 Default with Anatomy" preset + gens detail normals + genital UV bake sets. Also eyes/mouth/tear/eyelash geografts and Nipples Feminine / Navel shape presets. The gens component for class-B G9 girls (smooth underneath -> full anatomy graft).',
      picture=None),
 dict(id='itf-dev-kit-g8f', name='ITF Dev Kit for Genesis 8 Female', maker='InTheFlesh',
      category=['gens','skin'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence.',
      source_url='https://www.renderhub.com/intheflesh/itf-dev-kit-for-genesis-8-female',
      status='queued_browser', file=None,
      changes='G8F edition of the InTheFlesh anatomy dev kit (anatomy + nipples). Gens component candidate for class-B G8F girls.',
      picture=None),
 dict(id='kemel-3-morphs-g9', name='3 Morphs for G9', maker='kemel',
      category=['body','booty'], target_bases=['G9'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence.',
      source_url='https://www.renderhub.com/kemel/3-morphs-for-g9',
      status='queued_browser', file=None,
      changes='Three free G9 body morphs (incl. a thick-booty dial per FREE_NUDE_MORPHS.md).',
      picture=None),
 dict(id='ac-breast-animation', name='AC Freebie Breast Animation for Genesis 8/8.1 Female', maker='After Choices',
      category=['jiggle'], target_bases=['G8F','G8.1F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub freebie licence ($0.00 verified).',
      source_url='https://www.renderhub.com/after-choices/ac-freebie-breast-animation-for-genesis-8-8-1-female',
      status='queued_browser', file=None,
      changes='Breast jiggle morph slider set built for looping animation, clean frame-zero (no pectoral drift). In Blender/Godot these dials become shape keys driven by the animation/physics layer.',
      picture=None),
 dict(id='girls-morph-pack-12', name='12 the Girls Morph Pack', maker='GenDragon3D',
      category=['face','body'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='RenderHub product licence; copy already owned on the user disk (DOWNLOAD_MANIFEST, RenderHub Batch 1, hash-verified).',
      source_url='https://www.renderhub.com/gendragon3d/12-the-girls',
      status='owned_user_disk', file='user disk: downloads/12-the-Girls-Morph-Pack_model.zip (532,475,520 B) - copy route beats re-download',
      changes='12 face morphs + body morph for G8F.',
      picture=None),
 dict(id='ma-g8f-torso-morphs-02', name='MA G8F Torso Morphs 02', maker='MythosArcane',
      category=['gens'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie terms on the DeviantArt page: commercial + non-commercial renders allowed.',
      source_url='https://www.deviantart.com/mythosarcane/art/Freebie-MA-G8F-Torso-Morphs-02-748238330',
      status='queued_browser', file=None,
      changes='Six camel-toe / genital-crease morphs for the nude G8F torso (female half of the pack). Crease-level gens detail for G8F girls without a graft.',
      picture=None),
 dict(id='amy-aimei-g8f', name='Amy AiMei Morphs for Genesis 8 Female', maker='Amy AiMei (3DShards)',
      category=['face','body'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='3DShards store licence ($0.00 on the maker store page).',
      source_url='https://3dshards.com/product/amy-aimei-for-daz-3d-genesis-8-female-morphs-only/',
      status='queued_browser', file=None,
      changes='Morphs-only pack: realistic head morph, anime head morph, body morph + auto-applying eyelash morph. Same 3DShards account run as sy-big-booty-g9.',
      picture=None),
 dict(id='renderosity-face-shelf', name='Renderosity FreeStuff Face-Morph Shelf (G8F/G8.1F)', maker='various (EA, felldude, others)',
      category=['face'], target_bases=['G8F','G8.1F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Renderosity FreeStuff licences (per-item; most morph-only, pair with any owned skin). Confirm per item at pull time.',
      source_url='https://www.renderosity.com/mod/freestuff/ea-free-faces-for-genesis-8-amp-3-female-2/81461',
      status='queued_browser', file=None,
      changes='Shelf of free face morphs: EA Free Faces #2 and #3 (multi-face packs), African Face Morphs 01-05, Asian Face 01, European Face 01, Face Morphs Older/Younger (felldude), Alyssa, Anya, Diva Karli full character morph. Full item URL list in FREE_NUDE_MORPHS.md.',
      picture=None),
 dict(id='cgi-female-plus-g9', name='CGI Female Plus for Genesis 9', maker='ColorGaleria',
      category=['body','belly'], target_bases=['G9'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Renderosity FreeStuff licence.',
      source_url='https://www.renderosity.com/freestuff/items/93991/cgi-female-plus-for-genesis-9',
      status='queued_browser', file=None,
      changes='G9-native plus-size body morph (the free BBW-lane cover for G9 girls).',
      picture=None),
 dict(id='female-plus-2', name='Female Plus 2.0', maker='ColorGaleria',
      category=['body','belly'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie terms (DeviantArt).',
      source_url='https://www.deviantart.com/colorgaleria',
      status='queued_browser', file=None,
      changes='Plus-size body morph set for G8F (BBW lane).',
      picture=None),
 dict(id='mia-sand-body', name='Mia Sand - Body Morph for G8F', maker='TritiumCG',
      category=['body','muscle','bust'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie terms: free + commercial renders permitted, no redistribution.',
      source_url='https://www.deviantart.com/tritiumcg/art/Mia-Sand---Body-Morph-for-G8F-839204290',
      status='queued_browser', file=None,
      changes='Full-body fitness-model morph (ZBrush/Blender sculpt) incl. a breast-neutralizing morph for natural nude/clothing fit. Body only, no skin.',
      picture=None),
 dict(id='nra-pointed-breasts', name='Pointed Breasts Morph for Genesis 8 Female', maker='N-RArts',
      category=['bust'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Renderosity FreeStuff licence.',
      source_url='https://www.renderosity.com/mod/freestuff/n-ra-pointed-breasts-morph-for-genesis-8-female/84877',
      status='queued_browser', file=None,
      changes='Pointed/perky breast SHAPE morph for the nude G8F chest (shape variety the size dials do not give).',
      picture=None),
 dict(id='dankedoo-obese-g8f', name='Obese Body Morph for G8F', maker='dankedoo',
      category=['body','belly'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie (DeviantArt, 2023-01-27). Fetish-leaning sculpt; body only, no face, no skin (EIRIE_FREE_CHECK.md).',
      source_url='https://www.deviantart.com/dankedoo/art/Obese-Body-Morph-for-G8F-946908678',
      status='queued_browser',
      file='NOT plain-downloadable: the DeviantArt download endpoint answers 404 without a session (verified 2026-12-08). Queued for the signed-in DeviantArt browser lane (fmmgmars) - one click there.',
      changes='THE free BBW-shape component (boss named get, 2026-12-08): the one genuinely obese free dial found. A single full-body obese morph for G8F; stacks with Beach Ball Belly / Big Thigh / Bubble Butt and SY 200 detail dials. Honest stack verdict vs a sculpted paid character: mass yes, character no - see COMPONENT_SYSTEM_REPORT.md.',
      picture=None),
 dict(id='dankedoo-stack', name='dankedoo Morph Family (G8F/G9)', maker='dankedoo',
      category=['belly','booty','body','face'], target_bases=['G8F','G9'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie terms (DeviantArt / RenderHub janey storefront mirror).',
      source_url='https://www.deviantart.com/dankedoo',
      status='queued_browser', file=None,
      changes='Freebie family around dankedoo-obese-g8f: Beach Ball Belly (G8F), Big Thigh (G8), Bubble Butt (G8F), Gigantic Ass Morph (G9), Vore Belly (G9), Fantasy Ear Morphs (G9), Imperfection Morphs (G9). The free massive-scale BBW stack.',
      picture=None),
 dict(id='felldude-freebies', name='Felldude Freebies (Natural Breast Morphs + Skin Bump 8k)', maker='felldude',
      category=['bust','skin'], target_bases=['G8F','G8.1F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Maker freebie terms (DAZ forum / DeviantArt).',
      source_url='https://www.daz3d.com/forums/discussion/338631/felldude-s-freebies-for-g8-and-g8-1',
      status='queued_browser', file=None,
      changes='Natural Breast Morphs (sag + undercurve, 3 morphs) and a universal 8k skin bump map set for G8F close-ups.',
      picture=None),
 dict(id='heviestate-g9-detail-maps', name='G9 Nipple/Navel Displacement Maps + Sonsy Helpers (free slices)', maker='HevieState3D',
      category=['skin','gens','hip'], target_bases=['G9','G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='CAUTION: read terms at pull time. The maker free slices are free on his own shelf, but the PAID SONSY EULA expressly bans game use - free-slice terms must be verified before any league use.',
      source_url='https://www.renderhub.com/heviestate3d',
      status='queued_browser', file=None,
      changes='Free nipple/navel displacement detail maps for G9, G9 Mouth Adjusters, Clothed Chest Morphs G9, and the Sonsy Helpers + Thick morph slices (hip/shoulder helpers) - the free slices of the SONSY system.',
      picture=None),
 dict(id='torso-uvs-ae', name='Torso UVs for G3F Anatomical Elements', maker='Cayman Studios',
      category=['skin','gens'], target_bases=['G8F','G3F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Renderosity FreeStuff licence.',
      source_url='https://www.renderosity.com/freestuff',
      status='queued_browser', file=None,
      changes='Utility (not a morph): gives DAZ anatomical-elements geometry the torso UV map so a girl\u2019s own torso skin copies seamlessly onto the gens graft. Works on G8F by renaming the Genesis 3 folder to Genesis 8 (DAZ forum).',
      picture=None),
 dict(id='gd-skin-patches', name='GD G8 Skin Patches (vitiligo / skin variation set)', maker='GD (per FREE_ALTERNATIVES.md)',
      category=['skin'], target_bases=['G8F'], dial_range=[0.0, 1.0], price_usd=0.0,
      licence='Free (filled the vitiligo lane in hunt #2, 2026-12-03; per-item terms at pull time).',
      source_url='https://www.renderhub.com/',
      status='catalogued', file=None,
      changes='Skin-patch texture components (vitiligo and other skin variation) that layer over a girl\u2019s own skin set.',
      picture=None),
]

# Deliberate, recorded applications (physique lock: a component joins a girl's
# build ONLY as a record like this, with provenance + licence inherited from
# the component manifest).
APPLICATIONS = [
 dict(girl='menat', component_id='sy200-g8', dial='PBMSY200GlutesSize', value=0.0, range=[-0.5, 1.0],
      method='dsf-delta-to-shapekey (additive key COMP_SY200_GlutesSize, basis untouched)',
      status='pilot_proof',
      proof='Pilot 2026-12-08: 765/765 DSF deltas applied as one additive shape key on CP_Menat Mesh; all 238 pre-existing keys byte-identical after (sha256 per key); 75% of displaced verts land in the hip band (height fraction 0.45-0.65) vs 33% random baseline; displaced centroid at hip height 0.948 m. Pilot file: ~/workspace/xxxsl-wiring/component-pilot/menat_components_pilot.blend (dial left at 0.0 - no physique change shipped). Katarin negative control: her port reordered the DAZ vertex buffer and DSF placement scatters (measured), so per-girl vertex-order validation gates every application.'),
]  # see COMPONENT_SYSTEM_REPORT.md

def main():
    comp_dir = os.path.join(REPO, 'components')
    os.makedirs(comp_dir, exist_ok=True)
    feed = {
        '_about': ('XXXSL component library feed. A component is a swappable part pack '
                   '(morph dials, geografts, jiggle sets, skin sets) that applies ADDITIVELY '
                   'to a girl: her own shape keys are never renamed or overwritten '
                   '(ADD_NOT_REPLACE_RULE.md). A component becomes part of a girl\u2019s build '
                   'only as a deliberate recorded dial setting in "applications" (physique lock), '
                   'with provenance + licence from her component manifest in <repo>/components/. '
                   'Components sit UNDER attires: attires refit over the dialed body per the '
                   'per-body fitting rule (FITTING_AND_WARDROBE_SYSTEM.md). Consumed by the Locker '
                   'customization / parts-selection UI and the creation flow alongside '
                   'morph_map.json (her own keys) and morph_packs.json (role-space presets).'),
        'version': 1,
        'components': [],
        'applications': APPLICATIONS,
    }
    for c in REGISTRY:
        man = dict(c)
        man['manifest'] = 'components/%s.json' % c['id']
        with open(os.path.join(comp_dir, c['id'] + '.json'), 'w') as f:
            json.dump(man, f, indent=1)
        feed['components'].append({k: c.get(k) for k in
            ('id','name','maker','category','target_bases','dial_range','licence',
             'price_usd','source_url','status','file','changes','picture')})
        feed['components'][-1]['manifest'] = 'components/%s.json' % c['id']
    out = os.path.join(PROJECT, 'league', 'data', 'components.json')
    with open(out, 'w') as f:
        json.dump(feed, f, indent=1)
    repo_copy = os.path.join(REPO, 'builds', 'siren_league_game', 'league', 'data', 'components.json')
    os.makedirs(os.path.dirname(repo_copy), exist_ok=True)
    with open(repo_copy, 'w') as f:
        json.dump(feed, f, indent=1)
    print('components:', len(REGISTRY), '-> manifests in', comp_dir)
    print('feed ->', out)

if __name__ == '__main__':
    main()
