# NEXT TASK — PocketCode

Updated 2026-12-09 after Unit 202. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–202 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–202 refreshed the exact-head G2 inventory: helper/scalar gaps, projection shapes, journal/receipt/outbox guards, public snapshots, dispatch/checker boundaries, browser persistence, report/publication formatting, coordinator observation leases and outbox terminal transitions and mobile-preview navigation, form-submission and external-resource-loading egress. M135–M202 remain owner-gated proposals only; no G2 source/test edits or runs. WP-09 BLOCKED; Issue #1 OPEN with seven unchecked criteria. Unit 192 reconciled U143's report_fields test gap: dedicated wrapper tests existed before U143, covering output shape, source exclusion and changed-source behavior; exact digest equivalence and ManifestRejected propagation remain unasserted. Unit 193 audited optional request-manifest digest validation and receipt revision-key replay binding. Unit 194 audited File System Access write APIs omitted from the mobile-preview inline-script guard; current preview has none. M194-01 proposes narrow save/directory picker mutation fixtures. Unit 195 audited native Web Share API egress; direct navigator.share() is not covered by the checker, while the current preview has no share call. M195-01 proposes text/file-share mutation fixtures; the OS share sheet is user-mediated but still an outbound path. Both proposals remain owner-gated. Unit 196 audited cross-context postMessage egress; M196-01 proposes parent/opener/port mutation fixtures. Unit 197 audited computed-property invocation bypasses for fetch, sendBeacon, clipboard-read and document.write patterns; M197-01 proposes bracket-notation mutation fixtures. Both owner-gated; no edits/runs. Unit 198 audited aliased references to forbidden APIs: assignments and receiver-bound aliases evade invocation-specific regexes; M198-01 proposes alias mutation fixtures. U199 audited executable inline HTML event-handler attributes outside the checker’s script-block scan; current preview and focused tests have no such attributes/fixtures. M199-01 proposes rejecting inline handlers; owner-gated, no edits/runs. U200 audited iframe srcdoc nested-document markup: checker’s iframe predicate requires src/href and does not reject srcdoc; no srcdoc in checker/tests/current preview. M200-01 proposes inert encoded-srcdoc fixtures and remains owner-gated. No source/test edits or runs. Next Unit 203: refresh queue and inspect a distinct unreviewed boundary.

## Units 174–175 — checker and dispatch guards

U174 found indirect mutation forms outside the sample-handoff checker (Object.assign/Reflect.set/setRangeText); U175 found missing truthy-nonboolean rejection cases for literal-True dispatch authority gates. M174–175 remain owner-gated; no edits/runs.

## Unit 179 — EventJournal.advance_fence identity and rejection atomicity

Audit: `CHATGPT_G2_EVENT_JOURNAL_ADVANCE_FENCE_IDENTITY_AUDIT_20261208.md`. Exact pins: `event_journal.py` e64d18be2821a595fa417c1d61a15e6d7674cb8b; `test_event_journal.py` d30d95e2b9ea0e994f286903777f9bde17d07300. The helper validates nonblank string effect/attempt IDs and a positive non-boolean integer fence before key lookup/update. Tests cover repeated/zero/bool/string fence rejection but not invalid identities or post-rejection fence preservation. M179-01 proposes targeted identity and rejection-atomicity regressions. No source/test edits or tests run; G2 implementation remains unauthorized.


## Unit 180 — mobile preview History API session-state persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_HISTORY_STATE_PERSISTENCE_GUARD_AUDIT_20261208.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. The checker has no `history.pushState`/`replaceState` persistence pattern and its focused test injects only localStorage; current HTML has neither API. M180-01 proposes two inline-script mutation regressions. Source/test/HTML unchanged; no checker/test/CI/browser/device runs; G2 remains unauthorized.

## Unit 178 — mobile preview window.name persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_WINDOW_NAME_PERSISTENCE_GUARD_AUDIT_20261208.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. `FORBIDDEN_SCRIPT` and its focused persistence fixture omit `window.name`; current HTML has no such reference. Same-origin reload can retain this browsing-context string, so a future write could violate the page-session-only disclosure. M178-01 proposes one direct-write mutation regression; no source/test/HTML edits or checker/test/CI/browser/device runs. G2 implementation remains unauthorized.

## Slice 1/ — approved scope and behavior

The owner approved bounded source/test changes for a dependency-free, static, phone-first task-intake preview. It provides:
- Editable Python draft with illustrative starter text only; 65,536 UTF-16 code-unit limit.
- Explicit user-selected `.txt`/`.csv` filename-extension checks only; MIME labels and file contents are not inspected or read.
- Metadata-only inventory of filename and exact byte size; selected files are not attached to source or available to Python.
- Combined limits: five entries, 256 KiB per file and 1 MiB total. Re-selecting intentionally adds another entry.
- Named semantic list with a visible heading; empty placeholder and populated rows are list items. The list itself is not a live region. One polite/atomic task-status region announces chooser outcomes; copy feedback uses a separate polite/atomic region.
- Permanently disabled Run and fixed generic selectable/copyable example handoff unrelated to current draft.
- Source and selected-file metadata exist in page memory only; reload/leave discards them.

No Python execution, file-content reads, upload, network, persistence, fake IDs/results/artifacts, runtime/provider/framework/API/storage/transport/host choice, deployment, Actions run, spend or device action is part of Slice 1. Later slices require separate owner decisions.

