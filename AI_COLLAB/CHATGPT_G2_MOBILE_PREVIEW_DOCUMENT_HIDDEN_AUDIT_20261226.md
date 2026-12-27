# Unit 807 — document.hidden boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.hidden`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.hidden access.

`document.hidden` returns whether the document is hidden. It is distinct from U806 `document.readyState` and U758 `visibilityState`. The preview does not read the hidden state.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.hidden` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hidden` pattern for the document property.
2. The test module has no document.hidden fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `hidden` use.
4. `SECURITY.md` does not define a document.hidden policy.

**VERIFIED:** no `document.hidden` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.hidden` read is not covered by U806, U758, or by existing bans. No claim covers other visibility properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.hidden`. Script can read whether the document is hidden, which can contribute to visibility observations. This preview does not read the hidden state. Reading the hidden state is not permission to observe visibility or adapt behavior.

`document.hidden` stays outside Slice 1. A future proposal must separately name related visibility properties. Do not treat U806, U758, or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M807-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hidden`.
- Add an inert fixture that reads `document.hidden` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `readyState` or `visibilityState` unless those names are added, and do not cover indirect paths.

M807-01 does not authorize checker or test edits, document.hidden access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hidden` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.hidden-specific direct guard. Related visibility properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.hidden, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M807-01 remains owner-gated.

**Unit 807 result:** a distinct `document.hidden` boundary is documented. Do not implement M807-01 without owner approval.
