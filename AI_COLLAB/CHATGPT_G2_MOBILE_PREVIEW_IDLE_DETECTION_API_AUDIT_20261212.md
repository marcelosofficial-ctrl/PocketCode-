# Unit 242 — Idle Detection API audit

Date: 2026-12-12  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed starting HEAD: `e6c7d55ca1d4e55bace3828adc6c25522332cf1a`  
Scope: source-pinned G2 mobile-preview boundary audit; documentation only.

## Executive finding

The audited mobile preview has no direct Idle Detection API use, no Idle Detection-specific forbidden-pattern guard or focused test fixture, and no explicit Idle Detection policy statement in `SECURITY.md`. The existing checker is a finite static scan, not a general browser capability monitor; absence of a dedicated token is a coverage observation, not proof that every alias, computed property, reflective call, indirect invocation, imported helper, or runtime path is detected or absent.

The API is materially different from Page Visibility and page-local input events: it reports a device/system-level user-idle state and screen-lock state. If the preview ever gains a legitimate need for system-wide presence, this boundary deserves an explicit owner decision because it can expose behavioral information beyond the current document. **M242-01 is proposed and owner-gated only.** This audit does not authorize implementation, checker/test edits or runs, permission requests, device observation, telemetry, deployment, or any product-scope change.

## Exact source pins reviewed

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

These are the source pins recorded from the U241→U242 review boundary. The previous inventory searched the checker, focused tests, preview and security policy for `IdleDetector`, `idle-detection`, `userState`, `screenState` and `requestPermission`; none appeared. The project index and U241 Battery Status report contained no Idle Detection audit entry. This makes U242 distinct from U241 Battery Status, U216 motion/orientation sensors, U218 Wake Lock, and U230 Permissions API. It does not establish a universal negative across unreviewed files or dynamic execution.

## API and security boundary

The WICG Idle Detection specification describes an `IdleDetector` that reports two independent dimensions: `userState` (`active` or `idle`) and `screenState` (`locked` or `unlocked`). It can observe system-level presence rather than merely whether this page is visible. The interface is exposed on Window and DedicatedWorker, while the static `requestPermission()` entry point is Window-only. A `start()` call accepts a threshold and optional AbortSignal; the specified minimum threshold is 60,000 ms. A signal can stop observation. The API emits change events rather than requiring a polling loop.

Permission and embedding policy are meaningful controls, not incidental details. The specification requires a secure context. `requestPermission()` requires a fully active document and transient user activation; `start()` can reject with `NotAllowedError` when permission is denied or the document's Permissions Policy blocks the feature. The `idle-detection` Permissions Policy directive has a default allowlist of `self`; cross-origin embedded content therefore does not automatically inherit access, though a top-level document can explicitly delegate it. A policy such as `idle-detection 'none'` can disable the feature.

Privacy implications include behavioral inference from system-wide idle/lock transitions, cross-context correlation, and potential use as a tracking signal. The threshold floor reduces fine-grained activity observation but does not eliminate the sensitivity of presence data. The spec also notes that assistive-technology activity should count as user activity. Any future use would need a narrow purpose, visible user-facing explanation, explicit permission flow, least-privilege embedding policy, bounded observation lifetime, abort-on-teardown, and no retention or transmission absent a separate owner-approved design.

**Standards status:** the cited WICG document is a Draft Community Group Report, not a W3C Standard and not on the W3C Standards Track. MDN labels the API experimental and of limited availability; it requires a secure context. Do not describe it as universally supported or as a settled cross-browser platform capability.

## Checker, tests, preview and policy assessment

- **Checker:** no Idle Detection-specific token or structural guard was found in the pinned checker. A direct spelling such as `IdleDetector` or `requestPermission()` is not covered by an Idle Detection-specific rule. Existing unrelated guards must remain unchanged; this audit makes no claim about the completeness of their broader token coverage.
- **Focused tests:** no Idle Detection-specific fixture or assertion was found in the pinned test file. Existing tests do not establish the intended policy for constructor, permission, start options, threshold, event handling, AbortSignal, worker exposure, or Permissions Policy.
- **Preview:** no matching Idle Detection identifier or state property was found in the pinned preview. There is no evidence that the current Slice 1 intake preview needs device-wide idle or screen-lock state.
- **Security policy:** the pinned `SECURITY.md` has no explicit Idle Detection rule. Its absence is a documentation gap only if the owner decides the capability belongs in the preview threat model; it is not authorization to broaden the preview.

## Bounded proposal M242-01 — owner decision required

If and only if the owner later approves a narrowly justified product requirement, consider adding an explicit static checker policy for the direct API surface and a focused fixture matrix covering constructor/reference, static permission request, `start()`, `userState`/`screenState`, change handlers, worker exposure, and abort/stop lifecycle. The matrix should distinguish direct spelling from computed/aliased/reflective/indirect forms rather than implying a finite token scan proves runtime absence. Separately decide whether `idle-detection` should be explicitly denied by Permissions Policy for the preview (for example, `idle-detection 'none'`) or intentionally delegated; default behavior and deployment headers must be verified before making claims. Any allow path would require owner-approved purpose, consent UX, minimum threshold, bounded lifetime, cleanup, and privacy/retention rules.

No implementation recommendation is made beyond preserving the current least-capability preview until such a decision exists. Do not add the API to Slice 1 merely because it is technically available.

## Evidence classification and validation

- **VERIFIED (source review):** exact source pins above; no matching API identifiers in the reviewed checker, focused test, preview or SECURITY files; no dedicated checker/test coverage or preview use identified.
- **VERIFIED (external specification):** API state model, secure-context and permission requirements, minimum threshold, AbortSignal lifecycle, Permissions Policy behavior and WICG document status, as described by the cited WICG specification and MDN references below.
- **INFERRED:** a static finite-token checker cannot establish absence of all dynamic, aliased, reflective or indirect use.
- **UNKNOWN:** actual browser support and behavior on any target device/browser; deployed response headers; whether any future product requirement exists.
- **NOT RUN:** checker, tests, CI, browser, device, runtime, permission prompt, and any live idle/screen-lock observation.

No source, test, preview, or SECURITY file was changed. No tests or CI were run. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED; M135–M242 remain owner-gated. PRs #2/#3/#4 were not touched.

## References

- WICG, [Idle Detection API — Draft Community Group Report, 8 January 2025](https://wicg.github.io/idle-detection/).
- MDN, [Idle Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Idle_Detection_API).
- MDN, [IdleDetector](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector).
- MDN, [Permissions-Policy: idle-detection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Permissions-Policy/idle-detection).
- MDN, [IdleDetector.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/requestPermission).
