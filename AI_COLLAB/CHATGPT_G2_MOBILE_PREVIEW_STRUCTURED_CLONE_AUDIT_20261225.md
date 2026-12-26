# Unit 482 — structuredClone boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `structuredClone`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a structured clone.

`structuredClone(value)` deep-copies a value with the same algorithm `postMessage` uses. U460 covered `postMessage`. This function copies without sending. It can clone arrays, maps, and some objects. It does not clone functions. The preview does not copy the draft that way.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`structuredClone` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `structuredClone` pattern.
2. The test module has no structuredClone fixture. Not a test run.
3. The preview does not clone a value with `structuredClone`.
4. `SECURITY.md` does not define a structured-clone policy.

**VERIFIED:** no `structuredClone` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `structuredClone(draft)` call is not covered by U460. No claim covers `JSON.parse`, which was not this function, or indirect paths.

## Boundary and threat considerations

The relevant surface is `structuredClone`. A clone can keep a private copy of the draft after the textarea changes, including objects that JSON would drop or reject. The copy stays in the page unless something else sends it. This preview reads the textarea when it renders. A structured clone is not permission to keep a hidden copy of the draft.

`structuredClone` stays outside Slice 1. A future proposal must separately name what may be cloned. Do not treat U460 as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M482-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `structuredClone`.
- Add an inert fixture that calls `structuredClone` and does not call `postMessage`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `JSON.parse` unless that unit is added, and do not cover indirect paths.

M482-01 does not authorize checker or test edits, cloning, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `structuredClone` absence.
- **INFERRED:** no structuredClone-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clone, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M482-01 remains owner-gated.

**Unit 482 result:** a distinct `structuredClone` boundary is documented. Do not implement M482-01 without owner approval.
