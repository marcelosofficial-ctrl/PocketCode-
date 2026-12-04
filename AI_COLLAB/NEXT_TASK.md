# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Issue #1 deterministic interoperability test specification

Created/indexed `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md` (1,087 words; source commit `38d5740288fd4d9667c285694e1c940910467e68`; index commit `a2d776b58aa44f2a5d7c82d69b187474786c94aa`). Defines five prerequisite contract decisions and nine ordered future model-test cases: canonical manifest vectors/versioning; reservation binding; redelivery versus user rerun; correction lineage; reverse completion/current-view isolation; required manifest receipt binding; exact report-payload publication; format-1 golden compatibility; artifact/attempt association. Names source seams and preserves existing coverage. Adapter/host-only proof is explicitly separate. Design only, NOT IMPLEMENTED / NOT RUN.

## Next unit

Unit 20: prepare a concise owner-decision register and dependency map for unresolved contract prerequisites from Units 17–19: manifest canonicalization/version fields, attempt/correction authority, current-attempt projection, report payload/key semantics and artifact provenance. For each, record exact decision needed, downstream tests blocked, compatibility risk and safe no-decision default (remain BLOCKED/UNKNOWN). Do not make owner decisions, freeze schema, implement or edit tests, migrate reports, select host/provider/runtime/storage/transport, or perform live proof. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. Issue #1 remains OPEN.
