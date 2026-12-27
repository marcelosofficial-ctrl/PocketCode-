# Unit 805 — document.lastModified boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.lastModified`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.lastModified access.

`document.lastModified` returns the date and time the document was last modified. It is distinct from U804 `document.URL`. The preview does not read the last modified time.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.lastModified` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `lastModified` pattern.
2. The test module has no document.lastModified fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `lastModified` use.
4. `SECURITY.md` does not define a document.lastModified policy.

**VERIFIED:** no `document.lastModified` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.lastModified` read is not covered by U804 or by existing bans. No claim covers `document.readyState` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.lastModified`. Script can read the document modification time, which can contribute to metadata observations. This preview does not read the last modified time. Reading the last modified time is not permission to observe document metadata or adapt behavior.

`document.lastModified` stays outside Slice 1. A future proposal must separately name `document.readyState`. Do not treat U804 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M805-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `lastModified`.
- Add an inert fixture that reads `document.lastModified` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `URL` or `readyState` unless those names are added, and do not cover indirect paths.

M805-01 does not authorize checker or test edits, document.lastModified access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `lastModified` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.lastModified-specific direct guard. `document.readyState` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.lastModified, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M805-01 remains owner-gated.

**Unit 805 result:** a distinct `document.lastModified` boundary is documented. Do not implement M805-01 without owner approval.
