# Unit 594 — document.wasDiscarded boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `document.wasDiscarded`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a discarded-document read.

`document.wasDiscarded` is `true` when the browser threw the page away while it was in the background and then loaded it again. The draft in memory would be gone. The preview does not read the flag.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.wasDiscarded` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wasDiscarded` pattern.
2. The test module has no wasDiscarded fixture. Not a test run.
3. The preview does not read `document.wasDiscarded`.
4. `SECURITY.md` does not define a discarded-document policy.

**VERIFIED:** no `wasDiscarded` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `document.wasDiscarded` read is not covered by a `pageshow` listener that was not this property. No claim covers `persisted` on a pageshow event as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `wasDiscarded`. Script can learn that the browser discarded the page and can then reload state or change what it shows. This preview does not ask. A discarded flag is not permission to rebuild or replace the draft after a discard.

`document.wasDiscarded` stays outside Slice 1. A future proposal must separately name `pageshow`. Do not treat a normal load as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M594-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wasDiscarded`.
- Add an inert fixture that reads `document.wasDiscarded` and does not listen for `pageshow`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pageshow` unless that name is added, and do not cover indirect paths.

M594-01 does not authorize checker or test edits, discard handling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wasDiscarded` absence.
- **INFERRED:** no wasDiscarded-specific direct guard. `pageshow` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, discard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M594-01 remains owner-gated.

**Unit 594 result:** a distinct `document.wasDiscarded` boundary is documented. Do not implement M594-01 without owner approval.
