# Unit 411 — DOMParser boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not construct or use `DOMParser`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize parsing HTML or XML strings into documents.

`new DOMParser().parseFromString(string, type)` parses a string as HTML or XML and returns a Document. It is the classic parser distinct from U410 `parseHTMLUnsafe` and from U405 `setHTMLUnsafe`. The checker's `innerHTML` / `document.write` bans do not match the spelling `DOMParser`. MIME-type variants were not a separate scan.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`DOMParser` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `DOMParser` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`.
2. The test module has no DOMParser fixture. Not a test run.
3. The preview does not parse HTML or XML from a string. Filenames use `textContent`.
4. `SECURITY.md` does not define a DOMParser policy.

**VERIFIED:** no DOMParser guard, fixture, preview use, or SECURITY policy was found. Classic HTML-sink bans exist and do not spell this constructor.

**INFERRED:** a future `new DOMParser().parseFromString(...)` call in inline script is not covered by the `innerHTML` ban. No claim covers `parseHTMLUnsafe` unless that unit is considered, or indirect paths.

## Boundary and threat considerations

The relevant surface is parsing a string into a Document. The browser builds real nodes from the string. That is an HTML/XML injection sink with a different name from `innerHTML`. The preview's boundary text and controls are supposed to stay the nodes in the file. A classic parser is not permission to create documents from untrusted strings, and it is not covered by a ban that only names the old sinks.

`DOMParser` stays outside Slice 1. A future proposal must separately name the string source and why document parsing would be required. Do not treat the `innerHTML` ban, U405, or U410 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M411-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `DOMParser` that does not rely on the `innerHTML` spelling.
- Add an inert fixture that constructs `DOMParser` and does not assign `innerHTML`.
- Keep the existing sink bans. Keep a positive control that `textContent` filename rendering remains allowed.
- State that lexical checks do not cover `parseHTMLUnsafe` unless that unit is added, and do not cover indirect paths.

M411-01 does not authorize checker or test edits, string parsing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `DOMParser` absence; classic sink bans exist and do not contain this name.
- **INFERRED:** no DOMParser-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, parser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M411-01 remains owner-gated.

**Unit 411 result:** a distinct `DOMParser` boundary is documented. Do not implement M411-01 without owner approval.
