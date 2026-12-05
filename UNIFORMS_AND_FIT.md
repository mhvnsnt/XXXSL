# UNIFORMS AND FIT — How We Get Custom Uniforms That Fit Right

Built 2026-12-03, boss's order: generative logos, our own colorways, and
uniforms that FIT CORRECTLY on every girl — not one-size-fits-all.

Plain rule that drives everything below: **a uniform only looks right if it
was shaped on the body wearing it.** A jersey built for one body will clip
through (poke into) or float off a different body. So every kit gets fitted
per body, the same way the models themselves get fitted.

---

## 1. How GTA 5 clothing actually fits

- A GTA ped's clothes are **components** — separate pieces that sit in
  numbered slots on the body (top, pants, shoes, hair, and so on). Each
  piece is its own mesh with its own texture.
- Every clothing mesh is **weighted to the skeleton** — tied to the bones,
  so it bends when she moves. A piece weighted wrong stretches, tears, or
  sticks to the wrong limb.
- **MP Female's clothing system is built for MP Female's body.** Her tops,
  shorts, and jerseys were shaped on her exact body, so they fit her
  perfectly out of the box — and they fit NOBODY else perfectly. Put her
  jersey on a thicker or thinner body and it clips through the skin or
  hangs in the air.
- Add-on clothing (ours) is made in **Blender with Sollumz**: build or take
  the piece, shape it onto the body that will wear it, weight it to the
  league skeleton, export it as a component. Shaping it onto the body IS
  the fitting step — skip it and the piece clips.

**Bottom line:** fitting = shaping each piece on the actual body + weighting
it to the skeleton. There is no shortcut around that step; there are only
ways to do it once per body type instead of once per girl.

---

## 2. Our bodies: 4 types + dials — so one jersey can't fit all

Our girls come in 4 body types — **Slim, Athletic-Buff, Curvy-Thick,
Heavy-Fat** — plus per-part dials (butt, breasts, hips, waist, thighs,
shoulders, and the rest) that can push any one part bigger or smaller.
One jersey mesh cannot fit all of that. Three fitting routes cover
everybody:

### Route A — MP Female system (Atlanta Alphas and MP-based girls)
- Build each kit **on the MP Female body** and ship it through her normal
  component system.
- Her body IS the base the system was made for, so the fit is exact, and
  every girl built on MP Female (Rosa and the Atlanta Alphas builds) wears it
  with zero extra fitting work.
- This is the fastest route and the first one we do.

### Route B — Blender fit for Blender / DAZ girls
For the Blender-original and DAZ girls (most of the roster), the kit is
fitted on a COPY of her body in Blender:
1. Put the clothing piece over her body.
2. **Shrinkwrap / surface-deform** the piece so it hugs her shape.
3. **Transfer the weights from her body** to the piece, so it moves
   exactly like her skin does.
4. Save it as HER fitted copy. Originals stay untouched (Perfect Base
   Rule — all fitting happens on copies).
- **Fit variants by body type:** instead of fitting all ~140 girls one by
  one, we fit the kit once per body type (4 fits), and the SAME per-part
  dials that shape her body shape her clothes — dial the breasts up, the
  jersey's chest follows, because the fitted copy carries the same
  shape keys / morphs as the body under it (Source-First Rule: the dials
  come from her own source files first).
- A girl whose dials sit far outside her body type's normal range gets a
  quick individual fit pass. Everyone else wears her body type's fit.

### Route C — Uniforms as separate pieces (always)
Every kit is built as **separate components, never one lump**:
- Jersey top (fits torso + arms)
- Shorts / pants (fits hips + thighs)
- Pads (football: shoulder pads as their own piece over the jersey)
- Helmet (fits the head — head sizes barely change, so helmets are
  near-universal)
- Why separate: each piece only has to fit the body part under it. A
  Curvy-Thick girl can take the thick-fit shorts with the standard top
  dialed up at the chest. Mixing pieces per part is how real kits handle
  different bodies, and it's how we will too.

---

## 3. COLORWAYS — home / away / alternate for every team

