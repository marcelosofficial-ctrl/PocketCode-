# HANDOFF FOR THE NEXT AI — PocketCode

Updated 2026-12-26, about 03:14 America/Recife (UTC-3). This file lives only on the working branch. Do not copy it onto `main`.

## Where you are

- Repo: `marcelosofficial-ctrl/PocketCode-`
- Branch ONLY: `pocketcode-ai-workflow-director-research-2026-10-28`
- Fetch live HEAD before writing. If START_HERE names a unit past U703, trust START_HERE.

## Just finished

U694–U696, U698, U699, U702, and U703. Do not redo U244–U703. Do not create another getComputedStyle, setPointerCapture, or moveBefore file.

- U694 layoutWorklet — `78cd9fcb68e7c36300b4dc9464dd85600ae7c82a` (not U688; not the `Worker(` ban)
- U695 ViewTimeline — `ab88ed71dbf0cadc127ab9a565a715e91812e8ec` (not U691)
- U696 orientation.unlock — `8b5e604ab2b8231a930bb3ea91a39ea673ceb08e` (not U687)
- U698 history.back — `e601d662eb6b8d065530af4d9512c99d779b7d8e` (not U693)
- U699 IdentityCredential — `7daec5d4fc6787bc7b9003c084895d6ce63e5d99` (not U676 or U686)
- U702 elementsFromPoint — `bb3bff3db8ad4b18bceb5b7a842f865e5ddb5a0d`
- U703 animationWorklet — `d2d090ecb09e30243fd6dcfbe833bd2e48276ec6` (not U688; not the `Worker(` ban)

U697, U700, and U701 were not issued. Those filenames already belonged to older units.

Tests/CI NOT RUN. Issue #1 OPEN. M694-01 through M696-01, M698-01, M699-01, M702-01, and M703-01 owner-gated.

## Source pins (unchanged)

checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 `test_*`); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

`FORBIDDEN_SCRIPT` already names `fetch(`, `XMLHttpRequest`, `WebSocket`, `EventSource`, `indexedDB`, `localStorage`, `sessionStorage`, `serviceWorker`, `eval(`, `new Function`, `importScripts(`, `Worker(`, `SharedWorker(`, `import(`, clipboard read, drop listeners, `sendBeacon(`, `WebTransport`, `RTCPeerConnection`, `FileReader`, `.arrayBuffer(`, `.stream(`, `.text(`, `innerHTML`, `outerHTML`, `insertAdjacentHTML(`, and `document.write(`. Do not write a new unit that only restates those bans. `Worker(` does not match `layoutWorklet`, `paintWorklet`, or `animationWorklet`. `\bfetch\s*\(` does not match `fetchLater(`.

## Next, already confirmed absent

`history.forward`, `releasePointerCapture`, `elementFromPoint`, `location.reload`, `element.getHTML`, `Sanitizer`. Re-scan before writing.

## Guardrails

- NEVER merge to `main`. Never put PocketCode on the public profile.
- Leave PR #2/#3/#4 untouched. Do not touch RevDev or LingoMingle.
- Do not edit checker, tests, preview, or SECURITY unless a later authorized unit says so.
- Do not implement M-proposals without owner approval.
- Label VERIFIED / INFERRED / UNKNOWN / NOT RUN. Fetch HEAD first.
