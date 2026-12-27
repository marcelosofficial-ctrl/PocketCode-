# Unit 806 — document.readyState boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.readyState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.readyState access.

`document.readyState` returns the loading state of the document. It is distinct from U805 `document.lastModified`. The preview does not read the ready state.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.readyState` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `readyState` pattern.
2. The test module has no document.readyState fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `readyState` use.
4. `SECURITY.md` does not define a document.readyState policy.

**VERIFIED:** no `document.readyState` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.readyState` read is not covered by U805 or by existing bans. No claim covers `document.hidden` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.readyState`. Script can read the document loading state, which can contribute to timing or readiness observations. This preview does not read the ready state. Reading the ready state is not permission to observe loading progress or adapt behavior.

`document.readyState` stays outside Slice 1. A future proposal must separately name `document.hidden`. Do not treat U805 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M806-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `readyState`.
- Add an inert fixture that reads `document.readyState` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `lastModified` or `hidden` unless those names are added, and do not cover indirect paths.

M806-01 does not authorize checker or test edits, document.readyState access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `readyState` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.readyState-specific direct guard. `document.hidden` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.readyState, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M806-01 remains owner-gated.

**Unit 806 result:** a distinct `document.readyState` boundary is documented. Do not implement M806-01 without owner approval.
