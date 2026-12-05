# Compat bridge for 3d-fighter binary resources

3d-fighter's binary `.res` files (character body/outfit meshes under
`modules/fighter3d/assets/`) store texture paths from the module's original
project layout (`res://assets/...`). Binary resources cannot be path-rewritten
like text scenes, so the 16 base/hair textures those `.res` files reference
are ALSO kept at the original locations under this folder (base/hair textures, the aelia source textures, and a few OpenFairway course/scene paths its binaries reference)
(`assets/characters/base/`, `assets/characters/hair/`). They are byte-identical
copies of the files in `modules/fighter3d/assets/characters/...`.
If a vendored `.res` ever references a new `res://assets/...` path, copy that
file here too (same relative path) and re-import.
