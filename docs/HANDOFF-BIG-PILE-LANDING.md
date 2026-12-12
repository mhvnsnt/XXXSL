# HANDOFF — Big pile landing (updated Dec 11 night)
Route: GitHub API direct, small batches, blob SHA + read-back verify, delete local only after verified. 20MiB blobs intermittently 401 under parallel load; 10MiB subpieces work.
Landed mhvnsnt/XXXSL main: docs+handoff; ALL split model pieces (binaries-pieces/binaries-pieces/<slug>/, whole or .sub00/.sub01+.submanifest.json sha256 — concatenate subs to restore piece, then pieces per slug manifest); archives/balls-lane.tar, eirie-checkpoint.tar, template-system.tar, gear-hunt.tar, landing-staging-rest.tar (each .subNN + .submanifest.json, concatenate to restore tar).
Do not duplicate: pieces/balls/Eirie checkpoint/template/gear/landing-staging are in repo; local sources deleted after verify.
Add onto: remaining sweep piles (xxxsl-work rest, video-mocap 25G to archive repo split pieces, pokemon clone, browser_downloads, etc.) same route, appropriate repo per lane, update this handoff each batch + agent_comms pointer.
