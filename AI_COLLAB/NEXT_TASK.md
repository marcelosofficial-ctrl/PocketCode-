# NEXT TASK — PocketCode

Updated 2026-12-11 after Unit 216. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Refresh live HEAD before work.

## Current state

Units 90–216 are DONE. Units 121–132 audited WP-00–WP-09; host, trust, durability, device and runtime gates remain blocked by owner decisions/evidence. Units 134–216 are source-pinned G2 audits. M135–M216 remain owner-gated; no G2 source/test edits or runs. Issue #1 is OPEN (seven unchecked criteria); WP-09 is BLOCKED. Historical model/CI evidence is SHA-bound, not current adapter/browser/device/production acceptance. See INDEX.md and CHECKPOINT.md.

## Recent mobile-preview audit sequence

- U210 geolocation; U211 inbound cross-context messages; U212 camera/microphone/screen capture and media-device enumeration; U213 Bluetooth/USB/Serial/HID local-peripheral access; U214 direct Notifications API permission and non-persistent system-notification display; U215 Web NFC scan/write/makeReadOnly capability; U216 device motion/orientation and Generic Sensor readings.
- Each audit found no dedicated guard/fixture for its scoped API family and no current-preview use; proposals M210–M216 remain owner-gated. U214 excludes service-worker persistent notifications/Push API and alias/computed forms. U215 excludes NFC hardware interaction; it proposes only inert source fixtures, with aliases/computed forms out of scope. U216 excludes other sensor families and alias/computed forms.
- Checker/test/preview/SECURITY pins and limitations are in each audit. No tests/CI/browser/device runs are implied.

## Slice 1 — approved scope

Dependency-free static phone-first intake preview only: explicit source paste/edit; explicit .txt/.csv filename selection; metadata-only file inventory (five entries, 256 KiB each, 1 MiB total); no file-content reads/uploads; session-only draft; disabled Run; fixed generic sample handoff. No execution or service integration.

## Durable gates and constraints

- Issue #1 OPEN, seven acceptance criteria unchecked.
- $0 only; no paid accounts, trials, billing, provider workloads, public execution endpoint or spend.
- No runtime/provider/database/transport/storage/new host selection. GitHub Pages is a no-spend preview only.
- Preserve Pyodios artifact; do not rerun. D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. PR #2/#3/#4 untouched. No secrets/private data in public repo.
- Static checks are not browser/security/runtime proof. Do not claim unrun tests or CI.

Next: Unit 217 — refresh live queue and inspect a distinct, unreviewed boundary.
