# Unit 290 — speculationrules boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not inject speculation rules. `<script type="speculationrules">` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize prefetch or prerender rules.

A speculation-rules script lets the browser prefetch or prerender URLs listed in JSON. That can open network activity after static checks have passed. It is distinct from the existing bans on `fetch`, external `<script src>`, and `<link>`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `speculationrules` was re-scanned on 2026-12-25 and remains absent. The existing external-script and link bans do not cover this type.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `speculationrules` pattern. The checker bans external scripts and certain network APIs. Those checks read the file text. They do not watch speculation-rules blocks added later.
2. The test module has no speculationrules fixture. Not a test run.
3. The preview has no `<script type="speculationrules">` element.
4. `SECURITY.md` does not define a speculation-rules policy.

**VERIFIED:** no `speculationrules` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future speculation-rules script in the page is not covered by a speculation-rules prohibition. The existing external-asset bans can still fail if those patterns appear in the source text. No claim covers ordinary prefetch links or indirect paths.

## Boundary and threat considerations

The relevant surface is a `<script type="speculationrules">` block containing prefetch or prerender rules. A script can cause the browser to request URLs that the static network bans do not name. The preview's safety argument depends on no network activity beyond the current page load.

Speculation rules stay outside Slice 1. A future proposal must separately name which rules are allowed and how the no-network boundary remains in force. Do not treat the `fetch` ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M290-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `speculationrules`.
- Add an inert fixture that contains a speculation-rules script without listing real URLs.
- Keep a positive control that the existing external-asset bans remain in force.
- State that lexical checks do not cover ordinary `<link rel="prefetch">` or indirect paths.

M290-01 does not authorize checker or test edits, speculation rules, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `speculationrules` absence.
- **INFERRED:** no speculation-rules-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, prefetch, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M290-01 remains owner-gated.

**Unit 290 result:** a distinct `speculationrules` boundary is documented. Do not implement M290-01 without owner approval.
