# FITTING SYSTEM — per-body garment fitting (XXXSL)

Status: IMPLEMENTED STANDARD, 2026-12-08. Extends the fitting spec in `FITTING_AND_WARDROBE_SYSTEM.md` (slot taxonomy, landmark table, fit QA gates — all still in force) with the transfer methods and the per-girl variant rule. Clean-room: public industry methods only; no commercial game code, meshes, or textures.

## 0. The rule the user set (2026-12-08)

Uniforms and accessories are fitted **per team and per model**, the way commercial games do it: a garment is never scaled by one uniform number onto a different body. Every fitted piece is produced from the girl's **actual body shape** — her morphs/dials/shape keys at their set values — and stored as **her own variant** of that piece. Her original pieces are never overwritten (attire reskin rule, 2026-12-08): original, team-reskin, and fitted variants coexist and stay selectable.

## 1. How the commercial standard actually works (the three mechanisms we use)

1. **Shared-morph following (the DAZ / WWE-CAW mechanism).** A garment built on a base figure carries the *same morph deltas* as the body. When a body dial moves, the garment's corresponding verts move by the same deltas — the garment follows the body vertex-for-vertex. In the DAZ Genesis ecosystem this is **Auto-Follow**: any conforming figure (clothing) automatically inherits the body morphs of the figure it is conformed to, projected onto the garment's own topology. This is the native route for every G8F girl and every G8F garment: conform in DAZ/Diffeomorphic, dials set on the body, garment follows, export the *fitted state* as that girl's variant.
2. **Wrap / surface transfer (the hero-body mechanism).** For bodies that are not the garment's native base (Blender-port girls, unique hero bodies), the garment is re-draped onto the target body: Blender **Surface Deform** (bind garment to a proxy of the source body, retarget the proxy to the target body shape) or **Mesh Data Transfer** (project verts along normals / nearest surface onto the target body, then offset by the slot's clearance from the landmark table). This is the same family as Wrap3-style garment retargeting used in production: shape comes from the target body, never from hand scaling.
3. **Per-physique authored variants (the WWE 2K mechanism).** Where a piece must hold a designed silhouette (helmets, pads, structured kits), one variant is authored/fitted **per physique class** and then fine-fitted per girl by routes 1–2. A piece is never stretched from one physique to another by scale alone.

## 2. The league pipeline (per girl, per piece)

1. **Measure.** Record the girl's landmark measurements (fitting spec §3 table) from her body at her set dial values → stored in her manifest as `fit_measurements`.
2. **Select route.** Native-base garment (same base family as her body) → Route 1 (Auto-Follow). Anything else → Route 2 (wrap transfer). Structured gear → Route 3 first, then 1/2.
3. **Fit.** Produce the fitted garment on her body at D0 + her component dials at their set values (components sit *under* attires: attires refit over the dialed body, per the component rule 2026-12-08). Clearance per slot from the landmark table.
4. **Weight transfer.** Skin weights transfer from the body (Data Transfer, nearest face interpolated) — never hand-painted from scratch, never copied from a different girl.
5. **Preservation check (hard gate).** Body mesh, rig, shape keys, morphs compared before/after the fit: the fit may not alter the body at all. Garment vert/face counts recorded. Any unexplained delta = FAIL + rollback.
6. **Register.** The fitted piece lands in her attires data (`builds/siren_league_game/league/data/attires/<slug>.json`) as an additional variant entry: `{piece, variant: "fitted", fitted_to: <her dial state>, method: autofollow|wrap|authored, source_piece: <original>}`. The original entry stays untouched.
7. **Render proof.** One worn render per fitted variant, filed with her D0/attire pictures.

## 3. DAZ-native specifics (G8F girls: Arzu, Nanami, Meena, Shinteo pair, Eirie, …)

- Character packs are morphs + materials on the shared Genesis 8 Female base. A G8F garment conformed to that base Auto-Follows **any** character's morphs — Arzu's heavy body, a Gymbo bodybuilder dial at 1.0, the dankedoo+SY heavy stack — with no per-girl re-authoring. Per-girl variants are then just the exported fitted states.
- The port path is Diffeomorphic (import_daz v5.3.0, installed): import figure + garments, set dials, the importer carries the follow; export fitted variants per girl.
- **Named prerequisite:** the Genesis 8 Female base figure geometry (`data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf`, from the free DAZ Genesis 8 Starter Essentials) must be in the DAZ content library on this machine before any G8F pack can be built, rendered, or fitted. As of 2026-12-08 it is **not in hand** — every other input (character morphs, Gymbo dials, SY dials) is landed in the repo. One free DAZ-account download closes this gap for the entire G8F lane at once.
- **Verification note (2026-12-08):** two in-hand candidate base meshes (the 17,801-vert "Base female" objects in the current Mandy working blends) were tested as substitutes and **rejected on evidence**: applying the makers' own .dsf morph deltas to them produced edge-stretch spikes (p99 18×) and negative mirror-symmetry scores — their vertex order is not DAZ order. No character build, render, or fit in this league is made on an unverified base.

## 4. Pilot

Pilot = the league bikini piece fitted onto Arzu (heaviest free G8F body; the user's named heavy-stack base), then the Arzu + dankedoo Obese + SY heavy stack variant. The pilot runs through Route 1 (Auto-Follow) the moment the §3 prerequisite lands; method, gates, and registration are defined above so the pilot is a production run, not an experiment. Status: OWED, blocked only on the named prerequisite file.
