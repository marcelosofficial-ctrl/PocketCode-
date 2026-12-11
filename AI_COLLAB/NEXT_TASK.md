# NEXT TASK — PocketCode

Updated 2026-12-11 after Unit 213. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–213 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–213 refreshed the exact-head G2 inventory: helper/scalar gaps, projection shapes, journal/receipt/outbox guards, public snapshots, dispatch/checker boundaries, browser persistence, report/publication formatting, coordinator observation leases and outbox terminal transitions and mobile-preview navigation, form-submission and external-resource-loading egress. M135–M213 remain owner-gated proposals only; no G2 source/test edits or runs. WP-09 BLOCKED; Issue #1 OPEN with seven unchecked criteria. Unit 192 reconciled U143's report_fields test gap: dedicated wrapper tests existed before U143, covering output shape, source exclusion and changed-source behavior; exact digest equivalence and ManifestRejected propagation remain unasserted. Unit 193 audited optional request-manifest digest validation and receipt revision-key replay binding. Unit 194 audited File System Access write APIs omitted from the mobile-preview inline-script guard; current preview has none. M194-01 proposes narrow save/directory picker mutation fixtures. Unit 195 audited native Web Share API egress; direct navigator.share() is not covered by the checker, while the current preview has no share call. M195-01 proposes text/file-share mutation fixtures; the OS share sheet is user-mediated but still an outbound path. Both proposals remain owner-gated. Unit 196 audited cross-context postMessage egress; M196-01 proposes parent/opener/port mutation fixtures. Unit 197 audited computed-property invocation bypasses for fetch, sendBeacon, clipboard-read and document.write patterns; M197-01 proposes bracket-notation mutation fixtures. Both owner-gated; no edits/runs. Unit 198 audited aliased references to forbidden APIs: assignments and receiver-bound aliases evade invocation-specific regexes; M198-01 proposes alias mutation fixtures. U199 audited executable inline HTML event-handler attributes outside the checker’s script-block scan; current preview and focused tests have no such attributes/fixtures. M199-01 proposes rejecting inline handlers; owner-gated, no edits/runs. U200 audited iframe srcdoc nested-document markup: checker’s iframe predicate requires src/href and does not reject srcdoc; no srcdoc in checker/tests/current preview. M200-01 proposes inert encoded-srcdoc fixtures and remains owner-gated. No source/test edits or runs. Unit 204 covered dynamic DOM resource nodes and URL-bearing sinks. Unit 205 covered CSSOM stylesheet-rule and declaration mutation sinks not covered by static CSS or DOM-node checks; the current preview has no CSSOM mutation and focused tests have no CSSOM-specific fixtures. M205-01 proposes inert direct-call mutation cases and benign local-style positive controls; owner-gated, no edits or runs. Audit: CHATGPT_G2_MOBILE_PREVIEW_CSSOM_RESOURCE_LOADING_AUDIT_20261210.md. Next Unit 213: refresh queue and inspect a distinct unreviewed boundary.

## Units 174–175 — checker and dispatch guards

U174 found indirect mutation forms outside the sample-handoff checker (Object.assign/Reflect.set/setRangeText); U175 found missing truthy-nonboolean rejection cases for literal-True dispatch authority gates. M174–175 remain owner-gated; no edits/runs.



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


## G2 audit sequence through Unit 207

U181–187 audited projection provenance, report duration/truncation, publication validation, coordinator leases and outbox terminal transitions. U188–191 audited script navigation, form submission, declarative navigation and static external-resource loading. U192 reconciled the pre-existing report_fields wrapper tests; U193 audited receipt manifest-digest validation and replay binding. U194–203 covered browser file-write/share/messaging APIs, computed and aliased API calls, inline event-handler attributes, iframe srcdoc, hyperlink ping, worker constructors and StorageManager persistence requests.

