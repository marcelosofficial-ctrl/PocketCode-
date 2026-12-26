# Unit 467 — getCoalescedEvents boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getCoalescedEvents`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize coalesced pointer events.

`event.getCoalescedEvents()` returns an array of coalesced pointer events. It is part of the Pointer Events API. Distinct from ordinary pointerdown used for arbitration. The checker's bans do not name this method. The preview does not read coalesced events.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getCoalescedEvents` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getCoalescedEvents` pattern.
2. The test module has no getCoalescedEvents fixture. Not a test run.
3. The preview does not read coalesced events. It uses ordinary pointerdown for arbitration.
4. `SECURITY.md` does not define a getCoalescedEvents policy.

**VERIFIED:** no getCoalescedEvents guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `event.getCoalescedEvents()` call in inline script is not covered by existing bans. No claim covers ordinary pointer events.

## Boundary and threat considerations

The relevant surface is reading coalesced pointer events. The preview is a static intake page with no need for high-frequency pointer samples. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Coalesced events can reveal finer pointer movement the intake design does not require.

getCoalescedEvents stays outside Slice 1. A future proposal must separately name why coalesced events would be required. Do not treat ordinary pointerdown as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M467-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getCoalescedEvents`.
- Add an inert fixture that calls `getCoalescedEvents` and does not use ordinary pointerdown.
- Keep a positive control that ordinary pointerdown arbitration remains allowed.
- State that lexical checks do not cover ordinary pointer events unless that unit is added.

M467-01 does not authorize checker or test edits, coalesced events, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getCoalescedEvents` absence.
- **INFERRED:** no getCoalescedEvents-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M467-01 remains owner-gated.

**Unit 467 result:** a distinct `getCoalescedEvents` boundary is documented. Do not implement M467-01 without owner approval.
