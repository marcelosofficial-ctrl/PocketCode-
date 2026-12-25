# Unit 334 — navigator.language boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `d3cebb9ffdcaf8ea54aee33ddd4c86775a525a0a`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use language queries. `navigator.language` (or `.languages`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize language reads.

`navigator.language` lets script read the preferred language. That can expose user preferences after static checks have passed. It is distinct from ordinary HTML lang attributes and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.language` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `language` or `languages` pattern for navigator. The checker bans certain APIs. Those checks read the file text. They do not watch language queries made later.
2. The test module has no language fixture. Not a test run.
3. The preview script does not access `navigator.language` or `.languages`.
4. `SECURITY.md` does not define a language-query policy.

**VERIFIED:** no `navigator.language` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.language` or `.languages` read in inline script is not covered by a language prohibition. Existing HTML attributes do not cover this. No claim covers other locale paths.

## Boundary and threat considerations

The relevant surface is `navigator.language` / `languages`. A script can read preferred languages. The preview's safety argument depends on no unexpected preference queries beyond the current page session.

Language queries stay outside Slice 1. A future proposal must separately name which language reads may be used and how the no-telemetry boundary remains in force. Do not treat HTML lang as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M334-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.language` or `languages`.
- Add an inert fixture that checks for `navigator.language` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other locale APIs or indirect paths.

M334-01 does not authorize checker or test edits, language queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.language` absence.
- **INFERRED:** no language-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, language, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M334-01 remains owner-gated.

**Unit 334 result:** a distinct `navigator.language` boundary is documented. Do not implement M334-01 without owner approval.