Every team gets **three colorways** from its own team colors:
- **Home** — the team's main colors
- **Away** — mostly white / light version
- **Alternate** — the team's loud version (second color leads)

The workflow, same for every team:
1. **One base kit, plain white texture.** The jersey/shorts meshes are
   built and fitted ONCE (per body type, per Route A/B). The white base
   texture is the master — shading, seams, and fabric folds live in it.
2. **Recolor copies.** Each team's version is a copy of that texture with
   the colors swapped to the team's colors. No mesh changes — colorways
   are texture work only, so a new team kit is fast once the base fits.
3. **Logo + number decals.** The team's badge (see LOGOS.md) and each
   girl's jersey number go on as decal layers over the recolor — chest
   logo, back number + name, small logo on the shorts.
4. **File it per team:** `uniforms/<team>/home`, `.../away`, `.../alt`,
   each holding the fitted pieces for all 4 body types.

Teams with colors already set: Cutters (black/red/white), Goths
(black/grey/pastel purple), Jersey Cheerleaders (pastel pink/white/hot
pink). The other teams' colorways wait on the boss's color picks — the
base white kit gets built first either way, so no time is lost.

---

## 4. What we already own vs what's missing

**Owned (fits this plan):**
- **Male & Female Basketball Jersey Pack 1.1** (sixtentinayt, GTA5-Mods) —
  the base basketball kit: fitted on MP bodies already, white-base
  recolor workflow applies directly. *(Landed via the GTA run; filing
  check still owed.)*
- **Cheerleader outfits** — Cheerleader Outfit MP Female (Jazlyn13, 26
  colourways — proof the recolor workflow works) + Cheerleader for MP
  Female (ViperCouture). The Jersey Cheerleaders' kit starts here.
- **Tracksuits** — Tracksuit Adidas + Sports Tracksuit for MP Female:
  warm-up / coach-side wear, same component fitting.
- **Weazel News Clothing Pack** — announcer/press kit.
- **Anderson Rohr mocap + the kits above** give us the full sideline
  look: players, cheer, press.

**Missing:**
- **A football kit** — no legit free female football jersey+pads+helmet
  set has been found yet (honest gap, hunted more than once). Fallback
  per Route C: build it as separate pieces — jersey top from the
  basketball/base top pattern, pads as a new piece shaped over it,
  helmet as its own prop piece. The pieces get built; they don't need
  one magic download.
- **Helmets and pads as separate fitted pieces** — same build job as
  above; helmet is the easy one (heads barely vary), shoulder pads need
  a per-body-type fit like any top.
- **Per-team recolors** — zero done yet; they start the day the base kit
  fit is proven (Section 5).

---

## 5. First-kit plan — Rosa first, then the league

Same first milestone as START_THE_GAME.md: **Rosa Delgado in the female
basketball jersey, on a court, dribbling + shooting.** The kit side of
that milestone, step by step:

1. **Fit the base basketball jersey on Rosa (MP Female body).** Route A —
   her own system, exact fit. Check in Blender + CodeWalker: no clipping
   standing, running, or shooting (test the poses, not just the T-pose —
   clipping shows up when she moves).
2. **White-base master texture.** Clean white kit, seams and shading in,
   logo/number decal spots marked.
3. **Rosa's decals:** league badge + her number on the master → her
   personal kit.
4. **Roll to the starting 5** (Summer, Coral, Ruby, Brick): Brick is the
   real test — she's the Bodybuilder body, so her fit proves the
   per-body-type variant route (Route B fitting on her body, dials
   carried over). If Brick's jersey fits clean, the system works for
   everybody.
5. **Per-team colorways:** once the fit is proven, recolor copies roll
   out team by team (Section 3 workflow) — Cutters, Goths, and Jersey
   Cheerleaders first (their colors are set), the rest as the boss picks
   colors.
6. **Football kit build** (separate pieces, Route C) starts after the
   basketball kit is proven — same fitting steps, pads + helmet added.

**Done means:** the piece fits standing AND moving, on her actual body,
with her dials at her normal settings — checked against the Perfect Base
Rule like every model.
