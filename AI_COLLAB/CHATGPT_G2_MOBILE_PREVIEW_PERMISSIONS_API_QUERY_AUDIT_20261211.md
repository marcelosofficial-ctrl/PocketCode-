# Unit 230 — Permissions API query and status-observation audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `4a684b6120ae5ab2b05c58a67a107e323815d6a4`  
**Scope:** direct inline-script use of `navigator.permissions.query()` and the returned `PermissionStatus` state/change surface. Static repository review only; no permission query, browser prompt, permission grant/denial, device capability, or account interaction was performed.

## Scope and separation

This unit examines passive permission-state introspection:
- `navigator.permissions.query({ name: ... })` for a supported permission descriptor;
- the resulting `PermissionStatus.state` value (`granted`, `denied`, or `prompt`);
- observation of later changes through `PermissionStatus.onchange` or its `change` event.

This is distinct from:
- U210's geolocation API access;
- U212's camera/microphone/screen capture and media-device enumeration;
- U214's Notifications API permission/display calls;
- U215/U216/U218's NFC, sensor and wake-lock capability operations;
- the permission-request or capability-use methods of those individual APIs.

The Permissions API query does not itself grant a capability or replace the underlying API's authorization flow. It reports the user agent's current permission state for a descriptor it recognizes. This unit does not audit `navigator.permissions` aliases, computed/indirect invocation, unsupported descriptors, iframe Permissions Policy configuration, browser-specific prompt UX, or actual permission/capability use.

## Exact repository source pins

The branch resolved to starting HEAD `4a684b6120ae5ab2b05c58a67a107e323815d6a4`. Compared with U229's audit commit `f26f684cc854bf5432ad30f3677f8c6694dfbc2c`, the active branch is five commits ahead and zero behind; the intervening changes are limited to the five AI_COLLAB continuity documents. The audited application/checker sources therefore remain at these exact pins:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; finite `FORBIDDEN_SCRIPT` tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted test methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines |

## Verified repository observations

1. The checker extracts inline script blocks and applies the finite `FORBIDDEN_SCRIPT` patterns. The tuple has no `navigator.permissions`, `Permissions`, `PermissionStatus`, or permission-query-specific predicate.
2. The focused test module contains 252 statically counted `test_*` methods and no `navigator.permissions`, `PermissionStatus`, or permission-query mutation fixture.
3. The current preview has no Permissions API query, PermissionStatus object, or permission-state change listener. Existing event listeners are local UI interactions.
4. `SECURITY.md` states general future execution isolation and credential-handling requirements but does not specify a policy for passive browser permission-state introspection.
5. The source inspection is scoped to the checked inline-script path. It does not prove deployed headers, browser state, other origins, or coverage of aliases/computed/indirect access.

**VERIFIED:** the pinned checker lacks a dedicated direct Permissions API query guard; the focused tests lack a query-specific fixture; the preview does not use the API; and the security policy does not explicitly address permission-state introspection.

**INFERRED:** a direct inline-script call such as `navigator.permissions.query({name: "geolocation"})` followed by inspection of `status.state` is not rejected by a Permissions-API-specific checker rule. This does not establish that every mutation would pass every unrelated checker assertion.

## Security and privacy significance

Permission-state queries are passive in the sense that they do not themselves request the underlying capability or show a permission prompt. They can nevertheless reveal browser/user choices and capability history, and repeated queries across supported descriptors may contribute to environment profiling. A `PermissionStatus` change listener can keep page logic informed when the state changes while the document remains active.

The returned state is not proof that an underlying operation will succeed: support, secure-context rules, Permissions Policy, user-agent behavior, device availability, and API-specific checks still matter. Conversely, a `prompt` state is not a request, and `granted` does not establish that the device or service is presently available. This audit does not infer actual user permission settings or any live capability exposure.

Because Slice 1 has no product need to inspect permission states, an explicit no-query boundary would be a reasonable policy if the owner intends the intake preview to remain free of browser-capability introspection. That policy choice remains gated.

## M230-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to prohibit passive permission-state inspection, consider inert source-only mutation fixtures for:
1. direct `navigator.permissions.query({name: "geolocation"})`;
2. direct query of a different supported descriptor, without invoking its underlying capability;
3. consumption of `PermissionStatus.state` and a representative `change` listener;
4. positive controls for ordinary prose containing “permission”, unrelated local UI event listeners, and the unchanged explicit paste/file-inventory workflow.

Fixtures must remain source strings passed to the static checker. Do not call `query()`, request permission, trigger prompts, read actual permission states, attach listeners in a browser, or invoke the underlying API. Keep the eventual predicate narrow; do not ban unrelated permission labels or local variable names.

**Owner gate:** M230-01 is a proposal only. It does not authorize checker/test edits or runs, permission prompts, device/browser testing, Permissions Policy or deployment changes, capability use, new runtime/provider/host/storage/transport/origin decisions, account creation, spend or external submission.

## Evidence and limits

- **VERIFIED:** active branch name and starting HEAD; five documentation-only commits since U229 audit HEAD; exact checker/test/preview/SECURITY blob pins; no direct Permissions API query guard, focused fixture, preview use, or explicit policy.
- **INFERRED:** direct `navigator.permissions.query()` calls are outside explicit Permissions-API-specific checker coverage.
- **UNKNOWN:** actual user permission states, browser support/descriptor behavior, effective deployed Permissions Policy, embedding topology and future product need.
- **NOT RUN:** checker, Python tests, CI, browser, permission query, permission prompt, device, runtime, provider or host validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, deployment, runtime, provider, storage, transport, origin or host edits; no account, workload, spend or external submission.
- **OWNER GATE:** M230-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 230 result:** passive Permissions API query/status observation is absent from the current intake preview but has no dedicated checker/test guard. Next: Unit 231 — refresh live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API) — API overview and permission-state model.
- MDN, [Permissions.query()](https://developer.mozilla.org/en-US/docs/Web/API/Permissions/query) — descriptor query and returned PermissionStatus.
- MDN, [PermissionStatus](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus) — state and change event.
- W3C, [Permissions](https://www.w3.org/TR/permissions/) — permission descriptors, querying, state model and privacy/security considerations.
