# Unit 222 — mobile-preview WebGPU compute and rendering API audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `8b70d0e647e4e793cf90e4e9a5f9b306b546bad3`  
**Scope:** direct WebGPU entry, adapter/device creation, GPU resource/command/compute access, and WebGPU canvas-context acquisition. Static repository review and public-spec research only; no adapter request, GPU device, shader, compute workload, canvas GPU context, benchmark, or hardware interaction was performed.

## Scope separation

U221 covered WebXR session/spatial tracking; U222 covers WebGPU's distinct GPU compute/rendering API. WebGPU is not WebGL, per the W3C specification, and neither API is inferred to be present or used merely because this audit reviewed the checker.

In scope:
- `navigator.gpu`, `GPU.requestAdapter()`, `GPUAdapter.requestDevice()`;
- direct access to adapter/device information, features and limits;
- `GPUDevice` resource creation, shader modules, render/compute pipelines, queues, command encoders, compute dispatch and GPU buffer mapping/readback;
- `HTMLCanvasElement.getContext("webgpu")` / `OffscreenCanvas.getContext("webgpu")` as a WebGPU canvas-context acquisition surface;
- direct GPU device-loss/error and queue completion observation where relevant to this surface.

Out of scope: WebGL and WebGL extensions, WebNN, WebXR, worker construction/aliases, computed or indirect property access, API aliases, generic canvas access, native GPU APIs, external GPU libraries, runtime host isolation and GPU driver implementation review. The existing U197/U198/U202/U207 audits address distinct indirect/alias/constructor forms; this audit does not claim those forms are re-audited.

## Exact repository source pins

All four files were fetched from the live branch at reviewed HEAD `8b70d0e647e4e793cf90e4e9a5f9b306b546bad3`:

| File | Blob SHA | Scope result |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; no WebGPU/WebGL/WebNN or GPU entry/resource/queue/compute tokens |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines / 252 test methods; no scoped WebGPU/WebGL/WebNN or GPU tokens |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines; no scoped GPU API tokens |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines; no WebGPU/GPU capability, shader, GPU memory or compute policy text |

The checker scans inline script blocks and rejects a defined list of network, persistence, worker, file-reading and dynamic-code patterns. Its `FORBIDDEN_SCRIPT` tuple does not contain a WebGPU predicate. It does not inspect arbitrary runtime state or prove that browser APIs are unavailable.

## Finding — direct WebGPU compute/rendering access is outside explicit checker coverage

**VERIFIED:** The pinned checker has no dedicated WebGPU pattern; the pinned regression suite contains no WebGPU fixture or scoped API reference; the current intake preview contains no WebGPU access; and `SECURITY.md` has no explicit GPU capability policy.

**INFERRED:** Direct inline-script source using `navigator.gpu`, `requestAdapter()`, `requestDevice()`, GPU resource/pipeline/queue operations or `getContext("webgpu")` is not rejected by a WebGPU-specific checker rule. This finding concerns missing static coverage, not an observed active vulnerability, a demonstrated browser escape, or proof that GPU access is available in a particular environment.

The current W3C WebGPU Candidate Recommendation Draft (16 November 2026) describes WebGPU as an API for GPU rendering and computation. Its model exposes adapters, devices, queues, GPU-backed buffers/textures, shader modules and compute/render pipelines. The API is available through `navigator.gpu` in secure contexts and is exposed in Window and Worker contexts. Adapter/device acquisition is asynchronous; a successful `requestDevice()` consumes that adapter object.

The specification documents relevant abuse and privacy concerns:
- GPU memory and compute units are shared constrained resources; allocation failures and workload timing may reveal information about other pages or processes.
- Shader/compute timing and optional `timestamp-query` support can create timing signals. The specification notes that device/queue timelines may be shared across origins and that cross-origin isolation does not isolate these device/queue timeline timers.
- Adapter features, limits and identifiers can contribute to machine-specific fingerprinting; implementations are expected to normalize/bucket details.
- Sites can use WebGPU for workloads unrelated to user benefit, including hidden mining or password cracking. The specification notes that browsers cannot reliably distinguish legitimate from abusive general-purpose compute, and discusses throttling, resource limits and high-power warnings as possible mitigations.
- GPU driver bugs and implementation defects remain part of the threat model. WebGPU's command/shader validation is a browser implementation responsibility; it does not mean PocketCode's source checker is a GPU sandbox.

The specification is a Candidate Recommendation Draft and expressly notes some portions remain work in progress. It is not evidence of uniform browser/device support. MDN classifies WebGPU interfaces as limited availability and secure-context-only.

## M222-01 — bounded regression proposal (owner-gated)

If Slice 1 must explicitly exclude GPU compute/rendering access, consider inert source-only mutation fixtures that introduce:
1. direct `navigator.gpu.requestAdapter()` and `GPUAdapter.requestDevice()`;
2. representative `GPUDevice` resource/shader/pipeline/queue/compute-dispatch calls;
3. GPU buffer map/readback and `GPUDevice.lost` / queue completion observation;
4. direct `getContext("webgpu")` on DOM and OffscreenCanvas forms.

Use exact API-oriented patterns and positive controls for ordinary canvas contexts and unrelated prose. Keep the rule's documented scope aligned with what the regex actually recognizes. Existing alias/computed/indirect API guards remain separately scoped; avoid broad terms such as `GPU` in prose or unrelated CSS/HTML.

**Owner gate:** M222-01 is a proposal only. It does not authorize checker/test edits, GPU adapter/device acquisition, shader compilation, GPU workload execution, buffer allocation/readback, benchmarks, device/browser tests, WebGL/WebNN changes, runtime or host selection, deployment policy changes, or spend.

## Evidence and limits

- **VERIFIED:** active branch HEAD; exact source blob pins; static token scans; no explicit WebGPU checker/test/preview/security policy coverage.
- **INFERRED:** direct scoped WebGPU API use is outside WebGPU-specific checker coverage.
- **UNKNOWN:** browser/device availability, applied browser/iframe policy, actual GPU implementation/driver, resource quotas and any deployed preview's runtime capability state.
- **NOT RUN:** checker, Python tests, CI, browser, `navigator.gpu`, adapter/device request, shader compilation, GPU allocation, queue dispatch, buffer mapping/readback, canvas WebGPU context, benchmark, device/runtime validation.
- **UNCHANGED:** no application source, checker, test, preview, security, deployment or policy edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M222-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 222 result:** WebGPU is a distinct GPU compute/rendering capability, absent from the current preview and explicit checker/security coverage. Next: U223 — refresh the live queue and select a genuinely separate, unreviewed boundary.

## Public technical references

- W3C, [WebGPU — Candidate Recommendation Draft, 16 November 2026](https://www.w3.org/TR/2026/CRD-webgpu-20261116/) (API model, secure-context exposure, command/shader validation, timing, resource abuse, fingerprinting and adapter information).
- MDN, [GPUDevice](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice), [GPU.requestAdapter()](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter), and [GPUAdapter.requestDevice()](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/requestDevice) (API surface, secure-context requirement and browser availability caveats).
