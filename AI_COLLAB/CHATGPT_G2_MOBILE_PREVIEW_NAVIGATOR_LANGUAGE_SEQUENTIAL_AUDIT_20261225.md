# Unit 527 — navigator.language boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `navigator.language`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize language queries.

`navigator.language` returns the preferred language of the user. It is part of the Navigator API. Distinct from ordinary locale handling. The checker's bans do not name this property. The preview does not query navigator.language. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.language` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.language` pattern.
2. The test module has no navigator.language fixture. Not a test run.
3. The preview does not query navigator.language. The draft stays in the textarea.
4. `SECURITY.md` does not define a navigator.language policy.

**VERIFIED:** no navigator.language guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.language` access in inline script is not covered by existing bans. No claim covers navigator.languages.

## Boundary and threat considerations

The relevant surface is querying the preferred language. The preview is a static intake page with no need for language detection. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. navigator.language can fingerprint locale the intake design does not require.

navigator.language stays outside Slice 1. A future proposal must separately name why language detection would be required. Do not treat ordinary locale handling as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M527-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.language`.
- Add an inert fixture that accesses `navigator.language` and does not use navigator.languages.
- Keep a positive control that ordinary textContent updates remain allowed.
- State that lexical checks do not cover navigator.languages unless that unit is added.

M527-01 does not authorize checker or test edits, navigator.language, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.language` absence.
- **INFERRED:** no navigator.language-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M527-01 remains owner-gated.

**Unit 527 result:** a distinct `navigator.language` boundary is documented. Do not implement M527-01 without owner approval.
