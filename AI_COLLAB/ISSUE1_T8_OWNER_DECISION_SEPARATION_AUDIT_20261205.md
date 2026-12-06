# Unit 72 — T8 owner-decision separation audit

**Date:** 2026-12-05  
**Status:** Source/document cross-check; no owner choice inferred; NOT RUN.  
**Starting HEAD:** `56451729e5b9bc3556108e40445f2ab0171a59f7`.

## Findings

Cross-check of the owner packet/register, interoperability contract and deterministic T8 spec found:

1. **Baseline:** A/B/C described freeze/versioned evolution/other but did not ask for the exact historical or active formatter target as an independent answer. Historical source pins are not rendered bytes.
2. **Version policy:** whether the chosen output is format 1 or incompatible additions require a new version was bundled with baseline choice. Active source emits `Request manifest:` under `Report format: 1`; this is not approval.
3. **Capture authorization:** separate permission was mentioned in prose, but the owner reply template did not ask for scoped yes/no/defer authorization.

## Correction

D-INT-04 now has three independent gates: **4A** exact baseline/output contract; **4B** format-version policy; **4C** explicit bounded golden-byte capture permission/refusal/deferment, naming revision, fixtures, environment, location and limits. The register and spec use the same dependency. Capture permission does not authorize implementation, migration, host/device work, deployment, accounts or spend. No answer was selected.

## Disposition and next direction

D-INT-04 remains OPEN. T7 remains BLOCKED on payload/projection/key semantics. T8 bytes remain NOT CAPTURED and golden acceptance BLOCKED until 4A/4B/4C are answered. Other D-INT decisions, T1–T7 dependencies, LOOP-01..14, CASE-01..16 and OD-01..13 are unchanged.

This closes the narrow wording audit; it does not justify another broad T8 research loop. Next: prepare the smallest no-spend MVP implementation slice from the existing first-run workflow and Issue #1 criteria. Do not select runtime/host/provider or edit product code/tests without explicit authorization. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
