# CUSTOMIZATION SYSTEM — create-a-player, commercial standard

Status: DESIGN SPEC, ordered by the user 2026-12-10. Repo home (on landing):
`docs/CUSTOMIZATION_SYSTEM.md` (mhvnsnt/XXXSL, main).
Companion specs: `docs/PARTS_TAXONOMY.md` (slot tree), `docs/PARTS_CATALOGUE.md`
(registered pieces), `docs/CUSTOMIZATION_MENUS.md` (menu organisation),
`docs/FITTING_SYSTEM.md` (per-body fitting standard).

## What the user ordered, in his framing

The WWE 2K create-a-player system in the game, commercial standard: pick a
template body and a template face, then swap eyes, nose, mouth, eyelashes,
iris, hair, and morph the face/body away from the template with sliders —
keeping some flavour of the starting template underneath, with the player's
customization built on top. The system and the parts/customization structure
are not proprietary; get all of that in.

## Sources and method — stated plainly

- No WWE 2K files are on this machine. The 2K extraction (decoder and
  mesh-bearing files) sits on the Oracle cloud machine.
- What we hold here is catalogue material: `in-game-assets/sources/wwe2k-cak/`
  carries the create-a-wrestler parts catalogue organised by slot
  (bakedfile02, 197 entries; bakedfile50, 89 entries). That catalogue is what
  the slot structure below is checked against, alongside the public,
  observable structure of the commercial customizers (template presets →
  per-feature sculpt sliders → per-slot part swaps → body sliders →
  save-as-recipe).
- When the Oracle crew lands the extraction in the repo, its catalogue gets
  reconciled against this spec slot by slot; any slot we missed is added.
- The implementation is standard technique in our own code (Godot blend
  shapes + material/texture swaps + skinned mesh swaps). No commercial mesh,
  texture, or code is copied. The categories, mechanics, and menu structure
  are the system; every asset that fills a slot comes from our own library
  (owned packs, free downloads, licensed sources already in the repo).
- Nothing in this lane is, or may be described as, a straight pull of 2K
  files. If a future lane does pull from the Oracle extraction, it says so
  explicitly with provenance.

## The commercial structure, mapped onto what we hold

The 2K-style customizer has five layers. Each maps onto a mechanism we
already own and have proven:

### 1. Template presets (the starting flavour)
Commercial: pick a preset body type and a preset face; everything after is
an offset from that template, so the template's flavour stays underneath.
Ours: a DAZ Genesis character **is** a dial recipe — a named set of morph
dials at named values over the Genesis base figure. A template preset is
therefore just a stored recipe:
- Template bodies: Genesis 8 Female base + body-dial sets. Held now:
  Eirie (body+head morphs), Arzu, Nanami, Anemi, Meena, Mukta, Gymbo Fantasy
  FBB, Gymbo Female Bodybuilder. Landing today (parallel RenderHub lane):
  Adya Morph and HXD Gina join as template face/body presets; Art Theory
  Body Morphs and Alternative Genders for G9 join as slider sets (layer 3).
- Template faces: the head/face dial subset of the same recipes, stored
  separately so body template and face template can be mixed (Eirie body +
  Nanami face, etc.). This is exactly the commercial "body preset / face
  preset" split.
- Rule: choosing a template never destroys the player's slider work.
  Switching template re-bases the recipe; player offsets (layer 3) ride on
  top, which is how the template flavour stays underneath the customization.

### 2. Face sculpt sliders (per feature)
Commercial: grouped sliders — eyes (size, spacing, height, angle), nose
(width, length, bridge, tip), mouth/lips (width, fullness, height), jaw
(width, chin), cheeks, brow, forehead, ears.
Ours: DAZ face morphs are stored vertex offsets blended by dial value,
additive — the same mathematics as commercial sculpt sliders. Each slider in
the UI drives one morph target (blend shape) on the pilot mesh, value
-1..+1 where the morph supports negative, else 0..1. Slider groups in the UI
mirror the commercial grouping: Eyes / Nose / Mouth & Lips / Jaw & Chin /
Cheeks / Brow & Forehead / Ears.
- Held dials today: each Genesis girl's head morph + the component dials in
  `components/` (Bimbo Lips is the proven example: additive, pilot-proven,
  pre-existing keys byte-identical). Zhi morph likewise.
