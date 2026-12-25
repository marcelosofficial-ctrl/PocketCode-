# Unit 247 — Compute Pressure API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Compute Pressure API. The checker has no `PressureObserver` pattern, the tests have no compute-pressure fixture, and `SECURITY.md` has no CPU-pressure or thermal-state telemetry policy. The checker is a finite inline-script scan, not a runtime monitor.

Compute Pressure is a distinct device-telemetry boundary. It observes CPU (and, where implemented, other source) pressure states over time. That is separate from U241 Battery Status and from U216 motion/orientation sensors. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from the bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains no `PressureObserver`, `PressureRecord`, `compute pressure`, or `observe("cpu")` pattern.
2. The test module has no inspected pressure identifier and no fixture for observer construction, `observe`, `unobserve`, `disconnect`, or records. Not a test run.
3. The preview does not sample CPU or thermal pressure and does not start a pressure observer.
4. `SECURITY.md` requires resource limits for a future execution environment. It does not define a client-side compute-pressure telemetry policy, sampling rate, or retention rule.

**VERIFIED:** no compute-pressure-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `PressureObserver` in inline script is not covered by a pressure-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is constructing `PressureObserver`, calling `observe(source, options)`, reading `PressureRecord` state (`nominal`, `fair`, `serious`, `critical`) and `source`/`time`, and disconnecting the observer. Continuous pressure samples can reveal workload, thermals, and co-tenancy hints. They are device telemetry, not task evidence. A browser implementation limit is not an application decision about collection, retention, or whether samples may enter a report or network path.

This intake preview does not need CPU-pressure telemetry. It stays outside Slice 1. A future proposal must separately name the source, sample interval, quantization, retention, and whether any record may leave the page. Do not treat an observer API as execution-quota proof.

Upstream specification and browser support were **NOT RESEARCHED**.

## M247-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `PressureObserver`.
- Add inert fixtures for construction, `observe("cpu")`, record delivery, and `disconnect`.
- Keep a positive control that ordinary timers used by the existing UI remain allowed.
- State that lexical checks do not cover indirect paths.

M247-01 does not authorize checker or test edits, pressure sampling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no compute-pressure-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, observer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M247-01 remains owner-gated.

**Unit 247 result:** a distinct Compute Pressure telemetry boundary is documented. Do not implement M247-01 without owner approval.
