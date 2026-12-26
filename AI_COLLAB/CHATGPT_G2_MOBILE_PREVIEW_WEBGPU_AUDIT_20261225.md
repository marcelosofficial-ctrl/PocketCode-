# Unit 390 — WebGPU boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebGPU. `navigator.gpu` and `GPUAdapter` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a GPU adapter, a device, or a shader.

WebGPU asks the browser for a GPU and then runs shader and compute work. That is distinct from U387 WebAssembly, which compiles Wasm bytes, and from U283 OffscreenCanvas. This scan did not look up the string `webgl`. No claim is made about WebGL.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.gpu` and `GPUAdapter` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.gpu` or `GPUAdapter` pattern.
2. The test module has no WebGPU fixture for `requestAdapter`, `requestDevice`, or a shader module. Not a test run.
3. The preview does not request a GPU and has no canvas.
4. `SECURITY.md` does not define a GPU or shader policy.

**VERIFIED:** no WebGPU guard, fixture, preview use, or SECURITY policy was found for the two scanned names.

**INFERRED:** a future `navigator.gpu.requestAdapter()` call in inline script is not covered by the WebAssembly audit or the OffscreenCanvas audit. No claim covers WebGL, which was not scanned, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.gpu.requestAdapter()`, `requestDevice()`, and `createShaderModule()`. A shader is executable code. A mapped buffer can hold draft bytes or file bytes. Adapter info can also describe the person's GPU. None of that is needed to count characters or list file names. A browser GPU is not permission to execute the draft or to probe the device.

WebGPU stays outside Slice 1. A future proposal must separately name the shader source, what a buffer may hold, and why a GPU is required. Do not treat U387 as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M390-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.gpu`.
- Add an inert fixture that calls `requestAdapter` and does not mention `WebAssembly`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover WebGL unless that unit is added, and do not cover indirect paths.

M390-01 does not authorize checker or test edits, WebGPU, shaders, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.gpu` and `GPUAdapter` absence.
- **INFERRED:** no WebGPU-specific direct guard. WebGL was not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, GPU, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M390-01 remains owner-gated.

**Unit 390 result:** a distinct WebGPU boundary is documented. Do not implement M390-01 without owner approval.
