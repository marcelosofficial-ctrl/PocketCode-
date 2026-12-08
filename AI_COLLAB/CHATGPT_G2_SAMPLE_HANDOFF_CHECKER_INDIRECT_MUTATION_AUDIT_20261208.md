# G2 — fixed sample handoff checker indirect-mutation audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `cc5e19062a43126f45aa4282d8950538351b11a0`  
Status: DONE — exact-head source/test inventory only.

## Scope and exact pins

Unit 174 examines the public helper `check_sample_handoff(html: str) -> list[str]`, which statically checks that the illustrative handoff textarea remains fixed, read-only, isolated from task data, and copied/selected only through its dedicated actions. This is distinct from Units 135–173, which audited G2 report, receipt, journal, coordinator, outbox and release-grant helpers.

| File | Blob SHA |
|---|---|
| `scripts/check_sample_handoff.py` | `9468e650f5f26562b8c4f11e3002d608193e0c24` |
| `scripts/test_check_sample_handoff.py` | `ca80450e18f8f0137ee2834bd1f3287cc2ee29b9` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |

## Current checker behavior

The helper requires exactly one textarea with id `sampleReport`, the exact `EXPECTED_SAMPLE` literal and native `readonly`. It inspects inline script bodies, expects exactly two sample-textarea lookups, and requires one auditable Copy and Select click handler. The Copy handler must copy exactly `sample.value`, avoid task/file state and transmission APIs, and not directly assign the sample's value/text content. The Select handler must bind to the fixed textarea, focus/select it, avoid task/file state and transmission APIs, and not directly assign its content.

A global regex also rejects direct assignments through `sample` or a direct `getElementById("sampleReport")` expression. A second pass catches a simple local alias declared as `const|let|var alias = sample` when that alias is directly assigned. The actual HTML currently has one inline script and the fixed static sample; this is a source inspection, not browser execution.

## Existing focused coverage

The test module has 12 test methods: one baseline acceptance and 11 mutation/rejection cases. They cover changed sample text, direct assignment from the editor, changing or augmenting the clipboard payload, reading draft/file state in either action, submission/dispatch, direct DOM assignment, Select-handler mutation, and mutation through a simple local alias. The adjacent mobile-prototype checker suite also contains separate sample isolation assertions, but it does not replace direct coverage of indirect value-write forms in this helper.

## Gap and proposed delta — M174-01 (owner-gated)

The checker recognizes assignment syntax, not all DOM operations that can change a textarea's live `value`. For example, adding `Object.assign(sample, {value: editor.value})`, `Reflect.set(sample, "value", editor.value)`, or `sample.setRangeText(editor.value)` inside an otherwise accepted Copy/Select handler does not match the direct-assignment regex or the simple `alias = sample` assignment check. These are concrete static-analysis blind spots inferred from the inspected patterns and JavaScript property/method semantics; no mutation fixture was executed.

Proposed focused mutation tests should insert each indirect write into the Copy and/or Select handler and require rejection, while retaining the unchanged baseline and existing direct-write controls. A follow-up implementation could use a narrowly defined handler allowlist or additional conservative patterns, but must avoid claiming complete JavaScript parsing from regex checks. Keep the invariant narrow: the fixed sample must not be programmatically populated or modified, and its only permitted uses remain exact copy and explicit focus/selection.

No new runtime policy or product behavior is needed. G2 source/test changes remain unauthorized; M174-01 is a test-design proposal, not permission to edit either helper or tests.

## Verification and boundaries

- **VERIFIED:** active branch HEAD and exact checker, test and HTML blob pins fetched from GitHub.
- **VERIFIED:** helper and focused test bodies inspected; 12 test methods counted statically; actual page has one inline script and the fixed sample textarea.
- **INFERRED:** the three indirect-write examples bypass the current regex predicates; no runtime reproduction was performed.
- **PROPOSED / OWNER-GATED:** M174-01.
- **NOT RUN:** Python tests, CI, JavaScript execution, browser, accessibility, runtime, integration, provider, host, device or canonical acceptance.
- **NONE:** source/test/HTML edits; G2 implementation remains unauthorized.

The workflow defines an exact-head full-suite job, but no Actions run was requested or observed for this documentation-only unit. Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED. The static checker is not proof of browser/runtime behavior or an adversarially complete JavaScript parser.

## Resume

Unit 174 DONE. Next: Unit 175, continue exact-head public-helper inventory without duplicating M135–M174. Refresh branch, continuity files and Issue #1 before selecting a distinct uncovered gap.
