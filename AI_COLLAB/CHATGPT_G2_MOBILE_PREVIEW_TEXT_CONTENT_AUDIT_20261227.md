# Unit 890 — textContent boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `textContent`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize textContent access.

`textContent` gets or sets the text content of a node. It is distinct from `innerHTML` (which is banned). The preview does not access textContent.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`textContent` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `textContent` pattern.
2. The test module has no textContent fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `textContent` use.
4. `SECURITY.md` does not define a textContent policy.

**VERIFIED:** no `textContent` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `textContent` access is not covered by the `innerHTML` ban or by existing bans. No claim covers other content properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `textContent`. Script can read or set text content. This preview does not access textContent. Accessing textContent is not permission to read or modify content.

`textContent` stays outside Slice 1. A future proposal must separately name related content properties. Do not treat innerHTML access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M890-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `textContent`.
- Add an inert fixture that reads `textContent` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other content APIs or related properties unless those names are added, and do not cover indirect paths.

M890-01 does not authorize checker or test edits, textContent access, content access, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `textContent` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no textContent-specific direct guard. Related content properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, textContent, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M890-01 remains owner-gated.

**Unit 890 result:** a distinct `textContent` boundary is documented. Do not implement M890-01 without owner approval.
