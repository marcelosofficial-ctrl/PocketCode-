# Unit 1025 — NDEFReader boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Web NFC. `NDEFReader` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize NFC access.

`new NDEFReader` lets script scan or write NFC tags. That can open a device connection after static checks have passed. It is distinct from Bluetooth and USB.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `NDEFReader` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `NDEF` or `NFC` pattern. The checker bans network APIs. Those checks read the file text. They do not watch NFC requests made later.
2. The test module has no NDEFReader fixture. Not a test run.
3. The preview script does not construct an `NDEFReader`.
4. `SECURITY.md` does not define an NFC policy.

**VERIFIED:** no `NDEFReader` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new NDEFReader().scan()` call in inline script is not covered by an NFC prohibition. The existing network bans can still fail if those names appear. No claim covers Bluetooth or USB.

## Boundary and threat considerations

The relevant surface is `reader.scan()` and `reader.write()`. A script can read or write NFC tags. The preview's safety argument depends on no external device access beyond the current page.

Web NFC stays outside Slice 1. A future proposal must separately name which NFC operations are allowed and how the no-device boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1025-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `NDEFReader`.
- Add an inert fixture that constructs an NDEFReader without scanning.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover Bluetooth or USB.

M1025-01 does not authorize checker or test edits, NFC, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `NDEFReader` absence.
- **INFERRED:** no NFC-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, NFC, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1025-01 remains owner-gated.

**Unit 1025 result:** a distinct `NDEFReader` boundary is documented. Do not implement M1025-01 without owner approval.
