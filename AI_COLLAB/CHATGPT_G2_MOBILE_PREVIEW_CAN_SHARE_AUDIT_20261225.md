# Unit 617 — navigator.canShare boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `navigator.canShare`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a share-capability check.

`navigator.canShare(data)` asks whether `navigator.share` would accept that payload. A share file already exists and is not this method. The checker forbids `\bfetch\s*\(`. That pattern does not spell `canShare`. The preview does not call either share method in this scan.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`canShare` was re-scanned across those bytes on 2026-12-26. The checker contains a `fetch(` pattern. Do not create another share file.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `canShare` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no canShare fixture. Not a test run.
3. The preview does not call `navigator.canShare`.
4. `SECURITY.md` does not define a canShare policy.

**VERIFIED:** no `canShare` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.canShare` call is not covered by the `fetch(` ban or by an existing share audit that does not spell this name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `canShare`. The check can decide whether to hand the draft to the operating system's share sheet. The check itself does not send the draft. This preview does not share. A capability check is not permission to prepare a share.

`navigator.canShare` stays outside Slice 1. A future proposal must keep it separate from `navigator.share`. Do not treat the `fetch(` ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M617-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `canShare`.
- Add an inert fixture that calls `navigator.canShare` and does not call `navigator.share` or `fetch(`.
- Keep the existing fetch ban.
- State that lexical checks do not cover indirect paths.

M617-01 does not authorize checker or test edits, sharing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `canShare` absence; `fetch(` ban exists.
- **INFERRED:** no canShare-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, share, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M617-01 remains owner-gated.

**Unit 617 result:** a distinct `navigator.canShare` boundary is documented. Do not implement M617-01 without owner approval.
