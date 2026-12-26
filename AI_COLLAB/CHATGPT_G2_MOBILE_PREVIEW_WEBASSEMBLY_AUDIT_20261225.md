# Unit 387 — WebAssembly boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebAssembly. `WebAssembly` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize compiling or instantiating a Wasm module.

`WebAssembly.instantiate` compiles bytes into executable code in the page. That is a different execution path from the checker's `eval(` and `new Function(` bans, which do not match the name `WebAssembly`. The preview's Run control stays disabled and does not run the draft as Python or as Wasm.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`WebAssembly` was re-scanned across those bytes on 2026-12-25. The checker does contain `\beval\s*\(` and `\bnew\s+Function\s*\(` patterns. Those were confirmed by reading the forbidden-script list, not by a test run.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `WebAssembly` pattern. It does forbid `eval(` and `new Function(`.
2. The test module has no Wasm fixture for `compile`, `instantiate`, `Module`, or `Instance`. Not a test run.
3. The preview does not compile Wasm and does not embed a `.wasm` payload.
4. `SECURITY.md` says untrusted code needs an external constraint. It does not name WebAssembly.

**VERIFIED:** no WebAssembly guard, fixture, preview use, or SECURITY policy was found. The JavaScript eval bans are different rules.

**INFERRED:** a future direct `WebAssembly.instantiate` call in inline script is not covered by the `eval` ban. A script that also calls `eval(` can still trip that ban. No claim covers a Wasm module loaded by a worker, which the `Worker(` ban may catch only when that spelling is present, or indirect paths.

## Boundary and threat considerations

The relevant surface is `WebAssembly.compile`, `instantiate`, `instantiateStreaming`, `Module`, and `Instance`. The bytes can implement a language runtime. That is the opposite of this preview, which must not execute the pasted draft. A browser Wasm engine is not permission to run the draft, and it is not a sandbox decision. The product still requires an external constraint before untrusted code runs.

WebAssembly stays outside Slice 1. A future proposal must separately name the byte source, the imports, and why execution would be allowed at all. Do not treat the `eval` ban as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M387-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `WebAssembly`.
- Add an inert fixture that calls `WebAssembly.instantiate` and does not call `eval(` or `new Function(`.
- Keep the existing eval bans. Keep a positive control that the current non-executing preview remains allowed.
- State that lexical checks do not cover indirect paths.

M387-01 does not authorize checker or test edits, Wasm, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `WebAssembly` absence; `eval(` and `new Function(` bans exist.
- **INFERRED:** no WebAssembly-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, Wasm, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M387-01 remains owner-gated.

**Unit 387 result:** a distinct WebAssembly boundary is documented. Do not implement M387-01 without owner approval.
