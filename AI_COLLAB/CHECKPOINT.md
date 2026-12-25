# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-24 after T7.

## 2026-12-24 — T7 model-only derivation complete

Report: `AI_COLLAB/CHATGPT_ISSUE1_T7_MODEL_ONLY_DERIVATION_20261224.md`; report commit `461904771503a645046c1ff7f268a188a955a18c`. Reviewed starting HEAD `b7b4f53942ce9f77e91b71a859fa992fc2dd20a8`. T7-A..T7-J derive that a publication must bind the exact rendered payload (or its length+SHA-256) produced from an immutable receipt projection and format; same key + identical payload replays; changed payload/receipt revision/format conflicts per decided key scope; new key may copy without execution; no unselected source leaks. Current `format_report` accepts an arbitrary mapping; `publish_report` records an attempt without binding payload bytes or digest. Exact key scope and golden bytes remain UNKNOWN. No source/test edits; tests/CI NOT RUN. Issue #1 OPEN; T8 unauthorized; 4C deferred; U244 paused. **Next: T9 model-only extension.**

START_HERE and STATE updates follow in subsequent commits of this pass.

Previous T6 checkpoint remains valid for history.
