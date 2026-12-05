# Pro face+body rigs — Blender Studio (CC-BY)

Film-quality reference rigs for studying deep deformation. NOT downloaded (disk discipline + they're 190–400MB each) — grab from the links below.

License for all: **CC-BY** — free to use and adapt, including commercial, WITH attribution to Blender Studio / Blender Foundation.

## Rain — the study rig

- **v3 (current):** https://studio.blender.org/characters/rain/v3/ — updated for Blender 4.1+
- **v2:** https://studio.blender.org/characters/rain/v2/ — ~190 MB, Blender 3.0
- **v1:** https://studio.blender.org/characters/rain/v1/ — Blender 2.80
- **Credit line:** `Rain Rig (CC) Blender Foundation | studio.blender.org`

**Why it's deep (what to steal):**
- Generated with **CloudRig** (Blender Studio's rig generator — Rain v1's hand-rigging pain literally created it).
- **Layered face controls with shape-key correctives** — the face is driven by mechanism bones (AIM-TAN / TAN / DEF chains with damp-track constraints) layered under corrective shape keys. This is the pro answer to "face doesn't collapse when smiling wide."
- **Bendy-bone deform chains** that hold their shape identically in rest and pose mode.
- IK/FK toggle **with snapping** on limbs, **stretchy IK** on limbs and spine, FK hinge toggles, IK parent switching with snapping.
- Custom rig UI auto-runs from scripts embedded in the .blend — no addons required.
- Usage: Link/Append the collection starting with `CH`, Make Library Override, save + reload so scripts execute.

**Physics-play angle:** put Wiggle 2 on her hair/ear chains, Ragdoll Kitten on the body, drive the corrective shape keys harder for squash-and-stretch.

## Spring — the film heroine

- **Download:** https://studio.blender.org/characters/spring/v1/ — **406.5 MB**, CC-BY
- Blender 2.8–3.6. **Requires the BlenRig addon** (vendored in the playground at `addons/blenrig/`) for best experience.
- Usage: File → Link → the `CH-spring` collection (Instance Collections ON).

**Why it's deep:** the actual hero character from the Blender Studio film *Spring* — BlenRig muscle/mesh-deform soft deformation, full facial system, film-proven topology and weight painting. The reference for "what a finished deform rig feels like."

## Also on Blender Studio (same license, same pattern)

- **Critter / Critter Evolved**, **One**, **Space Creatures** — creature rigs, same CC-BY terms.
- **Blender human base meshes** — CC0 (even freer than CC-BY), good bind targets.

## Workflow tip

Keep these OUT of git (hundreds of MB). Download to `local_models/`, then in Blender: File → Link → collection → Library Override. Study the face mechanism bones first — that's where 90% of the "deep rig" knowledge lives.
