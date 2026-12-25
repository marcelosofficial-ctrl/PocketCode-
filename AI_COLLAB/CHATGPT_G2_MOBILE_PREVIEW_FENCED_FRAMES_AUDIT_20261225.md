# Unit 274 — Fenced Frames boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use fenced frames. `fencedframe` is absent from the checker, tests, preview, and `SECURITY.md`. The checker rejects an `iframe`, `img`, or `link` that has a `src` or `href`. That rule does not match a `<fencedframe>` tag. This audit does not authorize a fenced frame.

A fenced frame loads another document but blocks the embedding page from reading that document, and blocks the inner page from reaching the embedder. It is the rendering surface often paired with a Protected Audience result. U268 covered `runAdAuction` only. It did not cover this element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | HTML asset check and `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `fencedframe` was re-scanned on 2026-12-25. The checker still contains the pattern `link|img|iframe` for elements that also have `src` or `href`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fencedframe` pattern. The separate HTML check matches `iframe`, not `fencedframe`, and only when `src` or `href` is present on `link`, `img`, or `iframe`.
2. The test module has no fenced-frame fixture. Not a test run.
3. The preview has no `fencedframe` and no `iframe`.
4. `SECURITY.md` does not define a fenced-frame or opaque-embed policy.

**VERIFIED:** no fenced-frame guard, fixture, preview use, or SECURITY policy was found. The iframe-with-src rule is a different rule and does not match the tag name `fencedframe`.

**INFERRED:** a future `<fencedframe src="...">` in the preview is not covered by the existing iframe check. An ordinary `<iframe src>` remains covered by that other rule. No claim covers a fenced frame created without the substring `fencedframe`.

## Boundary and threat considerations

The relevant surface is the `<fencedframe>` element, its `src` or config, and its opaque mode. Even though the embedder cannot read the inner DOM, the frame can still load remote content and display it inside the page. That conflicts with the preview's rule against externally loaded assets. Opacity is not the same as "no network" and it is not the same as "no third-party UI."

Fenced frames stay outside Slice 1. A future proposal must separately name the source, the mode, and why an opaque embed would be required. Do not treat the iframe rule or U268 as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M274-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fencedframe` on the HTML, not only in script text.
- Add an inert fixture for `<fencedframe src>`.
- Keep the existing iframe-with-src rejection. Keep a positive control that the current page, which has neither, remains allowed.
- State that lexical checks do not cover indirect paths.

M274-01 does not authorize checker or test edits, embeds, network loads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fencedframe` absence; iframe-with-src rule exists and names `iframe`, not `fencedframe`.
- **INFERRED:** no fenced-frame-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frame, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M274-01 remains owner-gated.

**Unit 274 result:** a distinct Fenced Frames boundary is documented. Do not implement M274-01 without owner approval.
