# Unit 231 — Push API subscription and endpoint audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `9e1c5192f837cd7616f8ab9c91e5add134517372`  
**Disposition:** source-pinned static checker/test/preview inventory and current Push API standards review only.

## Scope and separation

This unit examines the Push API surfaces reachable through a `ServiceWorkerRegistration`:
- `registration.pushManager.subscribe()`, `getSubscription()` and `permissionState()`;
- `PushSubscription.endpoint`, `expirationTime`, `options`, `getKey()`, `toJSON()` and `unsubscribe()`;
- subscription-state/event metadata such as `pushsubscriptionchange`, only where it can appear in the scanned inline document script.

This is distinct from U214's Notifications API permission/display operations and U230's generic Permissions API query/status observation. A push subscription is not itself a displayed notification. It is also distinct from U231's prerequisite service-worker registration mechanism: the checker already contains a broad `serviceWorker` token prohibition, so this audit does not misreport that existing rule as absent.

Out of scope: service-worker script registration/lifecycle itself, push service/server integration, sending push messages, background fetch, notification display, actual permission prompts, aliases/computed access, worker-global event-handler execution, deployed browser/device behavior, or any network subscription. No push service was contacted and no subscription object was created.

## Exact source pins and branch reconciliation

The active branch resolved to starting HEAD `9e1c5192f837cd7616f8ab9c91e5add134517372`. The latest five commits were:

1. `9e1c5192f837cd7616f8ab9c91e5add134517372` — clarify U230 final ref verification.
2. `29fbaed671bf9d991622014769108189e1296e18` — pin U230 verified branch head.
3. `656a180c08b1d0a0714118820eaaf92154d07dfc` — align U230 owner-gate range.
4. `8ee68a0d5c5872a0dc85eda0dba176d953b33300` — U230 INDEX update.
5. `a78dea7ff0ce543eea9c8ca5f5518214796555e7` — U230 CHECKPOINT update.

Compared with U230 audit commit `5b5ed57c6aa908d129428dba806a8653181bd77c`, the active branch was eight commits ahead and zero behind; the intervening changes were limited to five continuity documents. Audited application/checker sources remained unchanged at:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; finite `FORBIDDEN_SCRIPT` tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines |

## Verified repository observations

1. The checker extracts inline `<script>` blocks and applies a finite `FORBIDDEN_SCRIPT` tuple. It has no explicit `PushManager`, `pushManager`, `PushSubscription`, `pushsubscriptionchange`, `onpush`, `permissionState()` or subscription-method predicate.
2. The tuple does contain the broad case-insensitive pattern `serviceWorker`. Consequently, the canonical access path `navigator.serviceWorker.ready.then(registration => registration.pushManager.subscribe(...))` is already rejected by that prerequisite token, even though Push API methods are not named in the tuple. This existing protection is important and must be preserved.
3. The broad prerequisite token does not itself express or fixture-test the Push API object surface. A script receiving a `ServiceWorkerRegistration` reference as a parameter or existing object can access `registration.pushManager.subscribe()` or inspect a `PushSubscription` without spelling `serviceWorker` in that source text. This is a conditional static grammar gap, not evidence that the current preview has such an object or that this code path executes.
4. The focused test module has 252 statically counted `test_*` methods but no Push API/PushManager/PushSubscription-specific fixture. There is no direct positive/negative matrix for the registration-object access form or subscription metadata/methods.
5. The 224-line preview has no Push API, PushManager, PushSubscription, push event or subscription reference. Its current inline script contains no service-worker access and its Run control remains disabled.
6. `SECURITY.md` has no explicit policy for creating push subscriptions, handling endpoint capability URLs or handling subscription key material. Its general credential/logging requirements do not establish a specific Push API boundary.
7. U214 covers Notifications API permission/display, not PushManager subscription management. U230 covers generic Permissions API query/status, not push subscription creation or endpoint/key material.

**VERIFIED:** the pinned checker has no Push API-specific predicate; its existing `serviceWorker` token blocks the canonical prerequisite path; tests have no focused Push API fixtures; preview has no Push API use; and SECURITY.md has no Push API-specific policy.

