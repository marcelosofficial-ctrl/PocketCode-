# Unit 723 — File constructor boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the `File` constructor. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize File construction.

`new File(parts, name, options)` creates a File object. It is distinct from the preview's File objects, which come from the file input and are never read, and from U717 `Blob`. The preview does not construct a File.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

The `File` constructor was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `.arrayBuffer(`, `.stream(`, and `.text(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `File` constructor pattern. It does forbid content-read methods.
2. The test module has no File constructor fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `File` construction.
4. `SECURITY.md` does not define a File constructor policy.

**VERIFIED:** no `File` constructor guard, fixture, preview construction, or SECURITY policy was found. The content-read bans exist.

**INFERRED:** a future `new File(...)` call is not covered by the content-read bans or by U717. No claim covers the file-input inventory as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `File` constructor. A constructed File can hold draft text or other data that could later be read or sent. This preview records only filename and size from the file input. Constructing a File is not permission to package the draft as a File object.

The `File` constructor stays outside Slice 1. A future proposal must keep it separate from the file-input inventory and from `Blob`. Do not treat U717 or the content-read bans as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M723-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for the `File` constructor.
- Add an inert fixture that constructs a `File` and does not call `.arrayBuffer(`, `.stream(`, or `.text(`.
- Keep the existing content-read bans. Keep a positive control that the current file-input inventory remains allowed.
- State that lexical checks do not cover the file-input inventory as this unit, and do not cover indirect paths.

M723-01 does not authorize checker or test edits, File construction, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `File` constructor absence from `FORBIDDEN_SCRIPT`; content-read bans exist.
- **INFERRED:** no File-constructor-specific direct guard. The file-input inventory was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, file, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M723-01 remains owner-gated.

**Unit 723 result:** a distinct `File` constructor boundary is documented. Do not implement M723-01 without owner approval.
