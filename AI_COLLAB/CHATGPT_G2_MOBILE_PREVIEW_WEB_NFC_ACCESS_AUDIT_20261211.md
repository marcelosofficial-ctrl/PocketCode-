# Unit 215 — mobile-preview Web NFC access audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `4be3ab1f3f44ee5197a7f0555c86c89ef90d98a6` (U214 documentation-only commit; underlying preview/checker/test pins unchanged)  
**Disposition:** exact-head static source/test inventory plus official API documentation review. No NFC scan, tag write, permission prompt, hardware interaction, browser/device test or external action.

## Scope and prior-work separation

This pass audits the Web NFC API as a distinct hardware capability omitted from U213's explicitly bounded Bluetooth/USB/Serial/HID review. It does not repeat those four API families or U212 media capture. The scope is NDEFReader access to NFC tags:

- `new NDEFReader()` capability object;
- `scan()` — schedule NFC tag reading;
- `write()` — write NDEF records to a tag;
- `makeReadOnly()` — permanently prevent future writes to a tag.

No NFC hardware, tag, permission or supported browser is assumed. No NFC method was invoked. NFC reading-event handling is considered only as a consequence of a scan, not as a separate messaging protocol. Gamepad, sensors, battery, vibration and wake-lock remain outside this unit.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and inline-script checks |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; NFC fixture/token search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | current static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | browser capability/security policy |

The latest branch commit was verified as `4be3ab1f3f44ee5197a7f0555c86c89ef90d98a6`; comparison against its parent `8aa9715eafe5601c8dddb91c9afa3da5c00811d5` showed one documentation-only U214 commit. The four source blob pins match the current branch fetch and U214's pins.

## Verified source observations

1. The checker's `FORBIDDEN_SCRIPT` tuple (lines 17–28) has no `NDEFReader`, Web NFC, `.scan()`, NFC `.write()` or `.makeReadOnly()` guard. The tuple is applied to extracted inline-script text (lines 149–155).
2. The focused 252-method test file has no Web NFC/NDEFReader reference or NFC-specific source-mutation fixture.
3. The current preview has no `NDEFReader`, NFC, scan, tag-write or NFC permission reference. It remains an intake-only page with explicit local file selection.
4. `SECURITY.md` defines execution isolation, outbound-network restriction, resource limits and data minimization, but no NFC/device-access policy.
5. U213's audit explicitly excluded NFC; this is a new API family, not a re-labeling of Bluetooth, USB, Serial or HID.

## Finding — Web NFC access is outside explicit checker coverage

**VERIFIED:** no dedicated Web NFC/NDEFReader guard or focused regression fixture exists in the pinned checker/tests; the pinned preview does not use Web NFC.

**INFERRED:** direct inline-script mutations that construct an `NDEFReader` and call `scan()`, `write()` or `makeReadOnly()` are not rejected by an NFC-specific checker predicate. This does not establish that a browser will support or permit the operation.

Official documentation describes meaningful platform controls:
- MDN marks Web NFC as limited-availability/experimental and secure-context-only in supporting browsers. `scan()` and `write()` trigger an `nfc` permission prompt when permission has not already been granted.
- Chrome's Web NFC guidance restricts access to top-level secure contexts, requires a user gesture for permission requests, and requires the page to be visible and the device physically brought to a tag for scanning/writing. Operations are suspended while the page is not visible.
- `makeReadOnly()` is a one-way operation: after success, the tag cannot be written again. This deserves a distinct mutation fixture and must not be treated as equivalent to a reversible write.

These safeguards materially reduce silent/background access; this audit does not claim a permission bypass, covert background scanning, or current preview exposure. Web NFC's limited browser support also means no capability assumption can be made for PocketCode's target devices.

Official references:
- MDN, [NDEFReader](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader)
- MDN, [NDEFReader.scan()](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan)
- MDN, [NDEFReader.write()](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write)
- Chrome for Developers, [Interact with NFC devices on Chrome for Android](https://developer.chrome.com/docs/capabilities/nfc)

## M215-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to remain independent of NFC hardware, consider inert source-only checker fixtures for:
- `new NDEFReader().scan()`;
- `new NDEFReader().write("test")`;
- `new NDEFReader().makeReadOnly()`.

Assert rejection by source-text analysis only. Keep the unmodified preview and ordinary local UI event handlers as positive controls. Do not instantiate an NFC reader in a browser, request `nfc` permission, scan, read a tag, write a tag, make a tag read-only, or interact with hardware. Keep patterns scoped to Web NFC rather than rejecting unrelated uses of words such as "scan" or "write". Alias/computed/indirect API forms remain outside this bounded proposal and require separately authorized coverage.

**Owner gate:** M215-01 is a proposal only. It does not authorize checker/test edits, NFC prompts, tag access, hardware/browser/device testing, service integration, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** branch HEAD and source blob pins; absence of Web NFC guard/fixture/use in the inspected files; 252 static test-method count; U213 explicitly excluded NFC.
- **INFERRED:** listed direct Web NFC calls are outside explicit NFC-specific checker coverage; actual access remains subject to browser support, secure context, permission, user gesture and physical tag interaction.
- **UNKNOWN:** target-browser/device support, device NFC availability/settings, origin permission and deployment context.
- **NOT RUN:** checker, Python tests, CI, browser, permission prompt, NFC scan/read/write/make-read-only, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M215-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 215 result:** a distinct Web NFC capability boundary is documented. Next: Unit 216 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.
