# Unit 372 — navigator.plugins boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9ad4e583927fce0df0b52ef8274a3f09bd470fa3`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the plugins collection. `navigator.plugins` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize plugins access.

`navigator.plugins` lets script enumerate installed plugins. That can expose environment details after static checks have passed. It is distinct from other environment strings and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `plugins` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `plugins` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch plugins queries made later.
2. The test module has no plugins fixture. Not a test run.
3. The preview script does not access `navigator.plugins`.
4. `SECURITY.md` does not define a plugins policy.

**VERIFIED:** no `navigator.plugins` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.plugins` access in inline script is not covered by a plugins prohibition. Prior environment audits do not cover this. No claim covers other plugin paths.

## Boundary and threat considerations

The relevant surface is `navigator.plugins`. A script can enumerate plugins. The preview's safety argument depends on no unexpected plugin queries beyond the current page session.

Plugins stays outside Slice 1. A future proposal must separately name which plugins operations may be used and how the no-telemetry boundary remains in force. Do not treat other environment properties as this one.

Upstream specification and browser support were **NOT RESEARCHED**.

## M372-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `plugins`.
- Add an inert fixture that checks for `navigator.plugins` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other environment APIs or indirect paths.

M372-01 does not authorize checker or test edits, plugins access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `plugins` absence.
- **INFERRED:** no plugins-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, plugins, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M372-01 remains owner-gated.

**Unit 372 result:** a distinct `navigator.plugins` boundary is documented. Do not implement M372-01 without owner approval.
