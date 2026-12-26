# Unit 391 — crossOriginIsolated boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `crossOriginIsolated`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cross-origin isolation, and it does not claim the preview is isolated.

`crossOriginIsolated` is a boolean. It is true only when the document was served with the headers that isolate it from other origins. Script cannot set it. It is distinct from U300 `SharedArrayBuffer`, which isolation can unlock, and from U271 `document.domain`, which is a legacy origin relaxation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`crossOriginIsolated` was re-scanned across those bytes on 2026-12-25. The four files also do not contain `Cross-Origin-Opener-Policy` or `Cross-Origin-Embedder-Policy`. Those header names were checked in the same pass.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `crossOriginIsolated` pattern. The checker does not inspect response headers.
2. The test module has no isolation fixture. Not a test run.
3. The preview does not read the boolean. It is a static HTML file and does not declare COOP or COEP.
4. `SECURITY.md` requires isolation before public execution. It does not name this boolean or those two headers.

**VERIFIED:** no `crossOriginIsolated` read, fixture, header declaration, or dedicated SECURITY rule was found in the four files.

**INFERRED:** a future script that branches on `crossOriginIsolated` is not covered by a dedicated prohibition. Absence of the headers in the HTML file does not prove what a future host will send. No claim covers a service-worker header, or indirect paths.

## Boundary and threat considerations

The relevant surface is the boolean, plus the COOP and COEP response headers that decide it. Isolation can enable `SharedArrayBuffer` and more precise timers. Reading the flag lets a page detect that state. This preview does not need either. A true value would be a host decision, not a script decision, and a false value is not by itself the product's execution boundary. The Run control remains disabled either way.

Cross-origin isolation stays outside Slice 1. A future proposal must separately name the headers, what isolation would unlock, and why the preview would need it. Do not treat U300 or the disabled Run button as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M391-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition on probing the flag:

- Consider a forbidden pattern for `crossOriginIsolated`.
- Add an inert fixture that reads the boolean and does not mention `SharedArrayBuffer`.
- Keep a positive control that the current preview remains allowed.
- State that a lexical check does not decide the host's response headers.

M391-01 does not authorize checker or test edits, isolation headers, shared memory, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `crossOriginIsolated` absence; COOP and COEP header names absent from the four files.
- **INFERRED:** no flag-specific direct guard. The host is not proved by the HTML file.
- **UNKNOWN:** what a future host would send.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, headers, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M391-01 remains owner-gated.

**Unit 391 result:** a distinct `crossOriginIsolated` boundary is documented. Do not implement M391-01 without owner approval.
