# How to push the binary assets (the .webp / .png / .ttf / .glb files)

The Dec 6, 2026 text push (XXXSL_DEC2026_UPDATES.md, MANIFEST_DEC2026.md,
all logo/kit docs, in-game-assets docs) went through the GitHub connector,
which is UTF-8 text only — it cannot push binaries. The binaries are staged
here, deduplicated and SHA256-manifested, ready for a plain git push.

## What is in this folder

- 472 unique files, 284 MB total (deduplicated — 127 duplicate copies
  totalling 98.2 MB were left out; the full workspace inventory is in
  MANIFEST_DEC2026.json).
- Largest single file ~4.3 MB — well under GitHub's 100 MB per-file limit.
  No Git LFS is configured in mhvnsnt/XXXSL, and none is needed at this size.
- `MANIFEST_DEC2026.md` / `MANIFEST_DEC2026.json` — every file with its
  SHA256 and size. Verify after pushing: `sha256sum -c` against the manifest,
  or compare the repo file list to it.
- `XXXSL_DEC2026_UPDATES.md` — the locked-decisions doc (already pushed as
  text; the copy here is the same file, for the binary push to include).

## Push it (from a machine with git access to mhvnsnt/XXXSL)

```bash
git clone https://github.com/mhvnsnt/XXXSL.git xxxsl-push
cd xxxsl-push
git checkout main
git pull
# copy this staging folder's contents into the clone, preserving paths:
cp -r /path/to/xxxsl-push-staging/. .
git status --short | head -50
git add logos-generated teams-kit san-antonio-stars-kit in-game-assets \
  parts-assets-hunt.md parts-assets-hunt-opensource.md parts-assets-hunt-repos.md \
  parts-assets-hunt-variants.md open-spots-plan.md physique-fill-plan.md \
  reference-images-20-outfit-audit.md repo-hunt-gap-parts-2026-12-06.md \
  XXXSL_DEC2026_UPDATES.md MANIFEST_DEC2026.md MANIFEST_DEC2026.json
git commit -m "XXXSL Dec 6, 2026: team logos, kits, lingerie levels, in-game assets (Marquis locked)"
git push origin main
```

Or upload the folders via the GitHub web upload (the way this repo was
built): Repository → Add file → Upload files, folder by folder.

## What is NOT in this folder (do not add it)

- WWE 2K26 commercial game files, Tekken 7 commercial GLBs, Def Jam ISO,
  any commercial rip, any .env / credential.
- `cairo-snipers/` superseded logos, `teams-kit/overwatch-squad/`
  superseded kit, generation `.json` sidecars, alpha backups.
- PR #1 (CI cascade) — do NOT merge it.
