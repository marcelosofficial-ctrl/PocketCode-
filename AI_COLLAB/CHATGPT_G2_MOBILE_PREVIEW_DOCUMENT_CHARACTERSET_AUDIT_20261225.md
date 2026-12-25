# Unit 350 — document.characterSet boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `e82a02e32b2b7af9e23b925706d639fcc9433c27`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the character set. `document.characterSet` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize character-set reads.

`document.characterSet` lets script query the document encoding. That can influence text handling after static checks have passed. It is distinct from ordinary meta charset and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `characterSet` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `characterSet` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch character-set queries made later.
2. The test module has no characterSet fixture. Not a test run.
3. The preview script does not access `document.characterSet`.
4. `SECURITY.md` does not define a character-set policy.

**VERIFIED:** no `document.characterSet` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.characterSet` read in inline script is not covered by a character-set prohibition. Existing meta charset does not cover this. No claim covers other encoding paths.

## Boundary and threat considerations

The relevant surface is `document.characterSet`. A script can query the encoding. The preview's safety argument depends on no unexpected encoding queries beyond the current page session.

Character set stays outside Slice 1. A future proposal must separately name which character-set reads may be used and how the no-telemetry boundary remains in force. Do not treat meta charset as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M350-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `characterSet`.
- Add an inert fixture that checks for `document.characterSet` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other encoding APIs or indirect paths.

M350-01 does not authorize checker or test edits, character-set queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `characterSet` absence.
- **INFERRED:** no characterSet-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, characterSet, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M350-01 remains owner-gated.

**Unit 350 result:** a distinct `document.characterSet` boundary is documented. Do not implement M350-01 without owner approval.
