# HANDOFF FOR THE NEXT AI — PocketCode

Written 2026-12-25, about 21:50 America/Recife (UTC-3), by CHOOM. For any future Grok, ChatGPT, Claude, or other assistant.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Active working branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Live head when this note was written: `06680b76be541cfb3d64f841523af9656ae23771` — docs(pocketcode): index U376-U378 G2 audits.
- Resume files on this branch:
  - `AI_COLLAB/START_HERE_AI.md` (updated in `9c39258815d978407a3c0a5eaaf1109f1418f47c`)
  - `AI_COLLAB/STATE.md`
  - `AI_COLLAB/INDEX.md`
  - `AI_COLLAB/CHECKPOINT.md`
- This handoff was added only on the working branch. Do not copy it onto `main`.

## Current unit

U376–U378 G2 source-pinned audits are complete:

- U376 `navigator.javaEnabled` — `a517c8e3dc00ed535181d5ac431baf697792512e`
- U377 `document.defaultView` — `9420623fc49e2fce5bd52bdae974a03961853ea5`
- U378 `window.external` — `da673a5f0cb55cd70c17dadacfcdd0c6e38ec076`

Next named by START_HERE: continue the sequential G2 boundary scan for remaining web APIs not yet covered.

Tests/CI for these audits: NOT RUN. Issue #1 remains OPEN. M376-01 through M378-01 remain owner-gated.

## Guardrails

- NEVER merge to `main`.
- Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched.
- M-proposals stay owner-gated. Do not implement them without approval.
- Stay on `pocketcode-ai-workflow-director-research-2026-10-28`.
- Do not touch RevDev or LingoMingle from this project.
- One unit per continue unless the owner explicitly authorized a multi-unit pass. CHOOM's manager notes allow substantial verified multi-unit progress, but do not skip verification and do not implement gated proposals.

## Exact next steps

1. Fetch the live head of `pocketcode-ai-workflow-director-research-2026-10-28`. If it moved past `06680b76`, trust the newer START_HERE / STATE.
2. Read `AI_COLLAB/START_HERE_AI.md`, then `AI_COLLAB/STATE.md`.
3. Continue the next uncovered G2 boundary audit. Do not redo U376–U378.
4. Do not edit checker, test, preview, or SECURITY files unless a later authorized unit says so.
5. Commit the audit, update START_HERE / STATE / checkpoint, and name the next API.
