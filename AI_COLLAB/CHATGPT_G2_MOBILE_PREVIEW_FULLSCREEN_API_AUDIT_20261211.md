# Unit 233 — Fullscreen API display-control and state audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `036bab772d8919ae7084d6d2730fc454a00bf051`  
**Disposition:** exact-head static checker/test/preview/security inventory plus current MDN and WHATWG Fullscreen Standard review. No fullscreen request, browser interaction, device test or external action.

## Scope and separation

This audit covers direct use of the Fullscreen API from inline JavaScript in the current static intake preview:

- `Element.requestFullscreen()` and its `navigationUI` option;
- `Document.exitFullscreen()`;
- `Document.fullscreenElement`, `ShadowRoot.fullscreenElement` and `Document.fullscreenEnabled` state/capability reads;
- legacy `Document.fullscreen` reads where encountered;
- `fullscreenchange` and `fullscreenerror` listeners, plus `onfullscreenchange` / `onfullscreenerror` handler properties.

This is distinct from U232's Screen Orientation API display lock/state/change surface. Fullscreen can be a precondition/context in which some orientation locks are commonly available, but it does not itself lock screen orientation. It is also distinct from U226's print lifecycle and U224's media-element playback; media elements can be fullscreened, but playback is not this API.

Boundaries: this is a direct inline-script source audit, not a complete Fullscreen security review. CSS `:fullscreen` / `::backdrop`, iframe `allowfullscreen` and `allow` markup, Permissions-Policy response headers, HTML event-handler content attributes, aliases/computed/indirect invocation, keyboard locking, Pointer Lock, multi-screen targeting, browser chrome behavior, and deployed embedding policy are outside this unit. U199/U190/U200 and their adjacent markup surfaces remain separate work.

## Exact source pins and branch reconciliation

The active branch resolved to starting HEAD `036bab772d8919ae7084d6d2730fc454a00bf051`. Its latest five commits were:

1. `036bab772d8919ae7084d6d2730fc454a00bf051` — pin U232 audit commit in CHECKPOINT.
2. `12aa7bcdb05fbc2bce396346464423bdd1f83068` — align U232 queue ranges in NEXT_TASK.
3. `252dde9d470a9233925368593e93db400cecb085` — align U232 owner-gate range in START_HERE.
4. `379f60e96b0b78084ac92f709d28a267b7473d1a` — record U232 Screen Orientation audit and continuity.
5. `005eaf639d7fac51d44b985bec560dc04b71605c` — record U231 checkpoint.

The three commits after U232's audit commit are continuity-only edits to START_HERE, NEXT_TASK and CHECKPOINT. The application/checker source blobs were fetched from the reviewed branch and match the recorded pins:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; finite `FORBIDDEN_SCRIPT` tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

## Verified repository observations

1. The checker defines a finite `FORBIDDEN_SCRIPT` tuple at lines 17–27 and applies it to extracted inline-script text. The tuple contains no `requestFullscreen`, `exitFullscreen`, `fullscreenElement`, `fullscreenEnabled`, `fullscreenchange`, `fullscreenerror` or Fullscreen-specific predicate.
2. The focused test module has 252 statically counted test methods and no Fullscreen API token or Fullscreen-specific source-mutation fixture.
3. The 224-line preview contains no Fullscreen API reference or Fullscreen-specific markup/style. Its current interaction model remains task intake, metadata-only file inventory and an intentionally disabled Run control.
4. `SECURITY.md` has general execution containment, resource, network, access and reporting requirements, but no explicit Fullscreen API/display-mode policy.
5. U232's Screen Orientation audit is separate: its scope concerns `screen.orientation` lock/unlock and state/events, not Fullscreen element presentation or document fullscreen state.

**VERIFIED:** the pinned checker has no dedicated direct Fullscreen guard; the focused tests have no Fullscreen fixture; the current preview has no Fullscreen API use; and SECURITY.md has no explicit Fullscreen policy.

**INFERRED:** direct inline-script calls such as `element.requestFullscreen()` / `document.exitFullscreen()`, reads of `document.fullscreenElement` / `fullscreenEnabled`, and direct event subscriptions/handler-property assignments are outside Fullscreen-specific checker coverage. This is a bounded source-grammar inference; it does not prove every spelling passes every unrelated checker assertion or that a browser would grant a request.

## Technical and product significance

