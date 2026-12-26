# Unit 407 — originAgentCluster boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `originAgentCluster`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize origin-keyed isolation requests or related process isolation.

`window.originAgentCluster` is a read-only boolean indicating whether the document is in an origin-keyed agent cluster (requested via the `Origin-Agent-Cluster` HTTP response header). It restricts certain same-site cross-origin behaviors such as setting `document.domain`. The checker's bans do not name this property or the header. The header itself was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`originAgentCluster` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `originAgentCluster` pattern.
2. The test module has no originAgentCluster fixture. Not a test run.
3. The preview does not query agent-cluster status. No meta or header simulation appears in the static file.
4. `SECURITY.md` does not define an agent-cluster policy.

**VERIFIED:** no originAgentCluster guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.originAgentCluster` read in inline script is not covered by existing bans. No claim covers the `Origin-Agent-Cluster` header or indirect paths.

## Boundary and threat considerations

The relevant surface is reading the isolation status. The preview is a single static page with no cross-origin frames or document.domain usage. A scripted read is unnecessary for the current intake boundary and is not named by the existing forbidden list. Origin-keyed isolation is a server-controlled request, not a client API call that the preview currently needs.

originAgentCluster stays outside Slice 1. A future proposal must separately name why agent-cluster status would be required. Do not treat absence of other window properties as this one.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M407-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `originAgentCluster`.
- Add an inert fixture that reads `window.originAgentCluster` and does not call other banned APIs.
- Keep a positive control that ordinary status `textContent` updates remain allowed.
- State that lexical checks do not cover HTTP headers or indirect paths.

M407-01 does not authorize checker or test edits, isolation queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `originAgentCluster` absence.
- **INFERRED:** no originAgentCluster-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M407-01 remains owner-gated.

**Unit 407 result:** a distinct `originAgentCluster` boundary is documented. Do not implement M407-01 without owner approval.
