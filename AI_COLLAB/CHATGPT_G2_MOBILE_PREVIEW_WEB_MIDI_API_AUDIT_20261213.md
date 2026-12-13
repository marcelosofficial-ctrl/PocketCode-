# Unit 243 — Web MIDI API boundary audit

Date: 2026-12-13  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed starting HEAD: `c06531732444df8ca10a64293b322e76ad409cca`  
Scope: source-pinned static checker/test/preview/security inventory; documentation only.

## Executive finding

The pinned mobile intake preview contains no Web MIDI API reference. The static checker has no MIDI-specific forbidden-pattern rule, and the focused test suite has no MIDI-specific mutation fixture. `SECURITY.md` contains no explicit MIDI device-access policy. The existing checker is a finite static scan of inline scripts, not a browser capability monitor; these are coverage observations, not proof that every indirect, computed, aliased, imported or runtime-mediated access path is detected or absent.

Web MIDI is a distinct device boundary from U213's Bluetooth/USB/Serial/HID inventory: it exposes MIDI input/output ports and event/data exchange with connected MIDI devices through a browser permission-gated API. A future implementation could receive external device data and send output to attached devices. Neither use is present in the current preview, and this audit does not authorize either.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | focused mutation fixtures; 252 statically counted test methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | inline preview source |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | current planning-level security requirements |

All four files were fetched from the reviewed branch. The live branch HEAD was independently fetched as `c06531732444df8ca10a64293b322e76ad409cca`; the latest five-commit listing began with that exact SHA.

## Verified repository observations

1. The checker defines a finite `FORBIDDEN_SCRIPT` tuple at lines 17–28 and applies it to concatenated inline script blocks at lines 149–155. The tuple contains no MIDI, `requestMIDIAccess`, `MIDIAccess`, `MIDIInput` or `MIDIOutput` pattern.
2. The test module contains 252 statically counted `test_*` methods. It has no occurrence of the inspected MIDI API identifiers and no focused fixture for permission request, port enumeration, input message reception, output send, state-change events or port closure. This is a source inventory, not a test run.
3. The 224-line preview contains no MIDI API identifier or MIDI-related feature. Its current intake-only UI does not need device input or output.
4. `SECURITY.md` describes future execution isolation, resource limits, outbound-network restriction, credentials, retention and cleanup. It does not define a Web MIDI permission, device-input, device-output or hardware-interaction policy.
5. The U213 audit concerns local peripheral APIs (Bluetooth, USB, Serial and HID); the U216 audit concerns motion/orientation sensor access. Neither report establishes Web MIDI checker coverage. U211's BroadcastChannel mention is an inbound-message comparison, not a MIDI-device audit.

**VERIFIED:** no MIDI-specific guard or fixture was found in the pinned checker/tests; no MIDI API use was found in the pinned preview; no explicit MIDI policy was found in the pinned SECURITY file.

**INFERRED:** direct MIDI API use in a future inline script is not covered by a MIDI-specific prohibition. This does not prove that every particular mutation would pass the checker, because unrelated structural predicates may also apply. No claim is made about external scripts, dynamic code, aliasing, reflection, imported helpers or runtime paths.

## Boundary and threat considerations

The relevant Web MIDI surface to assess before any future use includes permission acquisition through `navigator.requestMIDIAccess()`, the returned access object's input/output port collections, incoming MIDI message events, outbound port `send()`, port connection/state-change observation, and lifecycle/close behavior. MIDI data can be user-generated or originate from attached equipment; outbound messages can cause connected hardware to act. A browser permission prompt is not a substitute for application-level purpose limitation, input validation, output authorization or teardown.

For this static intake preview, device access is unnecessary and should remain outside Slice 1. If a future owner-approved requirement is proposed, separately specify supported browsers/platforms, permission UX, device/port selection, input message size/rate bounds, output allowlisting and explicit user action, state-change handling, cleanup on navigation/teardown, privacy/retention, and whether any device data may enter task context or be transmitted. Do not infer that a browser's permission model or a static lexical guard alone establishes hardware safety.

External standards/documentation were not independently fetched in this GitHub-only pass. API support, exact permission semantics and current browser interoperability are therefore **NOT RESEARCHED / UNKNOWN** here and must be checked against current authoritative documentation before implementation or product claims.

## M243-01 — bounded regression proposal (owner-gated)

If the owner decides that the preview must explicitly prohibit Web MIDI:
- Consider a focused forbidden-pattern rule for the direct `requestMIDIAccess` entry point and relevant MIDI port/input/output identifiers.
- Add inert source-mutation fixtures for permission request, input message listener, output `send()`, port state-change observation and close/lifecycle references.
- Keep a positive control proving unrelated local UI event handlers remain allowed.
- Document that lexical checks are finite and do not prove absence of alias/computed/reflective/indirect paths.

This is a proposal only. M243-01 does not authorize checker/test edits, browser permission prompts, device access, MIDI input/output, telemetry, deployment or a Slice 1 scope change.

## Evidence classification and validation

- **VERIFIED:** exact source pins; absence of the inspected MIDI identifiers in the four pinned files; 252 static test-method count; U213/U216 boundary distinction.
- **INFERRED:** no MIDI-specific direct-API guard currently exists in the reviewed checker tuple.
- **UNKNOWN:** actual browser support, permission behavior, device availability, hardware effects, deployment policy and any future product requirement.
- **NOT RESEARCHED:** current upstream standards and browser compatibility documentation.
- **NOT RUN:** checker, tests, CI, browser, permission prompt, device, MIDI input/output, runtime or host validation.
- **UNCHANGED:** no source, test, preview, SECURITY, runtime, provider, host, budget, acceptance ID, issue, PR, deployment or owner decision changed. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED; M135–M243 remain owner-gated.

**Unit 243 result:** a distinct Web MIDI device-access boundary is documented. Next: refresh the live queue and inspect another genuinely separate, unreviewed boundary; do not implement M243-01 without owner approval.
