# HANDOFF — Big pile landing (Dec 11 2026, Jay order: everything into repo, off local disc)

Route proven: GitHub API direct (gh api git blobs/trees/commits), small batches, blob SHA verified, read-back verified, local deleted ONLY after verified. Clone route failed on disc quota — do not clone.
Docs landed first: 57 files/754,731 B (commits 7f438f6, 07efb1f, 0e55a3b, 4d6a721).
Split model pieces: landing-staging/repo-pieces 18 slugs/252 pieces/~5.08 GB -> binaries-pieces/binaries-pieces/<slug>/ in batches, parallel workers. First batch commit 3a5ffd7 (4 files/83,886,080 B verified+deleted local).
Other agents: do NOT duplicate landing of repo-pieces; your part = keep building/checkpointing, name finished piles in agent_comms for landing; our part = land+verify+delete local. Running lane files untouched until checkpointed. Never delete only-copy unverified. Raw videos -> split pieces archive repo.
Remaining piles after pieces: gear-hunt pulled+pulled2, Eirie checkpoint, template-system, balls, combat/soft-body docs, landing-staging rest, full workspace/home sweep by lane/repo.
