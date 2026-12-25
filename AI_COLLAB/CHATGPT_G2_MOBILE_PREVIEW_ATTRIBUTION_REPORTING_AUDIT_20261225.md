# Unit 276 — Attribution Reporting boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Attribution Reporting. `attributionSrc` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize conversion measurement.

Attribution Reporting records that a click or view on one site was followed by a conversion on another, then sends an aggregated or event-level report later. It is distinct from U267 Shared Storage, U268 Protected Audience, and U275 Topics. The scanned token was `attributionSrc`, which covers the common attribute and the related script property spelling used by this pass. It does not by itself prove every header name was searched.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview markup and script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `attributionSrc` was re-scanned on 2026-12-25 across markup and script.

## Verified repository observations

1. The checker has no `attributionSrc` or `attributionsrc` pattern. The HTML scan is case-insensitive, so both spellings were covered by the one search.
2. The test module has no attribution fixture for an attribute, `registerSource`, or `registerTrigger`. Not a test run. `registerSource` and `registerTrigger` were not the scanned identifiers.
3. The preview has no `attributionsrc` attribute on a link, image, or script.
4. `SECURITY.md` does not define a conversion-measurement or attribution-report policy.

**VERIFIED:** no Attribution Reporting guard, fixture, preview attribute, or SECURITY policy was found for `attributionSrc`.

**INFERRED:** a future `attributionsrc` attribute is not covered by a dedicated prohibition. No claim covers `Attribution-Reporting-Register-Source` response headers or the method names `registerSource` and `registerTrigger`, which were not scanned.

## Boundary and threat considerations

The relevant surface is the `attributionsrc` attribute and a later report that links a source event to a trigger event. That is cross-site measurement. It can outlive the visit. A browser aggregation delay is not an application decision to measure the user or to attach the draft to an ad click.

Attribution stays outside Slice 1. A future proposal must separately name the source, the trigger, and whether any report may leave the device. Do not treat Topics or Protected Audience as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M276-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `attributionsrc` on the HTML.
- Add an inert fixture with the attribute on an anchor.
- Keep a positive control that the current page, which has no such attribute, remains allowed.
- State that lexical checks do not cover response headers or unsampled method names.

M276-01 does not authorize checker or test edits, attribution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `attributionSrc` absence in the four files.
- **INFERRED:** no attribution-attribute direct guard. Header and `registerSource` names were not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, report, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M276-01 remains owner-gated.

**Unit 276 result:** a distinct Attribution Reporting attribute boundary is documented. Do not implement M276-01 without owner approval.
