# Unit 275 — Topics API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Topics API. `browsingTopics` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading browsing topics.

`document.browsingTopics()` returns coarse interest topics the browser has inferred from the user's recent browsing. It is distinct from U267 Shared Storage and from U268 Protected Audience. Those units do not cover this call.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `browsingTopics` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `browsingTopics` pattern.
2. The test module has no topics fixture. Not a test run.
3. The preview does not call `document.browsingTopics` and does not branch its UI on an interest topic.
4. `SECURITY.md` does not define a topics or interest-profile policy.

**VERIFIED:** no Topics API guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `document.browsingTopics()` call in inline script is not covered by a topics-specific prohibition. Other predicates may still reject some mutations. No claim covers the `Sec-Browsing-Topics` request header, which a future host or `fetch` would send, or indirect paths. Direct `fetch(` is already a separate ban.

## Boundary and threat considerations

The relevant surface is `document.browsingTopics()`, which returns topic ids, taxonomy versions, and model versions. Those values describe the person's recent browsing, not the draft. Putting them in a task, a report, or a request would be a new profiling path. A browser privacy control is not an application decision to read topics.

Topics stay outside Slice 1. A future proposal must separately name who may observe a topic and whether any value may leave the page. Do not treat Shared Storage or Protected Audience as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M275-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `browsingTopics`.
- Add an inert fixture for `document.browsingTopics()`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a request header or indirect paths.

M275-01 does not authorize checker or test edits, topic reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `browsingTopics` absence in the four files.
- **INFERRED:** no Topics-specific direct guard. The request header was not scanned as a separate string.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, topics, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M275-01 remains owner-gated.

**Unit 275 result:** a distinct Topics API boundary is documented. Do not implement M275-01 without owner approval.
