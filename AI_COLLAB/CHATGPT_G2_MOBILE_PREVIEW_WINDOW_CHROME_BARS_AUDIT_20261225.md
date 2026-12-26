# Unit 396 — window chrome bars boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `window.toolbar`, `window.menubar`, or `window.locationbar`. All three names are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading or toggling those bars.

Each is a legacy `BarProp`. U381 covered `window.statusbar` only. These three are the toolbar, the menu bar, and the location bar. `personalbar` and `scrollbars` were not this scan.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

The three names were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `toolbar`, `menubar`, or `locationbar` pattern.
2. The test module has no bar fixture. Not a test run.
3. The preview does not read these properties. Its header is ordinary page content, not the browser's toolbar.
4. `SECURITY.md` does not define a browser-chrome policy.

**VERIFIED:** no toolbar, menubar, or locationbar guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future read of `window.toolbar.visible` is not covered by the U381 statusbar audit. No claim covers `personalbar` or `scrollbars`, or indirect paths.

## Boundary and threat considerations

The relevant surface is each bar's `visible` property. In current browsers these objects usually do not let a page hide the real browser chrome. A script can still probe them, and older browsers treated the `window.open` feature string as a request to hide them. U281 already separated `window.open`. This preview does not need to know whether the browser is showing its own bars. A bar flag is not a layout feature of the phone preview.

These three bars stay outside Slice 1. A future proposal must separately name which bar and why the page would read it. Do not treat U381 as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M396-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `window.toolbar`, `window.menubar`, and `window.locationbar`.
- Add one inert fixture that reads `.visible` and does not mention `statusbar`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `personalbar` or `scrollbars` unless those names are added.

M396-01 does not authorize checker or test edits, browser-chrome control, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; the three bar names absent.
- **INFERRED:** no dedicated direct guard. `personalbar` and `scrollbars` were not scanned.
- **UNKNOWN:** what current browsers return for `.visible`.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, chrome, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M396-01 remains owner-gated.

**Unit 396 result:** the toolbar, menubar, and location bar are documented together, and separately from U381. Do not implement M396-01 without owner approval.