**U204 — dynamic DOM resource loading:** audit `CHATGPT_G2_MOBILE_PREVIEW_DYNAMIC_DOM_RESOURCE_LOADING_AUDIT_20261210.md`. Checker `c001976cca4e243d762e4fc3274d3f0cc6556890`, tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`, preview `ea4715d92c53825e835a54dda21828206e8f2946`, SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Static external-resource markup and direct script-element creation are guarded, but other dynamically created resource nodes and URL-bearing property/attribute assignments are not. The current preview creates only div/span inventory nodes; 252 focused test methods contain no dynamic-resource fixture. M204-01 proposes inert resource-node/sink mutations plus div/span positive controls. Owner-gated; no source/test edits or runs.

**U205 — CSSOM resource mutation:** audit `CHATGPT_G2_MOBILE_PREVIEW_CSSOM_RESOURCE_LOADING_AUDIT_20261210.md`. Direct stylesheet `insertRule()` and resource-bearing CSS declaration writes are not covered by static CSS or DOM-node checks. The current preview has no CSSOM mutation; the 252-method focused suite has no CSSOM-specific fixture. M205-01 proposes inert direct-call cases and benign local-style positive controls. Owner-gated; no edits or runs.

**U206 — constructable stylesheet adoption:** audit `CHATGPT_G2_MOBILE_PREVIEW_CONSTRUCTABLE_STYLESHEET_ADOPTION_AUDIT_20261210.md`. Constructed sheets can be populated with resource-bearing CSS via `replaceSync()`/`replace()` and activated through document or shadow-root `adoptedStyleSheets`; these APIs are absent from the checker and preview, and no fixture exists in the 252-method suite. M206-01 proposes inert creation/replacement/adoption cases plus local-style positive controls. Owner-gated; no edits or runs.

**U207 — indirect forbidden-API invocation:** audit `CHATGPT_G2_MOBILE_PREVIEW_INDIRECT_API_INVOCATION_AUDIT_20261210.md`. Direct-call regexes for fetch, sendBeacon, clipboard-read and document.write do not recognize `.call()`, `.apply()` or `Reflect.apply()` invocation forms. The 252-method focused suite and current preview contain no such fixtures/use. M207-01 proposes inert mutation tests; owner-gated, no edits/runs.

**U208 — static module dependency loading:** audit `CHATGPT_G2_MOBILE_PREVIEW_STATIC_MODULE_IMPORT_AUDIT_20261210.md`. Static import/re-export declarations in inline module scripts are not specifically guarded; current preview has no module script. M208-01 owner-gated; no edits/runs.

**U209 — alternate clipboard writes:** audit `CHATGPT_G2_MOBILE_PREVIEW_ALTERNATE_CLIPBOARD_WRITE_AUDIT_20261210.md`. Clipboard.write()/execCommand("copy") lack explicit guards; current preview uses neither. M209-01 owner-gated; no edits/runs.

**U210 — geolocation access:** audit `CHATGPT_G2_MOBILE_PREVIEW_GEOLOCATION_ACCESS_AUDIT_20261210.md`. Checker/tests/preview/SECURITY contain no geolocation-specific guard or API reference; current preview does not request location. M210-01 proposes inert getCurrentPosition/watchPosition rejection fixtures; owner-gated, no edits/runs.

**U211 — inbound cross-context messages:** audit `CHATGPT_G2_MOBILE_PREVIEW_INBOUND_MESSAGE_RECEIVE_AUDIT_20261210.md`. The checker has no dedicated guard for message-event listeners or `onmessage` receivers; the 252-method suite has no receive fixture and the current preview has no receiver. This is distinct from U196 outbound sends and U210 geolocation. M211-01 proposes inert listener/handler mutation fixtures; owner-gated, no edits/runs.

**U212 — media capture and device enumeration:** audit `CHATGPT_G2_MOBILE_PREVIEW_MEDIA_CAPTURE_DEVICE_ACCESS_AUDIT_20261210.md`. The checker/tests/current preview/SECURITY contain no media-capture or device-enumeration references or explicit guard; the preview does not request camera, microphone, screen or media-device access. MDN documents permission/policy controls for the APIs; no silent permission bypass is claimed. M212-01 proposes source-only fixtures; owner-gated, no edits/runs.

**U213 — local peripheral access:** audit `CHATGPT_G2_MOBILE_PREVIEW_LOCAL_PERIPHERAL_ACCESS_AUDIT_20261211.md`. Web Bluetooth/USB/Serial/HID chooser and prior-grant enumeration methods are absent from the checker guard set and focused fixtures; current preview has no use. M213-01 proposes inert source-only fixtures; owner-gated, no edits/runs.

Next: Unit 214 — refresh the live queue and inspect a distinct unreviewed boundary.

M135–M212 remain owner-gated proposals; no G2 checker/test implementation or execution is authorized. WP-09 remains BLOCKED; Issue #1 remains OPEN with seven unchecked criteria. Preserve the $0, no-host-selection, no-provider-workload and no-PR-edit boundaries.
