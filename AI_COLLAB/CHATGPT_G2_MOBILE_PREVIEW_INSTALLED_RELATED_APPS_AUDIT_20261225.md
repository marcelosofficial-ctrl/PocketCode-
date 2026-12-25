# Unit 256 — getInstalledRelatedApps boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `navigator.getInstalledRelatedApps`. The checker has no related-apps pattern, the tests have no related-apps fixture, and `SECURITY.md` has no installed-app inventory policy. The checker scans inline script text only.

`getInstalledRelatedApps` is a distinct local-install inventory boundary. It can report whether related web or platform apps declared by the site are installed on the device. That is separate from U250 Badging and from any install-prompt UI. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getInstalledRelatedApps` pattern.
2. The test module has no inspected related-apps identifier and no fixture for an installed-app list, platform identifiers, or an empty result. Not a test run.
3. The preview does not query installed apps and does not branch its UI on whether a native or related app is present.
4. `SECURITY.md` does not define an installed-app inventory or related-app policy.

**VERIFIED:** no related-apps-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `navigator.getInstalledRelatedApps()` call in inline script is not covered by a related-apps-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.getInstalledRelatedApps()`, which returns identifiers, platforms, and URLs for apps the site declared as related and that are installed. That is a device-software inventory signal. It can reveal that a native app or another origin's app is present. A browser allowlist of declared relations is not an application decision to collect install state, to store it, or to put it in a task or report.

This intake preview does not need to know which related apps are installed. It stays outside Slice 1. A future proposal must separately name which relations may be queried and whether any result may leave the page. Do not treat an install button or a badge as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M256-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getInstalledRelatedApps`.
- Add an inert fixture for a call that reads `platform`, `url`, and `id` from the result.
- Keep a positive control that the existing page, which has no install query, remains allowed.
- State that lexical checks do not cover indirect paths.

M256-01 does not authorize checker or test edits, install queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no related-apps-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, related-app query, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M256-01 remains owner-gated.

**Unit 256 result:** a distinct installed-related-apps inventory boundary is documented. Do not implement M256-01 without owner approval.