The WHATWG Fullscreen Standard defines `requestFullscreen()`, `exitFullscreen()`, fullscreen state and change/error handlers. MDN describes the request as asynchronous and Promise-based; it can reject when the document is not fully active, the element is unsuitable, or the `fullscreen` feature is not allowed. The `fullscreenElement` property identifies the topmost active fullscreen element; `fullscreenEnabled` reports whether the document can currently engage the feature. A `fullscreenchange` event signals entry or exit, while `fullscreenerror` reports a failed transition.

Entering fullscreen requires transient user activation. The feature is controlled by the `fullscreen` Permissions Policy, whose default allowlist is `self`; third-party framed content needs explicit policy delegation. These controls matter, but do not establish that a request is impossible in every embedding context or that a permission prompt is always shown. The API's support is not universal.

Fullscreen can hide browser navigation/interface and therefore creates a user-deception and spoofing risk if an application imitates browser or operating-system UI. The WHATWG standard calls for user agents to make fullscreen status apparent (for example, an overlay) and provide an advertised exit mechanism that always works. This is a user-agent safeguard, not evidence of the actual overlay/exit behavior in any target browser or wrapper. Fullscreen may also change mobile viewport behavior and available browser controls. Slice 1 has no product need for this capability.

The `keyboardLock` request option is adjacent but deliberately excluded: it changes handling of keys normally handled by the browser or OS and has its own safeguards. It must not be silently treated as ordinary fullscreen presentation. CSS `:fullscreen` is a styling selector, not a request to enter fullscreen. The Permissions API's `fullscreen` descriptor is a separate query surface already adjacent to U230, not a substitute for auditing the Fullscreen API itself.

## M233-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to prohibit programmatic fullscreen entry and state inspection, consider inert source-only mutation fixtures for:

- `element.requestFullscreen()` (including a narrowly scoped `navigationUI` options shape);
- `document.exitFullscreen()`;
- reads of `document.fullscreenElement`, `document.fullscreenEnabled` and, if policy requires legacy coverage, `document.fullscreen`;
- `fullscreenchange` / `fullscreenerror` listeners and `onfullscreenchange` / `onfullscreenerror` assignments;
- positive controls for ordinary explanatory text, CSS `:fullscreen` styling and unrelated local event listeners.

Fixtures must remain strings passed to the static checker. Do not request fullscreen, alter browser chrome, invoke keyboard lock, change display/orientation, or run browser/device tests. Keep predicates narrow; do not globally ban the word `fullscreen`, generic `request` methods, or harmless CSS/layout. Preserve existing checker behavior and the separate U199/U200 declarative markup boundaries.

**Owner gate:** M233-01 is a proposal only. This audit does not authorize checker/test edits or runs, browser/device activity, fullscreen entry/exit, keyboard lock, Permissions-Policy changes, deployment/embedding changes, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** active branch and latest-five snapshot; exact checker/test/preview/SECURITY blob pins; no Fullscreen-specific checker predicate, focused fixture, preview use or explicit security policy; 252 static test-method count.
- **INFERRED:** scoped direct inline-script Fullscreen API use is outside explicit Fullscreen-specific checker coverage.
- **UNKNOWN:** target-browser support, effective user-activation behavior, actual fullscreen UI/exit affordance, embedding Permissions Policy and any future product need.
- **NOT RUN:** checker, Python tests, CI, browser, fullscreen request/exit, keyboard lock, Permissions API query, device, runtime, provider or host validation. For starting HEAD `036bab772d8919ae7084d6d2730fc454a00bf051`, push workflow runs, pull-request workflow runs and combined commit statuses were empty; this is absence of reported runs/statuses, not a pass.
- **UNCHANGED:** no checker, test, preview, SECURITY, deployment, runtime, provider, storage, transport, origin or host edits; no spend, account, workload or external submission.
- **OWNER GATE:** M233-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 233 result:** direct Fullscreen API presentation/state/event operations have no dedicated checker guard or focused fixture and are unused in the current intake preview. The audit does not imply that the browser will grant fullscreen or that the current app has a fullscreen capability. Next: Unit 234 — refresh the live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [Fullscreen API](https://developer.mozilla.org/en-US/docs/Web/API/Fullscreen_API) — API methods, properties, events, transient activation and Permissions Policy.
- MDN, [Element.requestFullscreen()](https://developer.mozilla.org/en-US/docs/Web/API/Element/requestFullscreen) — request Promise, options, errors, user activation and policy conditions.
- WHATWG, [Fullscreen API Living Standard](https://fullscreen.spec.whatwg.org/) — current API model, policy integration, UI safeguards and security/privacy considerations.
