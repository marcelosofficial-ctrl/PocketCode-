# Unit 268 — Protected Audience API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Protected Audience API. `runAdAuction` and `interestGroup` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize on-device ad auctions or interest-group membership.

Protected Audience lets a site join an interest group and later run an auction whose bidding logic executes in a restricted worklet. It is distinct from U267 Shared Storage, even though both are Privacy Sandbox surfaces, and from ordinary `fetch(`, which the checker already forbids.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. Identifiers were re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `runAdAuction`, `interestGroup`, or `joinAdInterestGroup` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no inspected auction identifier and no fixture for joining a group, leaving a group, or running an auction. Not a test run.
3. The preview does not join an interest group or render an auction result.
4. `SECURITY.md` does not define an advertising, interest-group, or on-device auction policy.

**VERIFIED:** no Protected Audience guard, fixture, preview use, or SECURITY policy was found. The generic `fetch(` ban is a different rule.

**INFERRED:** a future direct `navigator.runAdAuction` or `navigator.joinAdInterestGroup` call in inline script is not covered by an auction-specific prohibition. A call spelled `.fetch(` may still trip the existing fetch ban. No claim covers indirect paths. Fenced frames were not this unit; `fencedframe` was absent in the same scan and remains a separate candidate.

## Boundary and threat considerations

The relevant surface is `navigator.joinAdInterestGroup`, `leaveAdInterestGroup`, and `navigator.runAdAuction`. Interest groups can record that the browser has seen a topic or advertiser. An auction can select a creative URL. Neither belongs in a task-intake preview. A browser privacy boundary is not an application decision to profile the draft or to load a third-party result.

Protected Audience stays outside Slice 1. A future proposal must separately name the group owner, what data may be stored, and whether any result URL may be displayed. Do not treat Shared Storage coverage as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M268-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `runAdAuction` and `joinAdInterestGroup`.
- Add inert fixtures for join, leave, and auction.
- Keep a positive control that the current preview, which does none of these, remains allowed.
- State that lexical checks do not cover indirect paths.

M268-01 does not authorize checker or test edits, auctions, interest groups, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `runAdAuction` and `interestGroup` absence.
- **INFERRED:** no Protected Audience-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, auction, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M268-01 remains owner-gated.

**Unit 268 result:** a distinct Protected Audience boundary is documented. Do not implement M268-01 without owner approval.
