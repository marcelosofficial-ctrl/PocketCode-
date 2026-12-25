# Unit 249 — Presentation API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned mobile intake preview does not use the Presentation API. The static checker has no `PresentationRequest` or `PresentationConnection` pattern, the focused tests have no presentation fixture, and `SECURITY.md` has no second-screen or cast policy. The checker is a finite inline-script scan, not a display or cast monitor.

The Presentation API is a distinct user-gesture-gated second-screen boundary. It can open a URL on another display and exchange messages with that presentation. That is separate from U233 Fullscreen, U234 video Picture-in-Picture, U236 WebRTC, and U248 Window Management. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

Fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Git blob SHAs recomputed from those bytes. Later documentation commits did not change these four blobs.

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e251ea25f1f2fb769f3d7a` | planning requirements |

Correction: the SECURITY blob is `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. The row above is the pin; do not use any mistyped variant.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains network, storage, worker, dynamic-code, clipboard-read, and markup-injection patterns. It contains no `PresentationRequest`, `PresentationConnection`, `PresentationAvailability`, or `presentation.receiver` pattern.
2. The test module has 252 statically counted `test_*` methods and no occurrence of those identifiers. No fixture covers starting a presentation, availability, connection messages, or termination. This is a source inventory, not a test run.
3. The preview is one page. It does not request a presentation display or open a controlling connection.
4. `SECURITY.md` requires isolation, quotas, network restriction, credential separation, retention, and redaction before public execution. It does not define a cast, second-screen, or presentation-message policy.

**VERIFIED:** no presentation-specific guard, fixture, preview use, or SECURITY policy was found in the pinned files.

**INFERRED:** a future direct `new PresentationRequest` in inline script is not covered by a presentation-specific prohibition. Other checker predicates may still reject some mutations, including remote URLs if they trip unrelated rules. No claim covers aliases, reflection, imports, or runtime paths.

## Boundary and threat considerations

The relevant surface includes `PresentationRequest`, `start()`, `reconnect()`, `getAvailability()`, `PresentationConnection` (`send`, `close`, message and state events), and `navigator.presentation.receiver` on a receiving page. A presentation can load a URL on another screen and carry messages between controller and receiver. That is a cross-display content and messaging capability, not an intake feature. A browser display picker is not an application decision about which URL may be shown, what messages may be exchanged, or whether session state may leave the originating page.

This phone-first preview does not need a second screen. It stays outside Slice 1. A future proposal must separately name the presentation URL origin, message schema, termination, and whether any payload may be stored or transmitted. Do not treat fullscreen or video Picture-in-Picture as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M249-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `PresentationRequest` and `PresentationConnection`.
- Add inert fixtures for `start`, `reconnect`, availability, `send`, and `navigator.presentation`.
- Keep a positive control that the existing single-page layout remains allowed.
- State that lexical checks do not cover indirect paths.

M249-01 does not authorize checker or test edits, display prompts, cast sessions, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no presentation-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, presentation session, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M249-01 remains owner-gated.

**Unit 249 result:** a distinct Presentation / second-screen boundary is documented. Do not implement M249-01 without owner approval.
