# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-27 after U943.

## 2026-12-27 — U936–U943

Live head before this batch was `b29bb6aafa2b2bc2ce447fbd7335367694f7d746` (after U935). This batch did not redo U244–U935. scrollLeft, scrollTop, scrollTo, scrollBy, offsetParent, getClientRects, lookupPrefix, and prefix were confirmed absent and unitized.

Git blob SHAs unchanged: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. The prior re-read of `FORBIDDEN_SCRIPT` still stands.

| Unit | Commit |
|---|---|
| U936 scrollLeft | `91589d92e9a7d1c3ca7fbd4de58ebc66080f3348` |
| U937 scrollTop | `da52094ee519a5ff937ed1ae929d6e93ce3f9cbd` |
| U938 scrollTo | `bfb0072d701913407ebde857f27a6bc454eb5322` |
| U939 scrollBy | `1a78d2eb87b1b3730abe107dc1faf82cb906387c` |
| U940 offsetParent | `1cea72b1b38b6ff7e81fd4d3e3aa0b3ef533d2fb` |
| U941 getClientRects | `b494ca9c4511f641d8e9c05a62a73012f5c13261` |
| U942 lookupPrefix | `5edde936d410e878150ff4eb6a51ee7efc7a7888` |
| U943 prefix | `cfe7d801745ee687a812c3ea840769ae297f10c1` |

Reports live under `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_*_AUDIT_20261227.md`. U936 is not U934/U928. U937 is not U936/U935/U929. U938 is not U936/U937. U939 is not U938. U940 is not U934/U935. U941 is not U861. U942 is not U925. U943 is not U926/U942. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** re-scan for further absent APIs not previously unitized.

Previous U928–U935 checkpoint remains valid for history.
