# WP-09 — Execution trust-model scope reconciliation

**Unit:** 132 | **Date:** 2026-12-07  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Disposition:** SOURCE-ONLY PRODUCT-SCOPE AUDIT. No owner decision, runtime/origin/host selection, implementation, test, browser/device action, build, deployment, provider activity or spend.

## Executive finding

The product sources do not support a binary choice between “trust all code” and “support arbitrary hostile code.” They establish three distinct concepts that must not be conflated:

1. **Untrusted input is the default.** User-submitted source, filenames, files, program output and AI-generated code must be treated as untrusted data at every parsing, rendering, storage and reporting boundary.
2. **The first MVP excludes unrestricted arbitrary-code execution.** The product spec proposes one supported runtime/task slice and explicitly excludes unrestricted arbitrary-code execution. That narrows product scope but does not make code harmless or make a browser worker a security boundary.
3. **Arbitrary adversarial-code containment is a separate capability.** If PocketCode eventually promises execution of arbitrary untrusted programs, it needs a separately supervised, externally constrained OS/VM boundary with demonstrated egress, resource, termination and cleanup controls. Stock Pyodide/WASM does not meet that claim on current evidence.

The current documents do **not** decide whether the first executable proof accepts only a fixed/allowlisted task, or lets users submit general Python scripts with explicit limitations. That scope boundary remains an owner decision before implementation or any security claim. This audit prepares the choice; it does not make it.

## Exact source pins

- Product specification: `PRODUCT_SPEC.md` — `524479c2b64e47d892de64ace617c84f9e452c59`.
- Proposed execution contract: `PRODUCT/EXECUTION_CONTRACT.md` — `128a00a9b2a335514814cab76fb5781fe8f9f858`.
- Product hypothesis card: `AI_COLLAB/PRODUCT_HYPOTHESIS_CARD_20261028.md` — `b98bfbc152323eba655aa4840a5a2f8f72cb8d3b`.
- Execution-path decision matrix: `AI_COLLAB/EXECUTION_PATH_DECISION_MATRIX_20261029.md` — `0cba74e0e3b24c9157ed91b83443151567efd146`.
- WP-09 browser-boundary audit (Unit 130): `AI_COLLAB/CHATGPT_WP09_BROWSER_EXECUTION_BOUNDARY_READINESS_AUDIT_20261207.md` — `99951f5d99963772b221904a2088d4dc7d147fd7`.
- WP-09 private-MessagePort audit (Unit 131): `AI_COLLAB/CHATGPT_WP09_PRIVATE_MESSAGEPORT_PROTOCOL_CONSISTENCY_AUDIT_20261207.md` — `63bd1812480a4b825d7f99c119c0a388268f55a0`.
- WP-09 backlog: `AI_COLLAB/IMPLEMENTATION_READINESS_BACKLOG_20261029.md` — `34880dced908b36780929a877c4f0febaec2925f`.

## Reconciliation

### Product promise versus security posture

The product specification's job-to-be-done is to run small programs from a phone and return genuine execution evidence. It also says to treat user code as untrusted, choose a demonstrable task-appropriate boundary and disclose unsupported capabilities. Its explicit non-goal is unrestricted arbitrary-code execution. The proposed execution contract reinforces that distinction: no arbitrary shell, arbitrary runtime images, unrestricted package installation or unrestricted network; credentials and privileged configuration stay outside execution; outbound networking defaults to disabled; and unsupported termination is a blocker for untrusted-code claims.

The product hypothesis narrows the initial moment to a small, concrete script and input file, while keeping execution location open. The path matrix separates learning from an existing iPhone comparator from choosing PocketCode's eventual production architecture. A successful local task does not prove production isolation; a failed local comparator does not prove a hosted service is necessary.

Therefore, “trusted-code convenience” must not be read as permission to trust code merely because a user or AI supplied it. A user review/consent step can establish intent, not technical containment. Likewise, “untrusted input” does not automatically mean the MVP must support arbitrary malicious programs. The product can narrow which tasks it accepts while preserving strict handling of all submitted data.

### Three candidate execution profiles

| Profile | Meaning | What can be claimed |
|---|---|---|
| **A. Fixed/allowlisted task proof** | Run one narrowly defined, synthetic task and its deliberate failure case; no arbitrary user-selected program or package installation | Can test the mobile run/inspect/report loop. Does not establish a general Python runner or hostile-code containment. |
| **B. User-submitted Python convenience** | User chooses/pastes a script and explicitly starts it in a local/browser runtime with clear permissions and limitations | May be a convenience for code the user elects to run. Must not claim the runtime safely contains malicious code, protects local data from the script, enforces hard CPU/memory limits or guarantees termination without proof. |
| **C. Arbitrary untrusted-code execution** | Treat any submitted program as potentially adversarial and promise containment from the user's app/device/data and other tenants | Requires a separately supervised OS/VM boundary, externally enforced quotas/egress, trusted lifecycle/termination, durable evidence and cleanup proof. WP-08/provider gates and the $0 constraint remain blockers; no candidate is selected. |

**Conservative research recommendation:** use Profile A as the next product-loop proof target because it is consistent with the fixed-task comparison and avoids silently promising a general runner. Keep Profile B as an explicitly separate convenience hypothesis. Do not pursue Profile C until an eligible externally constrained boundary and its cost/security gate are approved. These are recommendations, not owner decisions.

## Minimum invariants regardless of profile

- Treat source, files, filenames, stdout/stderr, diagnostics and generated artifacts as untrusted; safely bound and render them.
- Never expose PocketCode, AI-provider, Git, user or host credentials/private APIs to guest code.
- Default-deny network access for any code execution; a local browser origin or CORS policy alone is not an egress boundary.
- Do not infer hard CPU, memory, disk, wall-clock or process-tree limits from WebAssembly, a browser Worker, UI timers or a call to `terminate()`.
- Preserve unknown outcomes as UNKNOWN/INCOMPLETE; no guest message or printed success text is trusted terminal evidence.
- Keep artifact integrity/release separate from execution success.
- Describe the actual supported task, package, file, network, persistence and lifecycle limitations before execution.

## Owner decision still required

Before any runner implementation or security promise, the owner must select the first executable product scope:

- **A — fixed/allowlisted task only** for the first proof;
- **B — user-submitted Python convenience**, with explicit limitations and no hostile-code-sandbox claim; or
- **defer execution** until a suitable external boundary is available.

Profile C is not an equivalent low-cost checkbox; it is a distinct product/security capability requiring a separately approved boundary and evidence. No option is approved by this audit. The existing static Slice 1 remains unchanged and Run stays unavailable.

## Next proof sequence

1. Record the owner's chosen first executable scope; until then, keep runner implementation blocked.
2. If A is chosen, pin the exact fixed task, input fixtures, expected output bytes and failure case; keep its success limited to product-loop feasibility.
3. If B is chosen, document the user's explicit trust/permission model, data exposure, network policy, supported Python/package subset, resource limitations and interruption behavior; do not describe it as adversarial containment.
4. If C is required, first resolve a $0-compatible externally constrained OS/VM candidate and WP-08 proof dependencies; do not substitute browser-local Pyodide.
5. For every profile, preserve separate evidence lanes for source review, model/fake, desktop browser, iOS Safari tab, installed PWA, WKWebView, Android and provider/native execution.

**Final status:** scope clarified, product choice unresolved. WP-09 remains BLOCKED / NOT IMPLEMENTED / NOT RUN. No canonical LOOP/CASE/D/OD identifiers or acceptance criteria changed.