- Gap named honestly: a full per-feature face-dial library (individual nose /
  eye-spacing / jaw morphs) is thinner than the commercial set. Fetch
  targets go through the free-claim lanes ($0 without the user's buy word);
  every landed dial registers in `components/` and appears in the menu
  automatically (one data feed rule).

### 3. Body sliders
Commercial: height, build/muscle, fat, chest, waist, hips, glutes, arms,
legs — plus, in our game, the league's own dials.
Ours: body morph dials the same way. Held: Eirie body morph, Gymbo dials,
Bimbo Lips (face), SY Big Booty class components; landing today: Art Theory
Body Morphs and Alternative Genders for G9 as slider sets. Components are
additive dials, never overwrites (standing rule), and always sit UNDER
attires in the layering order — attires refit over the dialed body
(`docs/FITTING_SYSTEM.md`).

### 4. Part swaps per slot (meshes and textures)
Commercial: hair style/colour, eye colour/iris, eyelashes, eyebrows, makeup,
face paint, tattoos, then the full gear tree.
Ours: `docs/PARTS_TAXONOMY.md` slots, filled from `parts_catalogue.json`
(338 parts registered; face paint and elbow pads are the named empty slots).
For the create screen specifically:
- **Iris / eye swaps**: texture-layer swap on the eye material. Captivating
  Gaze (landing today) is the iris/eye swap library. Eye shape stays a
  slider (layer 2); iris design/colour is a swap. Never conflated.
- **Eyelashes**: mesh swap where the girl ships lash meshes (Eirie's recipe
  carries 3 stock lash dials; Mandy/Lucia-class girls ship lash meshes),
  dial where she ships lash morphs. Both register under the same slot.
- **Hair**: mesh swap from the hairstyles slot (Cartoon Hair 50+ library
  held, 210 style groups; each girl's own hair in her attire library),
  fitted per head, never uniform-scale. Colour is a material tint variant
  (reskin rule: original stays selectable, reskins are additional entries).
- **Nose / mouth "swaps"**: in the commercial games these are sculpt-slider
  presets, not mesh swaps, on a single base head. We do the same: named
  feature presets (e.g. "button nose", "full lips") are stored mini-recipes
  of the layer-2 sliders. True mesh-level nose/mouth swaps would need
  per-girl authored parts and are NOT promised.
- **Face paint / makeup / tattoos**: texture-layer pieces on the head/body
  slots (taxonomy rule), swappable per player; dedicated set is a named gap.

### 5. Save-as-recipe
Commercial: the created wrestler saves as a recipe (preset + slider values +
part choices), reloadable and shareable.
Ours: one JSON recipe per created player:
```json
{
  "recipe_version": 1,
  "template_body": "eirie",
  "template_face": "nanami",
  "face_sliders": {"lips_fullness": 0.6, "jaw_width": -0.2},
  "body_sliders": {"glutes": 0.8},
  "swaps": {"iris": "captivating-gaze-07", "hair": "cartoon-hair-112",
            "lashes": "stock-lash-2"},
  "attire": {"...": "parts_catalogue ids per slot"}
}
```
Recipes live in the player profile save; a recipe plus the library rebuilds
the exact girl. Roster girls are themselves recipes (their dial sets), so a
signed girl can be opened in the creator as a template — with the physique
lock respected: editing a signed girl's recipe creates a copy; her canonical
physique is never overwritten without the user's explicit say-so.

## Screen flow (commercial pattern, our menus)

Character select → **Create / Customize** → template body → template face →
face sculpt (grouped sliders, face camera) → swaps (iris, lashes, hair,
paint) → body sliders (full-body camera) → attire/gear by slot
(`docs/CUSTOMIZATION_MENUS.md`) → name + save recipe. Sport context carries
through: per-sport gear defaults, cross-sport swaps only as player choice,
never the base (standing rule). Per-player identity inside team kits applies
to created players exactly as to signed girls.

## Build order

1. **Pilot girl first**: one Genesis-built girl with the most dials, screen
   proven in-engine with pictures at each stage (all angles + face
   close-ups, inspected at full size before anything is called working —
   the visual proof gate). Template presets, feature sliders, iris/lash/hair
   swaps, body sliders, save/load recipe all working on her.
2. **Generalize**: every Genesis-built girl becomes a template; component
   dials and catalogue parts feed the menus from the one data feed.
3. **Today's 5 RenderHub packs** (parallel lane landing them): Art Theory
   Body Morphs + Alternative Genders → slider sets; Captivating Gaze →
   iris/eye swap library; Adya + Gina → template presets. This lane consumes
   them once landed; it does not duplicate the landing work.
4. Non-Genesis girls (own-mesh models) join as fixed templates with swap
   slots only, until/unless they carry morph sets; stated plainly in the UI
   rather than faking sliders they do not have.

## Hard rules carried into this system

- Additive dials, never overwrites. Originals never overwritten; reskins and
  fitted variants are additional entries.
- Physique lock: no signed girl's body/face/bones/keys change without the
  user's explicit say-so. The creator edits copies/recipes.
- Quality floor: Street League level or better; blocky toy style banned in
  every slot (standing rule, 2026-12-09).
- Bare-body default (D0) and Carolina exception unchanged; bikini is its own
  attire. Per-sport defaults; cycling helmet is cycling gear only.
- $0 fetch priority; paid items only on the user's explicit buy word.
- Nothing counts as done unless it is on origin/main and verified there;
  visual claims need zoomed pictures inspected by eye, file checks alone
  never suffice.
