# Unit 250 — Badging API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Badging API. The checker has no `setAppBadge` or `clearAppBadge` pattern, the tests have no badge fixture, and `SECURITY.md` has no app-badge or attention-indicator policy. The checker scans inline script text only.

Badging is a distinct installed-app attention boundary. It can set or clear a numeric or flag badge on the app icon. That is separate from U214 Notifications and U231 Push. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setAppBadge`, `clearAppBadge`, or `AppBadge` pattern.
2. The test module has no inspected badge identifier and no fixture for setting a count, setting a flag badge, clearing, or rejection. Not a test run.
3. The preview does not set an application badge. Its status text stays inside the page.
4. `SECURITY.md` does not define an app-badge, icon-attention, or unread-count policy.

**VERIFIED:** no badging-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `navigator.setAppBadge` call in inline script is not covered by a badge-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.setAppBadge(contents)` and `navigator.clearAppBadge()`. A badge is an out-of-page attention signal on an installed app icon. A number can imply unread work, failures, or private counts. Setting it does not require the notification permission in every browser, so a notification audit does not cover it. A browser implementation is not an application decision about what count may be shown, how long it persists, or whether it reveals task state outside the page.

This intake preview is not an installed app workflow and does not need an icon badge. It stays outside Slice 1. A future proposal must separately name the badge meaning, numeric bounds, clear conditions, and whether the badge may reflect private draft state.

Upstream specification and browser support were **NOT RESEARCHED**.

## M250-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setAppBadge` and `clearAppBadge`.
- Add inert fixtures for a numeric badge, an empty flag badge, and a clear.
- Keep a positive control that the in-page polite status region remains allowed.
- State that lexical checks do not cover indirect paths.

M250-01 does not authorize checker or test edits, badges, install prompts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no badging-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, badge, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M250-01 remains owner-gated.

**Unit 250 result:** a distinct Badging API boundary is documented. Do not implement M250-01 without owner approval.
