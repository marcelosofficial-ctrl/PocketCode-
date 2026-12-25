# Unit 264 — Sanitizer API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the HTML Sanitizer API. `Sanitizer` and `setHTML` are absent from the checker, tests, preview, and `SECURITY.md`. The checker does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`. Those bans block the classic HTML sinks. They are not a Sanitizer API policy, and they do not mean the preview parses untrusted HTML safely by sanitizing it. The preview does not parse HTML from the draft. This audit does not authorize `setHTML` or a sanitizer.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `Sanitizer` and `setHTML` were re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` includes `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`. It has no `Sanitizer` or `setHTML` pattern. `setHTML` does not match the `innerHTML` pattern.
2. The test module has no inspected `Sanitizer` or `setHTML` identifier and no fixture for `setHTML`, `Sanitizer.sanitize`, or a sanitizer config. Not a test run.
3. The preview assigns untrusted filenames with `textContent`. It does not call `setHTML` or construct a `Sanitizer`.
4. `SECURITY.md` does not define an HTML sanitizer allowlist or a `setHTML` policy.

**VERIFIED:** no Sanitizer API guard, fixture, preview use, or SECURITY policy was found. Classic HTML-sink bans exist and are different rules. Filename rendering uses `textContent`.

**INFERRED:** a future direct `element.setHTML(...)` or `new Sanitizer` in inline script is not covered by a sanitizer-specific prohibition. The existing `innerHTML` ban may still reject a mutation that also assigns `innerHTML`. No claim covers indirect paths, and no claim says a sanitizer would make draft HTML safe.

## Boundary and threat considerations

The relevant surface is `new Sanitizer(config)`, `Sanitizer.sanitizeFor`, and `Element.setHTML`. Those APIs parse HTML under a configuration. A configuration can still allow elements or attributes the preview never intended. Using a sanitizer would be a new HTML parser in a page whose contract is plain text. The current `textContent` path does not parse markup. A browser sanitizer is not an application decision to accept draft HTML.

This preview should keep plain-text rendering. The Sanitizer API stays outside Slice 1. A future proposal must separately name the allowlist, the sink, and why HTML would be required at all. Do not treat the `innerHTML` ban as either permission to sanitize or coverage of `setHTML`.

Upstream specification and browser support were **NOT RESEARCHED**.

## M264-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `setHTML` and `new Sanitizer`.
- Add inert fixtures for `setHTML` and a sanitizer config. Do not add a fixture that expects sanitizer output to be trusted.
- Keep the existing `innerHTML` bans and the `textContent` filename path as the positive control.
- State that lexical checks do not cover indirect paths.

M264-01 does not authorize checker or test edits, HTML parsing, a sanitizer, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Sanitizer` and `setHTML` absence; classic HTML-sink bans exist.
- **INFERRED:** no Sanitizer-API-specific direct guard. `setHTML` is not matched by the `innerHTML` pattern.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, sanitizer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M264-01 remains owner-gated.

**Unit 264 result:** a distinct Sanitizer API boundary is documented beside the existing HTML-sink bans. Do not implement M264-01 without owner approval.
