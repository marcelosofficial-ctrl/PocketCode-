# Unit 1105 — credentials.get boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use credentials.get. `get` is absent from the checker, tests, preview, and `SECURITY.md` in a credentials context. This audit does not authorize credential retrieval.

`navigator.credentials.get` lets script request a stored credential. That can obtain a passkey or password after static checks have passed. It is distinct from ordinary form fields.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `get` was re-scanned on 2027-01-01 and remains absent in a credentials context.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no credentials `get` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch credential-get calls made later.
2. The test module has no credentials.get fixture. Not a test run.
3. The preview script does not call `navigator.credentials.get`.
4. `SECURITY.md` does not define a credentials.get policy.

**VERIFIED:** no credentials.get guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.credentials.get(...)` call in inline script is not covered by a credentials.get prohibition. The existing bans can still fail if those names appear. No claim covers ordinary form fields.

## Boundary and threat considerations

The relevant surface is `credentials.get`. A script can request a stored credential. The preview's safety argument depends on no credential retrieval beyond the current page.

credentials.get stays outside Slice 1. A future proposal must separately name which get operations may be used and how the no-get boundary remains in force. Do not treat ordinary form fields as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1105-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for credentials `get`.
- Add an inert fixture that checks for `credentials.get` without calling it.
- Keep a positive control that the existing form fields remain allowed.
- State that lexical checks do not cover ordinary form fields.

M1105-01 does not authorize checker or test edits, credentials.get, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; credentials.get absence.
- **INFERRED:** no credentials.get-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, credentials.get, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1105-01 remains owner-gated.

**Unit 1105 result:** a distinct credentials.get boundary is documented. Do not implement M1105-01 without owner approval.
