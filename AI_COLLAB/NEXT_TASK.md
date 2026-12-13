# NEXT TASK — PocketCode

Updated 2026-12-12 during Unit 242. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Refresh live HEAD before continuing.

## Current state

Units 90–241 are DONE. Unit 242 Idle Detection API source audit report is committed; continuity updates are still in progress and U242 is NOT DONE until START_HERE, STATE, INDEX and CHECKPOINT are updated and final branch verification is complete. Units 121–132 audited WP-00–WP-09; host, trust, durability, device and runtime gates remain blocked by owner decisions/evidence. Units 134–242 are source-pinned G2 audits. M135–M242 remain owner-gated; no G2 source/test edits or runs. Issue #1 is OPEN (seven unchecked criteria); WP-09 is BLOCKED. Historical model/CI evidence is SHA-bound, not current adapter/browser/device/production acceptance. See INDEX.md and CHECKPOINT.md.

## U242 — Idle Detection API

Report: `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_IDLE_DETECTION_API_AUDIT_20261212.md`; report commit `c4b134c5102041167a15abd95bdd54e39f0398ac`. Reviewed starting HEAD: `e6c7d55ca1d4e55bace3828adc6c25522332cf1a`. Source pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No Idle Detection-specific checker guard, focused fixture, preview use or explicit SECURITY policy identified. M242-01 is owner-gated. No source/test/preview/SECURITY edits or runs; tests, CI, browser/device/runtime NOT RUN. U242 continuity work remains incomplete.

## Recent mobile-preview audit sequence

U210 geolocation; U211 inbound messages; U212 media/device access; U213 local peripherals; U214 Notifications; U215 NFC; U216 sensors; U217 Payment Request; U218 Wake Lock; U219 Vibration; U220 Gamepad; U221 WebXR; U222 WebGPU; U223 Web Audio; U224 media playback; U225 Web Speech; U226 print; U227 WebAuthn; U228 Web Locks; U229 StorageManager; U230 Permissions; U231 PushManager/PushSubscription; U232 Screen Orientation; U233 Fullscreen API; U234 Picture-in-Picture; U235 Media Session; U236 WebRTC data channels; U237 EventSource/SSE; U238 WebTransport; U239 WebSocket; U240 WebCodecs; U241 Battery Status; U242 Idle Detection. Per-unit audits record exact guards, fixtures and preview use; M210–M242 remain owner-gated; alias/computed/indirect forms and neighboring APIs remain separately scoped.

## Slice 1 — approved scope

Dependency-free static phone-first intake preview: explicit source paste/edit; explicit .txt/.csv selection; metadata-only file inventory (five entries, 256 KiB each, 1 MiB total); no file-content reads/uploads; session-only draft; disabled Run; fixed generic sample handoff. No execution or service integration.

## Durable gates

- Issue #1 OPEN; seven acceptance criteria unchecked.
- $0 only; no paid accounts/trials, billing, provider workloads, public execution endpoint or spend.
- No runtime/provider/database/transport/storage/new host selection. GitHub Pages is a no-spend preview only.
- Preserve Pyodios artifact; do not rerun. D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13. PR #2/#3/#4 untouched; no secrets/private data in public repo.
- Static checks are not browser/security/runtime proof. Never claim unrun tests or CI.

Next: finish U242 continuity updates and verify final branch head, changed paths, Issue #1 and unchanged gates. Only then mark U242 DONE and advance to U243.