**INFERRED:** direct inline-script use of `registration.pushManager` and `PushSubscription` operations, when a registration object is already available without the literal `serviceWorker` token, is not rejected by a Push-API-specific checker rule. This is a bounded source-grammar inference, not a claim that the existing preview exposes such an object or that every spelling passes all checker assertions.

## Security and privacy significance

The Push API lets an application server deliver messages when the page is inactive; the browser delivers them to the origin's service worker. `subscribe()` creates a subscription, and the resulting object carries an endpoint and cryptographic key material used by the application server. MDN warns that the endpoint should be kept secret: knowledge of it can be sufficient to address push messages to that subscription. The W3C Push API specification also discusses metadata visible to the push service (including timing, frequency and message size) and the possibility that subscription details can be shared with third parties.

The public key and authentication secret exposed through `getKey()` are not equivalent to the browser's private decryption key; do not describe them as private decryption keys. Nonetheless, endpoint and subscription metadata are security-sensitive capabilities and should not be casually copied, logged, or included in reports. `permissionState()` reports push-specific permission state; it does not create a subscription. `unsubscribe()` changes the subscription state. No such state was inspected here.

## M231-01 — bounded regression proposal (owner-gated)

If Slice 1 intends to prohibit Push API use, consider inert source-only mutation fixtures for:
- `registration.pushManager.subscribe(...)`, `getSubscription()` and `permissionState()` where `registration` is a supplied object;
- consumption/serialization of `subscription.endpoint`, `subscription.getKey(...)` and `subscription.toJSON()`;
- `subscription.unsubscribe()` and a narrowly scoped subscription-change handler shape if the intended inline-script policy covers it;
- positive controls for ordinary prose containing “push subscription”, unrelated `subscribe` identifiers, and the unchanged preview.

Also include a regression confirming that the existing `navigator.serviceWorker` broad prohibition still rejects the canonical prerequisite path. Do not remove or weaken it. Keep predicates narrow; do not globally ban the word `subscribe` or unrelated application APIs. All fixtures should be strings passed to the checker only: do not create a registration, request permission, subscribe to a push service, read endpoint/key material, unsubscribe, send a message, or launch a worker.

**Owner gate:** M231-01 is a proposal only. This audit does not authorize checker/test edits or runs, browser/device activity, permission prompts, push-service calls, account creation, provider workloads, external submissions, runtime/provider/host/storage/transport/origin selection, spend or deployment.

## Evidence and limits

- **VERIFIED:** active branch and latest-five snapshot; eight-commit/five-continuity-file reconciliation from U230 audit; exact source blob pins; checker rule inventory; absence of Push API terms in focused tests/preview/security policy; absence of a Push API-specific test fixture.
- **INFERRED:** object-reference Push API operations can evade the broad prerequisite-token match when no literal `serviceWorker` identifier appears in the inline script.
- **UNKNOWN:** actual browser push permission, registrations/subscriptions, endpoint/key data, deployed service-worker topology, user-agent behavior and any future product need for push.
- **NOT RUN:** checker, Python tests, CI, browser, service worker, permission prompt, push subscription, push-service request, message delivery or device validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, runtime, provider, service worker, push, storage, transport, origin or host edits; no account, workload, spend, deployment or external action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 231 result:** direct PushManager/PushSubscription surfaces have no API-specific guard or fixture. The existing broad `serviceWorker` rule already blocks the canonical entry path and is explicitly preserved. M231-01 remains owner-gated. Next: Unit 232 — refresh the live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [PushManager.subscribe()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/subscribe) — subscription creation and user-gesture guidance.
- MDN, [PushSubscription](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription) — endpoint, key access, serialization and unsubscribe behavior.
- MDN, [PushManager](https://developer.mozilla.org/en-US/docs/Web/API/PushManager) — subscription lookup and push-specific permission state.
- W3C, [Push API](https://www.w3.org/TR/push-api/) — message delivery model and security/privacy considerations.
