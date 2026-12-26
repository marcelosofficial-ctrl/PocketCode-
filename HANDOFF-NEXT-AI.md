# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-25, about 22:17 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U393, trust START_HERE.
- Resume: `AI_COLLAB/START_HERE_AI.md`, `STATE.md`, `INDEX.md`, `CHECKPOINT.md`.

## Just finished

U388–U393. Do not redo U244–U393.

- U388 SpeechRecognition — `8d5698d4cf410fe9a5e3c4ddcf50583a04b3b5df` (not U314 speechSynthesis)
- U389 execCommand — `a75cbae47159cb579cbb1bf9c9d7f00abcafc88e`
- U390 WebGPU — `0177100b3351651927add190d1f3514f356f386e` (WebGL not scanned)
- U391 crossOriginIsolated — `fcaf972fa3a3fc15dceb4b4e0f4720e6ee770f8a`
- U392 captureStream — `94bfa0b1304cd04a00e37c64d255d591d7532c12` (MediaRecorder not scanned)
- U393 history.back / go / forward — `dd24b6c20521933cffddb90c8f7f5e6e29522da9` (not U294 or U345)

Tests/CI NOT RUN. Issue #1 OPEN. M388-01 through M393-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

## Next, already confirmed absent

`periodicSync`, `document.forms`, `window.toolbar`, `window.menubar`, `window.locationbar`, `requestVideoFrameCallback`, `scheduler.yield`, `getSelection`, `location.reload`, `location.replace`. Re-scan before writing.

U244–U381 index text: blob `6caaafbf67fe2219f57765b39c324196a9b25d36` in commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`. U382–U387 index commit: `6f641b0a136d561ae61ad28e2226a5e64466a31c`.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
