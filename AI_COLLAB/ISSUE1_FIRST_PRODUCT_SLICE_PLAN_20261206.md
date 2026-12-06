# Unit 73 — implementation-ready first product slice

**Date:** 2026-12-06  
**Status:** Owner-reviewable plan; no product code, tests, runtime or host changed.  
**Starting HEAD:** `4714820ad332cf9b4bd648df3e0194a9bb5f1c16`.

## Decision

Stop broad research loops unless a concrete blocker or changed evidence appears. Move toward implementation in small, verifiable slices. First build a **real mobile task-intake interface**, not a pretend Python runner.

The audited branch has a static simulation and Python models, but no executable PocketCode host, run API or runtime adapter. Existing models are not a host. The current Pages preview is already an owner-approved no-spend preview; this plan selects no framework, runtime, provider, database, transport, storage engine, account or paid service.

## Slice 1 — task intake and honest execution boundary

Build on dependency-free `prototypes/mobile-runner/index.html`; introduce no framework or build system.

### User-visible behavior

1. **Start task:** one obvious “New task” workspace, optimized for phone width and touch.
2. **Source input:** editable code area for explicit paste or typing. No clipboard polling or automatic capture.
3. **Input files:** user-initiated picker for individually selected text/CSV fixtures; show filename and byte size; reject unsupported/oversized selections using visible prototype limits. Do not upload, persist or execute file contents.
4. **Review:** show source and selected-file inventory before any hypothetical submission.
5. **Execution boundary:** show “Execution unavailable in this preview” and keep Run disabled. Browser display, sample fixtures and an enabled button must never imply Python ran.
6. **Result education:** retain clearly marked simulated success, syntax/runtime failure and incomplete examples. Every sample remains visibly SIMULATED; never attach a fake live ExecutionId or real artifact.
7. **Handoff:** selectable sample report and copy fallback, labelled as an example rather than a receipt from user code.
8. **Correction preparation:** allow editing the draft after viewing an example, but do not claim a new execution attempt or immutable history until a real host exists.

This provides a usable, testable input/review experience and exposes the product boundary honestly. It does **not** satisfy Issue #1 execution, artifact, isolation or real-host criteria.

### Slice 1 acceptance

- Works at narrow phone viewport without horizontal page scrolling.
- Keyboard/screen-reader labels for editor, file picker, selected-file list and actions.
- Source editable and retained only in current page session; no hidden persistence or network transfer.
- File selection explicit; exact names/sizes shown; unsupported files rejected clearly.
- Run unavailable; cannot create success, run ID, output file or execution report.
- Sample states/reports explicitly simulated in visible UI and accessible text.
- Copy failure leaves report selectable.
- Empty/reset state and invalid/oversize selection understandable.
- Static source checks cover controls and honesty labels. Browser/device/accessibility behavior remains NOT RUN until observed.

## Later slices — gated, not bundled

| Slice | Scope | Unlock condition |
|---|---|---|
| 2 — local draft persistence | Save/reopen drafts and file metadata/content | Owner approves storage boundary and retention/deletion; no sensitive content by default |
| 3 — execution adapter | One bounded real Python task and authoritative lifecycle/receipt | D-004 architecture decision; exact $0 path verified; externally enforced boundary appropriate to intended code; explicit authorization |
| 4 — artifact/report | Real output bytes, integrity/read-back, bounded report and copy | Host proves attempt binding, safe file handling, truthful terminal evidence and release authorization |
| 5 — correction/recovery | Preserve prior receipt; correction creates distinct attempt; recover without rerun | Durable identity/recovery semantics and tests |
| 6 — public/untrusted readiness | Isolation, secret separation, default-deny egress, quotas, termination, cleanup, retention and abuse response | Independent evidence and security review; never inferred from WASM, UI timeout or model tests |

Do not start slices 2–6 by assumption. Never execute user code on the app server or developer workstation to avoid hosting costs. Stock browser/WASM execution is not a security boundary for arbitrary untrusted code.

## Issue #1 mapping

Slice 1 contributes limited evidence toward LOOP-01 input UX and LOOP-02/08 presentation only. It does not check off any of Issue #1's seven criteria or prove CASE-01..16, LOOP-03..07 or LOOP-09..14. S/M/P/R remains a future host test; timeout/cancel and security probes remain separately gated. Preserve the existing Pyodios artifact; do not rerun it.

## Owner approval required before implementation

The direction to focus on building is clear. To respect the existing change boundary, confirm this bounded source/test change:

- **Slice 1 only:** edit `prototypes/mobile-runner/index.html`, its README and `scripts/check_mobile_prototype.py` plus focused tests as needed; keep it dependency-free, static, simulation-only and no-network/no-storage/no-execution.
- **Preview workflow:** no deployment or Actions run unless separately requested; inspect triggers before any push that could deploy.
- **Excluded:** runtime, provider, API, framework, database, transport, storage choice, account, installation, billing, workload, user-code execution, public endpoint, device action and PR #2/#3/#4 changes.

If Slice 1 is not approved, remain documentation-only. Slice 1 approval does not authorize later slices.

## Next unit

Unit 74: obtain/record the bounded Slice 1 decision. If approved, implement only the authorized static task-intake UI and source checks; if not, no source edits. Do not reopen broad competitor or T8 research absent new evidence.
