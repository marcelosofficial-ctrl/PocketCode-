# WP-09 — Browser-local execution-boundary readiness audit

**Unit:** 130 | **Date:** 2026-12-07  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Disposition:** SOURCE/RESEARCH REVIEW ONLY. WP-09 remains BLOCKED / SPECIFIED ONLY / NOT IMPLEMENTED / NOT RUN. No runtime, origin, host, storage, framework or provider selected. No code/test edits, browser execution, build, device interaction, deployment or workload.

## Executive finding

The repository has a detailed candidate contract for browser-local Python using a separate/opaque execution context, trusted supervisor, dedicated worker and bounded message protocol. It also has version-pinned Pyodide capability research, a worker-channel red-team, origin-isolation and storage-recovery contracts. These are valuable threat models and test designs, **not an implemented PocketCode browser runner**.

The active app tree still contains only a static intake preview, static checker and source tests. The preview explicitly has Run disabled and contains no worker, runtime loader, execution API, persistence layer or service worker. The checker rejects network, browser persistence, Worker/SharedWorker, dynamic imports, eval and file-content APIs. This protects the preview's non-execution boundary; it does not validate a future runner.

**Stock Pyodide must not be represented as a hostile-code sandbox.** At most it remains a conditional user-approved convenience for trusted/small tasks, with no hard per-run CPU/memory/disk quota or trusted wall-clock deadline. Arbitrary hostile code still requires a separately supervised OS/VM boundary with externally enforced controls.

## Source-pinned evidence

- Pyodide 314.0.7 capability audit — d799cb4adcc08bfe3548921ae021ab58feae3f20. Exact upstream source pins show bootstrap registers both js and pyodide_js; the public object exposes FS, _module and _api; the import hook's unregister does not remove already-imported modules from sys.modules; package-loader state retains a JS proxy; FFI retains module-registration helpers. The audit explicitly says no browser/exploit/device test was run and rejects stock Pyodide as an arbitrary-hostile-code boundary.
- Pyodide attenuation/execution-boundary matrix — 016b5e5145aa891a6503be58b29f2fa9bebe96c7. Keeps Pyodide only as a trusted/small-task candidate; compares browser, supervised Linux/VM, user-owned PC and manual handoff without selecting one.
- Worker control-channel red-team — 47f79e09cfb93146a2935041438c1f9ad7473043. It examines Pyodide 314.0.5, not 314.0.7. If guest Python and trusted wrapper share a Dedicated Worker global scope, Python's JS FFI can potentially send wrapper-shaped messages over the default Worker message channel. This is conditional threat analysis, not an observed PocketCode exploit; the actual topology is UNKNOWN.
- Opaque-origin execution protocol — 5da14f00e2471e3f3fd77482ec9e6dd0b885319e. Proposed sandboxed iframe, trusted supervisor, dedicated worker, bounded input/output and private MessageChannel. It explicitly says this is not implemented, does not prove hard quotas and is not an OS sandbox. The private channel is a protocol-isolation candidate, not cryptographic authentication; guest reachability/tamper resistance requires controlled tests.
- Browser artifact storage/recovery contract — 7608c8115f0fe2005eb96e72f247fda7977a7818. Separates in-memory, locally stored, read-back integrity verified, manifest committed, exported, transport emitted, client observed and client acknowledged. Browser persistence is not backup or permanent retention.
- Execution boundary/durability research — 5574a3b52f262f1a08bfd7caeed811ee7bbf5074; GitHub Pages origin review — caaf900418d4cfb50891543124c2ab22286e241f; PWA storage contract — 4a4fa01c9fd756490bb319ce6ca06f0750514f11. These document app-vs-guest boundaries, same-origin risk, browser storage eviction and PWA lifecycle constraints; none is a deployed origin or device observation.
- Current prototype index.html — ea4715d92c53825e835a54dda21828206e8f2946; README — fdfdd7ab37bbc78eeb438897f12d05ebd639de69; static checker — c001976cca4e243d762e4fc3274d3f0cc6556890; checker tests — 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview workflow — 58b1bb968aa8e6a2ae824079046e5968a140ab16. These cover a static metadata-only preview and static source checks, not browser automation or execution.
- WP-07 device readiness audit — 656242a9f4859fb0f307fb70daa4a8931dc2f0ef; Issue #1 executable-host audit — 75b23d57142bc9e4dce1211c5a1d441771bb2802. Both identify the absence of an executable PocketCode host in the audited branch and no current device/browser acceptance.

## WP-09 requirement crosswalk

