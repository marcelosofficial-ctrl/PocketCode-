# Unit 252 — Document Picture-in-Picture boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Document Picture-in-Picture. The checker has no `documentPictureInPicture` pattern, the tests have no document-PiP fixture, and `SECURITY.md` has no always-on-top document-window policy. The checker scans inline script text only.

Document Picture-in-Picture opens an always-on-top window that can hold arbitrary HTML, not only a video element. That is distinct from U234, which covered the video `requestPictureInPicture` element API. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `documentPictureInPicture` or `DocumentPictureInPicture` pattern.
2. The test module has no inspected document-PiP identifier and no fixture for `requestWindow`, copying nodes into the new window, or the `enter` event. Not a test run.
3. The preview does not open an always-on-top document window. It has no video element requesting element PiP either.
4. `SECURITY.md` does not define a document Picture-in-Picture, always-on-top, or cross-window DOM policy.

**VERIFIED:** no document-PiP-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `documentPictureInPicture.requestWindow` call in inline script is not covered by a document-PiP-specific prohibition. U234 does not supply that coverage. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `window.documentPictureInPicture.requestWindow(options)` and the returned window's document. The opener can move or clone DOM, including form contents, into a window that stays above other applications. That can expose draft source or selected-file names outside the original tab. A browser gesture is not an application decision about which nodes may move, whether the window may outlive the task, or whether its contents are still covered by the page's retention rules.

This intake preview does not need an always-on-top document window. It stays outside Slice 1. A future proposal must separately name window size, which DOM may be copied, close behavior, and whether draft text may appear there. Do not treat the video Picture-in-Picture audit as this boundary.

Upstream specification and browser support were **NOT RESEARCHED**.

## M252-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `documentPictureInPicture`.
- Add an inert fixture for `requestWindow` and for adopting a node into the new document.
- Keep a positive control that the single-page layout remains allowed.
- State that lexical checks do not cover indirect paths.

M252-01 does not authorize checker or test edits, a PiP window, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no document-PiP-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, PiP window, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M252-01 remains owner-gated.

**Unit 252 result:** a distinct Document Picture-in-Picture boundary is documented. Do not implement M252-01 without owner approval.
