# Unit 395 — document.forms boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.forms`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize walking the document's form collection.

`document.forms` is the live list of `<form>` elements. Script can index it and read control values, including a textarea inside a form. The preview's editor is a textarea. This unit is about the collection, not about whether a future form tag should be added.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.forms` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.forms` pattern. The checker requires the textarea and the file input by id. It does not name the forms collection.
2. The test module has no `document.forms` fixture. Not a test run.
3. The preview script does not read `document.forms`. It uses `getElementById` for the controls it already has.
4. `SECURITY.md` does not define a form-collection policy.

**VERIFIED:** no `document.forms` guard, fixture, script use, or SECURITY policy was found.

**INFERRED:** a future `document.forms[0]` read in inline script is not covered by a forms-collection prohibition. The id checks can still fail if required elements disappear from the file. No claim covers `document.elements` or a named form's `.submit()`, which were not this identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.forms` and the controls reached through it. A form collection is another way to reach the draft textarea and the file input without using the ids the checker looks for. Submitting a form would also navigate or POST. The current script does not do that. A DOM collection is not a second channel for reading the draft.

`document.forms` stays outside Slice 1 as a scripted access path. A future proposal must separately name which form, whether it may be submitted, and how the draft stays out of a request. Do not treat the id checks as this collection.

Upstream specification and browser support were **NOT RESEARCHED**.

## M395-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.forms`.
- Add an inert fixture that indexes `document.forms` and does not remove the required element ids.
- Keep a positive control that the existing `getElementById` calls remain allowed.
- State that lexical checks do not cover `.submit()` unless that unit is added, and do not cover indirect paths.

M395-01 does not authorize checker or test edits, form submission, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.forms` absence.
- **INFERRED:** no forms-collection direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, form, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M395-01 remains owner-gated.

**Unit 395 result:** a distinct `document.forms` boundary is documented. Do not implement M395-01 without owner approval.
