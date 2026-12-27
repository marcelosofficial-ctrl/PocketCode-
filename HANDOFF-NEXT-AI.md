# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-27, about 13:43 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U935, trust START_HERE.

## Just finished

U928–U935. Do not redo U244–U935. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U928 scrollWidth — `2fd5a90c2dca47ba08190b0a048bf3d5e278d299` (not U767/U765/U861)
- U929 scrollHeight — `0b7cf49a75f8386c0aa7279afa509d448391497d` (not U928/U768/U766)
- U930 clientWidth — `dd4db232967ddd7a3a0fed387b2374b04b83669c` (not U928)
- U931 clientHeight — `fa36202bcdd2c3978c6006491eda0b6986dd8351` (not U929/U930)
- U932 offsetWidth — `d8b0e4220ccb08ba6256da21488f287d6ace5894` (not U928/U930)
- U933 offsetHeight — `64e018a81262f214dd477ff6b17c211ba9b9c036` (not U929/U931/U932)
- U934 offsetLeft — `f04295bb74acab329fee120308401f01a608e867` (not U786/U790)
- U935 offsetTop — `a10e5933c61ccbba0b3e73b4c6edbb1521f4069d` (not U934/U787/U791)

Tests/CI NOT RUN. Issue #1 OPEN. M928-01 through M935-01 owner-gated.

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
