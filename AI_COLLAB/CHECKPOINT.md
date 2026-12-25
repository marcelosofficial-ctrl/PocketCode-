# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-24 after T6.

## 2026-12-24 — T6 model-only derivation complete

Report: `AI_COLLAB/CHATGPT_ISSUE1_T6_MODEL_ONLY_DERIVATION_20261224.md`; report commit `e897add8f0b4c952f45c5be59e0e4fe5bcb4e443`. Reviewed starting HEAD `9230ee714fb25a18ade67bfad8ac1696a5c28e90`. T6-A..T6-J derive that a receipt for an attempt must bind exactly the reserved manifest digest established at reservation; mismatch or missing rejects; exact replay is idempotent; a changed manifest cannot be introduced as a new revision for the same attempt. Existing `create_receipt` treats the digest as optional caller-supplied data and does not consult a reservation. Fake outbox stores opaque request_fingerprint/request_bytes, not a typed RequestManifest digest. Legacy omission compatibility is preserved until an explicit decision. Exact reserved-record format, atomicity, recovery and D-INT-01B canonical bytes remain UNKNOWN. No source/test edits; tests/CI NOT RUN. Issue #1 OPEN; T8 unauthorized; 4C deferred; U244 paused. **Next: T7 model-only derivation.**

START_HERE update commit: `ff2c332a9bb55e3beef631752ea42020a329ba13`. STATE update commit: `fd19af1916e1c3d24c6f4d48c017a4603404a23a`.

Previous T5 checkpoint remains valid; see prior sections for T1–T5 history.