## Historical architecture and evidence (Units 53–72)

T7/T8 source and evidence reconciliation is recorded in INDEX and historical checkpoints. D-INT-04 remains open; T7 BLOCKED; T8 bytes NOT CAPTURED and golden acceptance BLOCKED. No runtime/host choice inferred.

## Durable gates and safety boundaries

- Issue #1 OPEN: “MVP gate: prove a safe Python run-and-inspect workflow”; all seven acceptance criteria unchecked. This preview does not establish an executable PocketCode host/runtime adapter.
- $0 only. No paid accounts, trials, billing, provider workloads, public execution endpoint or spend.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. PR #2/#3/#4 remain untouched.
- Static source assertions are not browser, runtime, accessibility or security proof. No CI/test/device/host/deployment/security-proof claim without exact evidence.

## Slice 1 implementation history (Units 97–120)

Completed static-preview accessibility, metadata-only inventory, picker lifecycle, validation atomicity, copy/status separation, draft/inventory isolation and focus arbitration. Detailed historical commits and regression counts remain in Git history; no browser/device/runtime proof is implied. Slice 1 scope and limits above remain authoritative.


## Owner research authorization

Public web searches are pre-authorized whenever useful; no further permission request is needed. This does not authorize spend, account creation, provider workloads, external submissions or private-data disclosure. Repository state must still be read and changed through GitHub.


## Units 181–193 — exact-head helper/checker audits

- U181–182: execution-projection signal and exit-provenance validation gaps.
- U183–184: report duration finite-value policy and notes-truncation visibility; both remain owner decisions.
- U185–187: publication destination/time guards, coordinator observation leases and outbox terminal transitions.
- U188–191: mobile-preview navigation, form submission, declarative navigation and external-resource loading checker gaps.
- U192: reconciled U143 report_fields audit; sibling wrapper tests predated the original review.
- U193: audited optional request-manifest digest validation and inclusion in receipt fingerprints. Existing tests cover omission, valid binding, changed-source fingerprint and one malformed string; missing cases are malformed-shape/no-mutation matrix and same-revision digest replay/conflict. Audit: CHATGPT_G2_REQUEST_MANIFEST_RECEIPT_BINDING_REPLAY_AUDIT_20261209.md.

M181–M197 remain owner-gated proposals. No G2 source/test edits or test/CI/browser/device runs. Implementation remains unauthorized.

## Unit 195 — mobile preview Web Share API egress guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_WEB_SHARE_EGRESS_GUARD_AUDIT_20261209.md`. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. The checker omits `navigator.share(`; current preview and tests contain no share API. M195-01 proposes text/file-share mutation fixtures. OS share sheet is user-mediated but still an outbound data path. No edits/runs. Next U197.



## Unit 196 — cross-context messaging egress

Audit: `CHATGPT_G2_MOBILE_PREVIEW_CROSS_CONTEXT_MESSAGING_EGRESS_AUDIT_20261209.md`. Checker/tests/preview/security pins: c001976cca4e243d762e4fc3274d3f0cc6556890; 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; ea4715d92c53825e835a54dda21828206e8f2946; e4009c48bd474b1106e253ea25f1f2fb769f3d7a. No postMessage guard or current preview use. M196-01 proposes parent/opener/port fixtures; owner-gated. No edits/runs.

## Unit 197 — computed-property API guard audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_COMPUTED_PROPERTY_API_GUARD_AUDIT_20261209.md`. Pins unchanged: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. Literal bracket calls such as `window["fetch"](...)` evade invocation-specific regex shapes. M197-01 proposes four narrow mutation fixtures; owner-gated. No edits/runs. At that checkpoint, next was U198.


## Unit 198 — mobile preview aliased forbidden-API guard audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_ALIASED_API_GUARD_AUDIT_20261209.md`. Pins unchanged: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Invocation-specific patterns do not track function references through assignment, destructuring or `.bind()`; representative aliases for fetch, sendBeacon, clipboard read and document.write can evade them. Current preview has no such alias use. M198-01 proposes bounded mutation fixtures; owner-gated. No source/test edits or runs. Next U199.

## Unit 200 — iframe srcdoc nested-document audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_IFRAME_SRCDOC_NESTED_DOCUMENT_AUDIT_20261209.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. The iframe asset guard matches src/href only; srcdoc is not named or rejected. No srcdoc in checker/tests/current preview. M200-01 proposes inert nested-markup fixtures; owner-gated. No edits/runs. Next U201.

## Unit 201 — hyperlink ping egress audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_HYPERLINK_PING_EGRESS_AUDIT_20261209.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. No guard or test for HTML ping on anchors/areas; current preview contains neither. M201-01 proposes inert ping fixtures; owner-gated. No edits/runs. Next U202.


## Unit 202 — mobile preview worker-constructor guard audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_WORKER_CONSTRUCTOR_GUARD_AUDIT_20261209.md`. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Checker patterns match direct `Worker(`/`SharedWorker(` only; aliases, computed global properties and `Reflect.construct` forms can evade those constructor patterns. Tests/current preview contain no worker references. M202-01 proposes inert mutation fixtures; owner-gated. No edits/runs. Audit commit: 5d3ab58ebc61fdbc5232a43c94e11e0a24e849ec. Next U203.
