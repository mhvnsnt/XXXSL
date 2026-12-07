# TOP-LEVEL STANDARD — how XXXSL work is done (boss rule, 2026-12-06)

This rule outranks convenience. It exists because work kept getting logged
as broken instead of fixed, exported with broken tools, and left hostage
on one disk.

## 1. Top-level industry-standard tools only
- Always use the top-level, industry-standard, current version of the tool
  for the job: exporter, importer, decoder, encoder, extractor, converter,
  rigging, retargeting, cloth, physics. Examples of the class meant:
  Khronos glTF reference tooling / Blender's official glTF exporter,
  Godot's official export pipeline, Faceform Wrap for fitting,
  Marvelous Designer for garments, the source format's own official or
  community-standard decoder — never a half-working script when a standard
  tool exists.
- Never use a known-broken exporter/tool and ship its output. If the
  standard tool fails, say which tool, which version, and the exact
  failure — then use the next standard tool, not a shortcut.
- No lazy substitutions: no procedural stand-ins for real assets, no
  uniform scaling for fitting, no "close enough" when the standard method
  exists. Hand-building is only for a genuine gap or something innovative
  that has never been done — and the gap gets recorded.

## 2. Do and fix, don't just log
- A logged gap is not work done. Every gap, defect, or "blocked" entry
  must carry: the fix attempted, the tool used, and the next concrete
  action with an owner. If a fix is possible in the same session, it is
  done in the same session.
- Audits end in repairs or in a named, dated next action — never in a
  list of problems nobody is fixing.

## 3. Nothing held hostage
- Every finished or recovered item is pushed to main (or its named repo)
  in the same session it is made: files, manifests, hashes, and the doc
  that explains them. Work that only exists on one disk or in one chat
  does not count as done.
- Binaries go by the repo's binary route (git/web upload per
  PUSH_BINARIES.md); text goes by snapshot push. "The tool can't push
  binaries" is a routing fact, not a reason to leave work unlanded —
  stage it, name the folder, and record exactly what upload remains.

## 4. Suggestions are part of the job
- Every progress report ends with research-based suggestions: the next
  most helpful steps, new tools/sources/methods found, and what they
  would unblock — like a suggestion box, not just a status list.
- Suggestions are offers with reasons and payoff, ranked. The boss picks;
  accepted suggestions become tracked work.

## 5. Progress reporting
- Every working message carries the PROGRESS_TO_100 board. Percentages
  move only on proof (render, test, live run, landed file). Expansion
  content starts only after everything is at 100%.
