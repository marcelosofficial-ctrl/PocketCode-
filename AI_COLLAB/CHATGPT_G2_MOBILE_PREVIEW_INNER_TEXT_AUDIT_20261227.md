# Unit 894 — innerText boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `innerText`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize innerText access.

`innerText` gets or sets the rendered text content of an element. It is distinct from U890 `textContent` and the `innerHTML` ban. The preview does not access innerText.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`innerText` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `innerText` pattern.
2. The test module has no innerText fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `innerText` use.
4. `SECURITY.md` does not define an innerText policy.

**VERIFIED:** no `innerText` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `innerText` access is not covered by U890 or by the `innerHTML` ban. No claim covers other content properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `innerText`. Script can read or set rendered text. This preview does not access innerText. Accessing innerText is not permission to read or modify content.

`innerText` stays outside Slice 1. A future proposal must separately name related content properties. Do not treat textContent or innerHTML access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M894-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `innerText`.
- Add an inert fixture that reads `innerText` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other content APIs or related properties unless those names are added, and do not cover indirect paths.

M894-01 does not authorize checker or test edits, innerText access, content access, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `innerText` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no innerText-specific direct guard. Related content properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, innerText, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M894-01 remains owner-gated.

**Unit 894 result:** a distinct `innerText` boundary is documented. Do not implement M894-01 without owner approval.
