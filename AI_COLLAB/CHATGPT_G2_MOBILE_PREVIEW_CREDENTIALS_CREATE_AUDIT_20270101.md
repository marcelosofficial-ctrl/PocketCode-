# Unit 1104 — credentials.create boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use credentials.create. `create` is absent from the checker, tests, preview, and `SECURITY.md` in a credentials context. This audit does not authorize credential creation.

`navigator.credentials.create` lets script register a new credential. That can create a passkey or password credential after static checks have passed. It is distinct from ordinary form submission.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `create` was re-scanned on 2027-01-01 and remains absent in a credentials context.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no credentials `create` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch credential-create calls made later.
2. The test module has no credentials.create fixture. Not a test run.
3. The preview script does not call `navigator.credentials.create`.
4. `SECURITY.md` does not define a credentials.create policy.

**VERIFIED:** no credentials.create guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.credentials.create(...)` call in inline script is not covered by a credentials.create prohibition. The existing bans can still fail if those names appear. No claim covers ordinary form submission.

## Boundary and threat considerations

The relevant surface is `credentials.create`. A script can register a new credential. The preview's safety argument depends on no credential creation beyond the current page.

credentials.create stays outside Slice 1. A future proposal must separately name which create operations may be used and how the no-create boundary remains in force. Do not treat ordinary form submission as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1104-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for credentials `create`.
- Add an inert fixture that checks for `credentials.create` without calling it.
- Keep a positive control that the existing form submission remains allowed.
- State that lexical checks do not cover ordinary form submission.

M1104-01 does not authorize checker or test edits, credentials.create, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; credentials.create absence.
- **INFERRED:** no credentials.create-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, credentials.create, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1104-01 remains owner-gated.

**Unit 1104 result:** a distinct credentials.create boundary is documented. Do not implement M1104-01 without owner approval.
