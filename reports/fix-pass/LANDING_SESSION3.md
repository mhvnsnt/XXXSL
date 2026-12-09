# Session-3 landing — state and finish commands (2026-12-09 ~03:10 CST)

WHAT IS STAGED
- Pieces + manifests on disk in ~/workspace/xxxsl-git-fix2/binaries-pieces/:
  midna-std-glb (3 pieces, sha256 0055076d1db604ac079169198ba282becc5d199d24dc8403f755cc074311c81a),
  marisa-std-glb (5 pieces, c9cc330f9a6cf9e0aaace6306bd7b610310313d9a1e3b65250c17ad07c4ecbd0),
  laura-std-glb (3 pieces, de077f98a4a2d7d63c41551bd77e03408dbfeb936eb01efa71b0604a580f730e).
- Updated INGAME_FIX_PASS_REPORT.md (session-3 section) at
  ~/workspace/xxxsl-wiring/INGAME_FIX_PASS_REPORT.md.
- A git index with ALL of the above staged on top of origin/main@0a0b4b1 is at
  /tmp/fixidx2.index in the ~/workspace/xxxsl-git clone, and a `git write-tree`
  on it is RUNNING in the background (output → /tmp/wt2.out). Every clone on
  this box is blobless (promisor), so write-tree lazy-fetches through the slow
  proxy and takes many minutes; do not mistake it for a hang.

FINISH (once /tmp/wt2.out contains a tree hash T):
  cd ~/workspace/xxxsl-git
  export GIT_INDEX_FILE=/tmp/fixidx2.index
  C=$(git commit-tree $T -p 0a0b4b14c691e901504b799c3f1dc6c3f45517f3 \
    -m "Fix pass session 3: Midna + Marisa + Laura fixed in-engine D0 GLBs landed (binaries-pieces/{midna,marisa,laura}-std-glb, pieces + manifests) + INGAME_FIX_PASS_REPORT session-3 record (Laura UDIM face-drop mechanism isolated + repaired; Mandy body PASS with brow re-export queued; Lucia-hobossy/Vicki queued)")
  git push origin $C:main   # fast-forward only; if rejected, main moved —
                            # rebuild the index on the new origin/main and retry
  Verify: git ls-remote origin main == $C, and reassembly of each std-glb
  from the remote reproduces the sha256 in its manifest.

If the write-tree died instead: rebuild the index exactly as the session did
(read-tree origin/main into a temp GIT_INDEX_FILE, hash-object -w each file
from the fix2 staging dirs + the report, update-index --cacheinfo), then
write-tree → commit-tree → push as above.

ALSO STAGED LOCALLY (not part of this landing)
- Mandy's fixed GLB is installed in the Godot project (models/mandy.glb,
  304,964,648 B) and her capture is updated; her std-glb pieces are NOT yet
  staged because the brow-colour re-export (cfg_mandy.json already carries
  the fix) is still owed — land her GLB only after that re-export + capture.
- Contact sheet rebuilt at ~/workspace/xxxsl-review/signings2/ingame-d0-contact-sheet.png.
- D0_CHECKS.md (signings2) appended with the session-3 in-game status lines.
