# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 12:25 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U863, trust START_HERE.

## Just finished

U856–U863. Do not redo U244–U863. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U856 XMLSerializer — `e6d67be0e9c4ec16cea483581d112e9b9ac3a09f` (not U855)
- U857 getSelection — `c95fba74bd0ac532e1a1c35a396df96053c7b533`
- U858 window.name — `80feee25e37b308d4eca44d2b38754a3bd02bd4a`
- U859 history.length — `136d9afe59b4b19795527c996ee4c4dd24c45075` (not U698, U704, or U705)
- U860 document.implementation — `a104b18c0b7bd4579fc2bc06b1980a1c91989809`
- U861 getBoundingClientRect — `e89fce324d5e74c2dadd7c5da2aca7a46cd011ed`
- U862 cloneNode — `8bbb314d951bc3dd789a9ee90fd7ba7dfc526229` (not U831 or U833)
- U863 document.createAttribute — `f2e676844bb08774deb70832d4813a0966bf7d82` (not U838)

Tests/CI NOT RUN. Issue #1 OPEN. M856-01 through M863-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans. `Worker(` does not match `layoutWorklet`, `paintWorklet`, or `animationWorklet`. `\bfetch\s*\(` does not match `fetchLater(`.

## Next, re-scan before writing

Further absent APIs not previously unitized. Confirm absence and no existing unit file before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
