# Unit 412 — createContextualFragment boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `createContextualFragment`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize parsing HTML into a document fragment.

`Range.createContextualFragment(html)` parses a string with the HTML parser and returns a `DocumentFragment`. It is distinct from U405 `setHTMLUnsafe`, U410 `parseHTMLUnsafe`, and U411 `DOMParser`. The `innerHTML` ban does not match this name. The fragment is not inserted until something appends it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`createContextualFragment` was re-scanned across those bytes on 2026-12-25. The checker contains `innerHTML`. It does not contain `createContextualFragment`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createContextualFragment` pattern.
2. The test module has no contextual-fragment fixture. Not a test run.
3. The preview does not create a Range or parse HTML into a fragment. It renders file rows with `textContent` and `replaceChildren`.
4. `SECURITY.md` does not define a contextual-fragment policy.

**VERIFIED:** no contextual-fragment guard, fixture, preview use, or SECURITY policy was found. `replaceChildren` is present and is a different method. It was not audited as absent.

**INFERRED:** a future `range.createContextualFragment(html)` call is not covered by the `innerHTML` ban or by U405, U410, or U411. A later `innerHTML` assignment can still trip that ban. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `createContextualFragment`. The parser builds real nodes from the string, in the context of the range's start. Those nodes can then be inserted without a second parse. The preview's file list is built from text, not from an HTML string. A fragment parser is not permission to turn a string into live nodes.

`createContextualFragment` stays outside Slice 1. A future proposal must separately name the string source and whether the fragment may be appended. Do not treat the `innerHTML` ban or U411 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M412-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createContextualFragment`.
- Add an inert fixture that calls it and does not assign `innerHTML` or call `DOMParser`.
- Keep the existing `innerHTML` ban. Keep a positive control that the current `textContent` row rendering remains allowed.
- State that lexical checks do not cover indirect paths.

M412-01 does not authorize checker or test edits, fragment parsing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createContextualFragment` absence; `innerHTML` ban exists.
- **INFERRED:** no contextual-fragment-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, parser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M412-01 remains owner-gated.

**Unit 412 result:** a distinct `createContextualFragment` boundary is documented. Do not implement M412-01 without owner approval.