| Boundary | Existing design | Missing proof |
|---|---|---|
| Origin isolation | Authenticated app origin separated from an opaque/sandboxed or separate registrable execution origin; no allow-same-origin; no shared cookies, private APIs or credentials | No origin selected/deployed, no response-header capture, no cookie/API inventory, no cross-origin or sibling-origin test |
| CSP and assets | Deny-by-default frame and worker CSP; immutable same-origin runtime assets only; worker needs its own response CSP; no CORS-as-egress-control | No actual frame/worker headers, asset digest set, CSP browser observation or no-egress sink evidence |
| Pyodide capabilities | 314.0.7 source audit identifies js/pyodide_js/FS/FFI/package-loader retained capabilities; attenuation hypothesis remains experimental | No complete object-capability inventory, adversarial re-import/re-registration test, JS eval reachability proof or safe maintained bootstrap |
| Worker control channel | 314.0.5 red-team flags default Worker message spoofing; private MessageChannel in trusted closure is proposed | No implementation proving port/callback is unreachable to guest, tamper-resistant, correctly attempt-bound or safe under worker-global mutation |
| Resource and termination | Disposable worker and parent terminate action can improve responsiveness | No hard CPU/memory/disk quota; page suspension weakens timer/deadline guarantees; worker terminate invocation is not OS process exit or complete cleanup proof |
| Storage and repeat runs | Fresh in-memory filesystem proposed; avoid IDBFS/OPFS/service worker in first proof; explicit artifact-state vocabulary | No implemented per-run filesystem, cross-run/cache isolation, storage eviction/restart recovery, integrity read-back or export evidence |
| Input/output and messages | Run/attempt/nonce/sequence binding; bounded message count, payload, output and event rate; reject stale/duplicate/forged messages | No protocol implementation, fuzz/adversarial tests, measured bounds or byte-level artifact verification |
| Device/browser compatibility | Exact iOS Safari/Home Screen PWA contexts and Android contexts must be tested separately | No supported-device matrix run, browser version evidence, background/foreground test or device acceptance |

## Important reconciliation and claim boundaries

1. **Pyodide version drift:** the capability audit is pinned to 314.0.7; the worker-channel red-team is pinned to 314.0.5 because that was the version in the earlier owner-reported third-party app. Do not merge these as one runtime build or infer installed PocketCode behavior. Pyodios remains third-party, partial and INCONCLUSIVE per Unit 128.
2. **Origin designs are candidates, not a decision:** GitHub Pages project paths do not create separate origins when scheme/host/port match. The opaque-origin iframe protocol and separate registrable execution-domain proposal must be evaluated as distinct options; a repository path, obscure database name or service-worker scope is not isolation.
3. **CSP compatibility is a gate:** Pyodide 314.0.7's upstream restrictive-CSP test is marked expected-fail on Safari due to wasm-unsafe-eval support. Do not add unsafe-eval to force compatibility. If the exact target Safari cannot satisfy the required CSP, mark that browser/runtime pairing unsupported for this posture.
4. **A private MessagePort is not magic authentication:** it only helps if guest code cannot obtain or mutate the private port/sender capability and the parent ignores default Worker messages for terminal decisions. Verify closure capture, global enumeration, prototype mutation, forged terminal messages, stale sequence and worker crash before trusting it.
5. **Browser lifecycle is not provider lifecycle:** iOS may suspend a page and throttle timers. A missing message, closed page or parent unavailable at deadline remains UNKNOWN/INCOMPLETE. Worker.terminate invocation is a controller action, not proof of process-tree emptiness, durable receipt commit, artifact integrity or cleanup.
6. **Storage labels must remain exact:** a successful IndexedDB/OPFS write is not integrity-verified, durable, exported or client-acknowledged. Storage estimates/persist grants are not reserved quota or backup. No retention duration or storage technology is selected.

## Canonical and gate disposition

The backlog's proposed traceability associates browser proof with LOOP-01/02/03/05/07/08/09/10/11/12 and CASE-01..10, CASE-14 and CASE-15 where applicable. This audit does not authorize new IDs or remapping. LOOP-12 isolation, LOOP-05 timeout/cancel, LOOP-07 output bounds, LOOP-10 artifacts and LOOP-14 $0 constraints remain unproven for an actual runner. CASE-04 remains INCOMPLETE / timed_out absent trusted deadline/termination evidence.

Dependencies remain: explicit owner-approved execution boundary/origin; pinned Pyodide asset set and bootstrap; exact CSP/headers; authenticated app/guest separation; trusted message protocol; no-credential/no-egress policy; fresh per-run filesystem; bounded output/artifact contract; exact target browser/device; and separately authorized synthetic test harness plus controlled egress sink. No owner choice, runtime selection, implementation or test authorization is inferred.

## Required next sequence

1. Resolve whether the product requirement is a trusted-code convenience runner only or an arbitrary-untrusted-code boundary; do not let a successful attenuation experiment imply the latter.
2. Select neither origin nor runtime until the owner-approved $0 and security gate identifies an eligible candidate. Keep the opaque-origin and separate registrable-domain alternatives explicit.
3. Build a version-pinned threat/capability inventory across the full bootstrap, Python globals, FFI, worker globals, storage, caches, callbacks, ports and wrapper objects. Resolve 314.0.5 versus 314.0.7 by exact target build evidence.
4. Before any browser test, define the CSP/header and message-channel harness, synthetic fixtures, no-egress sink, payload/rate caps, crash/termination observations and stop conditions. Do not use unsafe-eval.
5. Only after explicit authorization, test capability reachability, forged messages, egress, storage/cross-run isolation, interruption, foreground/background lifecycle, bounded outputs and artifact read-back. Record raw evidence with exact build, browser/device, headers and hashes.
6. Keep source review, model/fake, desktop browser, iOS Safari tab, installed PWA, WKWebView, Android browser/PWA and native/provider evidence as separate lanes.

## Final disposition

**WP-09 remains BLOCKED / SPECIFIED ONLY / NOT IMPLEMENTED / NOT RUN.** No browser runtime, host, origin, framework or storage choice made. No code/tests, browser/device interaction, build, deployment, installation, provider workload, account or spend occurred. Issue #1 remains OPEN with seven acceptance criteria unchecked.

**Next:** Unit 131 — refresh queue and perform a focused WP-09 protocol-consistency audit of the opaque-origin/private-MessagePort contract against the Pyodide 314.0.5/314.0.7 source findings and canonical termination semantics. No implementation or execution without separate authorization.
