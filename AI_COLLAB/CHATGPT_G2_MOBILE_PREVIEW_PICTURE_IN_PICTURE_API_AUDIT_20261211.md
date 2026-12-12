# Unit 234 — Picture-in-Picture API presentation and lifecycle audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `a66c2a7d70fb57e7d7b34b4a05b8295e0ecb0ad0`  
**Disposition:** exact-head static source/test inventory plus official API/specification review. No media was loaded or played; no PiP window was opened or closed.

## Scope and separation

This audit covers direct use of the standard Picture-in-Picture API:
- `HTMLVideoElement.requestPictureInPicture()`;
- `Document.exitPictureInPicture()`;
- `Document.pictureInPictureEnabled` and `pictureInPictureElement`;
- video `enterpictureinpicture` / `leavepictureinpicture` events and handler properties;
- the `disablePictureInPicture` video attribute/property and `PictureInPictureWindow.resize` observation.

This is distinct from U224's HTML media-element playback/autoplay audit: that report explicitly excludes Picture-in-Picture. It is also distinct from U223 Web Audio output, U212 capture/device enumeration, and U233 Fullscreen API. PiP moves a video presentation into a separate floating window; it is not the same as making the document fullscreen. This pass excludes Media Session actions that can trigger browser-managed PiP, legacy/vendor-specific presentation APIs, aliases, computed properties, indirect invocation, native controls, and effective deployment/iframe policy.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted test methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four blobs were fetched at the reviewed branch HEAD and match the source pins in U233. The branch tree contains no earlier Picture-in-Picture audit. U224 explicitly lists PiP as out of scope, so this unit fills a documented adjacent boundary rather than duplicating its playback review.

## Verified repository observations

1. The checker defines a finite `FORBIDDEN_SCRIPT` tuple at lines 17–28 and applies it to extracted inline-script text at lines 149–155. It contains no `requestPictureInPicture`, `exitPictureInPicture`, `pictureInPictureElement`, `pictureInPictureEnabled`, `enterpictureinpicture`, `leavepictureinpicture` or `disablePictureInPicture` predicate.
2. The focused test module contains 252 statically counted `test_*` methods. It contains none of the scoped PiP tokens and no PiP-specific source-mutation fixture.
3. The 224-line preview contains no scoped PiP method, property, event or attribute.
4. `SECURITY.md` has no explicit PiP presentation policy.
5. U224 explicitly excluded PiP; U233 audited document fullscreen presentation, not the separate floating video-window lifecycle.

**VERIFIED:** the pinned checker has no dedicated direct PiP guard; tests have no focused fixture; the preview does not use the API; and the security checklist has no explicit PiP policy.

**INFERRED:** direct inline-script PiP operations and state/event observation are outside PiP-specific checker coverage. This does not establish that every mutated source passes all unrelated checker predicates or that a target browser supports or grants PiP.

## Technical and product significance

MDN describes PiP as a floating, always-on-top video window. The video element's `requestPictureInPicture()` and the document's `exitPictureInPicture()` return Promises; a request is not proof that the browser entered PiP. The document's `pictureInPictureEnabled` reports whether the feature is available in the current context, and `pictureInPictureElement` identifies the active element. The video receives enter/leave events, while the floating window can report resize events. Browser support is not universal.

The current specification requires transient user activation for a new programmatic request and integrates a Permissions Policy feature named `picture-in-picture`. User agents may expose their own PiP controls, and the specification recommends that users have a way to close the floating window. These safeguards are not a static checker rule and do not prove the policy or support of PocketCode's deployed preview.

PiP can keep video visible above other applications or sites, which may be useful for legitimate media products but is unnecessary for Slice 1's text/file intake flow. It creates a separate display surface and can persist visually while the user works elsewhere. This audit does not claim PiP captures data, bypasses user controls, or starts playback by itself.

## M234-01 — bounded regression proposal (owner-gated)

If Slice 1 must prohibit programmatic PiP presentation/state observation, consider inert source-only fixtures for:
- direct `video.requestPictureInPicture()` and `document.exitPictureInPicture()`;
- reads of `document.pictureInPictureEnabled` and `pictureInPictureElement`;
- `enterpictureinpicture` / `leavepictureinpicture` listeners and handler properties;
- `disablePictureInPicture` markup/property and PiP-window resize observation, if these are within the desired static policy.

Assert rejection through static source-text analysis only. Keep ordinary video explanatory prose, unrelated UI event listeners, and CSS `:picture-in-picture` styling as positive controls where representable. Do not create a media element, load/play media, open/close a PiP window, inspect live browser state, or run browser/device tests. Keep patterns API-specific; do not ban generic “picture” or “video” text.

**Owner gate:** M234-01 is a proposal only. It does not authorize checker/test edits or runs, media loading/playback, PiP presentation, browser/device validation, deployment/embedding-policy changes, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** branch and starting HEAD; exact checker/test/preview/SECURITY pins; no scoped PiP guard, focused fixture, preview use or explicit SECURITY policy; 252 static test-method count; U224's explicit PiP exclusion; no prior PiP audit in the branch tree.
- **INFERRED:** direct scoped PiP API use is outside explicit checker coverage.
- **UNKNOWN:** target-browser support, effective Permissions Policy/iframe configuration, browser-managed PiP behavior, and future product need.
- **NOT RUN:** checker, Python tests, CI, browser, media load/playback, PiP request/exit, physical device, runtime, provider or host validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, deployment, runtime, provider, storage, transport, origin or host edits; no spend, account, workload or external submission.
- **OWNER GATE:** M234-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 234 result:** PiP request/exit/state/event observation is absent from the intake preview and lacks a dedicated checker/test guard. Next: Unit 235 — refresh live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [Picture-in-Picture API](https://developer.mozilla.org/en-US/docs/Web/API/Picture-in-Picture_API) — methods, properties, events, browser support and policy.
- MDN, [HTMLVideoElement.requestPictureInPicture()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestPictureInPicture) — asynchronous request, transient activation and rejection conditions.
- MDN, [Document.exitPictureInPicture()](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitPictureInPicture) — exit lifecycle and Promise.
- W3C, [Picture-in-Picture specification](https://www.w3.org/TR/picture-in-picture/) — API, Permissions Policy and user-agent safeguards.
