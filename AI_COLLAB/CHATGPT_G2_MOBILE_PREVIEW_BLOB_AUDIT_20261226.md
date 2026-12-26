# Unit 717 — Blob boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `Blob`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a Blob object.

`new Blob(parts, options)` creates an immutable raw-data object. It is distinct from U716 `FormData` and from the preview's File objects, which come from the file input and are never read. The preview does not construct a Blob.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`Blob` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `.arrayBuffer(`, `.stream(`, and `.text(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Blob` pattern. It does forbid `.arrayBuffer(`, `.stream(`, and `.text(`.
2. The test module has no Blob fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `Blob` construction.
4. `SECURITY.md` does not define a Blob policy.

**VERIFIED:** no `Blob` guard, fixture, preview construction, or SECURITY policy was found. The content-read bans exist.

**INFERRED:** a future `new Blob(...)` call is not covered by the content-read bans or by U716. No claim covers `File` construction as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `Blob`. A Blob can hold draft text or file contents that could later be read or sent. This preview never reads file contents. Constructing a Blob is not permission to package the draft or file contents as raw data.

`Blob` stays outside Slice 1. A future proposal must keep it separate from `FormData` and from File objects. Do not treat U716 or the content-read bans as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M717-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Blob`.
- Add an inert fixture that constructs `Blob` and does not call `.arrayBuffer(`, `.stream(`, or `.text(`.
- Keep the existing content-read bans. Keep a positive control that the current file-input inventory remains allowed.
- State that lexical checks do not cover File construction unless that name is added, and do not cover indirect paths.

M717-01 does not authorize checker or test edits, Blobs, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Blob` absence from `FORBIDDEN_SCRIPT`; content-read bans exist.
- **INFERRED:** no Blob-specific direct guard. File construction was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, blob, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M717-01 remains owner-gated.

**Unit 717 result:** a distinct `Blob` boundary is documented. Do not implement M717-01 without owner approval.
