# Unit 283 — OffscreenCanvas boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `OffscreenCanvas` or `transferControlToOffscreen`. Both identifiers are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an offscreen canvas or a transferred drawing surface.

`OffscreenCanvas` is a canvas that is not in the document. It can be created on the main thread or transferred to a worker. The checker already forbids `Worker(` and `SharedWorker(`. Those bans do not match the name `OffscreenCanvas`. A main-thread offscreen canvas needs no worker.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `OffscreenCanvas` and `transferControlToOffscreen` were re-scanned on 2026-12-25. The checker still contains the `Worker(` and `SharedWorker(` patterns.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `OffscreenCanvas` or `transferControlToOffscreen` pattern. It does forbid `Worker(` and `SharedWorker(`.
2. The test module has no offscreen-canvas fixture. Not a test run.
3. The preview has no canvas element and does not construct an `OffscreenCanvas`.
4. `SECURITY.md` does not define a canvas or offscreen-rendering policy.

**VERIFIED:** no OffscreenCanvas guard, fixture, preview use, or SECURITY policy was found. The worker bans are different rules.

**INFERRED:** a future `new OffscreenCanvas` on the main thread is not covered by the worker ban. A script that both constructs an offscreen canvas and calls `new Worker(` can still trip the worker ban. No claim covers ordinary `<canvas>` pixel reads, which were not this identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `new OffscreenCanvas(width, height)`, `transferControlToOffscreen()`, `getContext`, and `convertToBlob()`. The canvas can hold decoded pixels or drawn draft text. Transferring it to a worker moves that buffer off the page's script. The preview does not draw and does not start a worker. A browser canvas is not permission to read file bytes or to render the draft into an image.

OffscreenCanvas stays outside Slice 1. A future proposal must separately name the context type, whether a blob may be produced, and whether a worker may receive the canvas. Do not treat the worker ban or U282 as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M283-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `OffscreenCanvas`.
- Add an inert main-thread fixture that does not call `Worker(`.
- Keep the existing worker bans. Keep a positive control that the current page, which has no canvas, remains allowed.
- State that lexical checks do not cover a visible `<canvas>` unless that unit is added, and do not cover indirect paths.

M283-01 does not authorize checker or test edits, canvases, workers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `OffscreenCanvas` and `transferControlToOffscreen` absence; worker bans exist.
- **INFERRED:** no OffscreenCanvas-specific direct guard. A main-thread use is not caught by the worker ban.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, canvas, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M283-01 remains owner-gated.

**Unit 283 result:** a distinct OffscreenCanvas boundary is documented. Do not implement M283-01 without owner approval.
