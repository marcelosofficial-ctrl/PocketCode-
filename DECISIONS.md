# PocketCode Decision Log

Only record decisions that have actually been made. Proposals belong in the open questions section until approved.

## D-001: Unified PC-and-phone product direction; separate development boundaries
- **Status:** Accepted
- **Decision:** RevDev and PocketCode are intended to converge into one broader PC-and-phone product/program. During discovery and development, keep their repositories, roadmaps, implementations, acceptance suites, evidence, and release gates separately managed. This decision does not authorize a repository merge, shared-code migration, shared runtime, frontend rewrite, or change to either project's execution/security boundary. Those choices require a separately reviewed, evidence-backed integration plan.
- **Product roles:** RevDev remains the PC-side guarded developer-operations/control-plane path; PocketCode remains the phone-first path.
- **Reason:** Preserve the owner's unified product vision without prematurely selecting integration topology or treating unverified implementation compatibility as fact.

## D-002: Use GitHub as durable project source of truth
- **Status:** Accepted
- **Decision:** Keep product requirements, architecture, safety baseline, roadmap, decisions, and verified status in this repository.
- **Reason:** Multiple AI assistants and future chats need shared, inspectable state independent of conversational memory.

## D-003: Public repository contains no secrets
- **Status:** Accepted
- **Decision:** Treat all committed repository contents as public. Never commit credentials, tokens, private user data, or secret deployment configuration.
- **Reason:** The owner created this repository as public.

## D-004: Validate before committing to a stack or business model
- **Status:** Accepted
- **Decision:** Do not select a runtime vendor, framework, AI provider, monetization plan, or native-app strategy until relevant research and proof points are available.
- **Reason:** Avoid expensive premature commitments.

## D-005: Keep PocketCode at zero spend by default
- **Status:** Accepted
- **Decision:** Work within a $0 budget unless the owner explicitly changes this constraint. Do not start paid trials, attach payment methods, enable billing, purchase services, or run potentially billable workloads without explicit approval.
- **Reason:** The owner has stated they do not want to spend money. Progress should prioritize validation, static prototype improvements, local checks, and careful design over cloud execution experiments.
- **Operational detail:** Promotional credits and advertised free tiers are not proof of zero cost. Conserve GitHub Actions minutes and do not trigger deployments for documentation-only changes.
- **Reference:** [Zero-budget work plan](PRODUCT/ZERO_BUDGET_WORK_PLAN.md).

## OD-01..OD-13: P39 product-policy decisions (2026-11-11)
- **Status:** Accepted under the owner's explicit delegation to ChatGPT to make project-fit decisions in the 2026-11-11 conversation.
- **Decision:** Adopt the conservative policy set in [P39_OWNER_DELEGATED_DECISIONS_20261111.md](AI_COLLAB/P39_OWNER_DELEGATED_DECISIONS_20261111.md): no live streaming in MVP; bounded verified artifact handoff remains; re-check policy before claim and commit; fail closed on stale/revoked authority; require current-policy authorization for resume; authoritative time and restore-safe identities; immutable receipt binding; INCOMPLETE on missing security/evidence/termination gates; typed coordinator projection; client acknowledgement for client-receipt claims.
- **Boundary:** These settle product policy only. They do not authorize source/test edits or runs, close technical conformance, select a provider/runtime/database/transport/storage engine, or relax D-005/D-006. P39/P40 implementation gate remains closed pending a bounded source-pinned execution authorization. Preserve LOOP-01..14, CASE-01..16 and all D-IDs.
- **Reason:** The recommendations are conservative, provider-neutral, preserve bounded artifact handoff, and avoid promising streaming/revocation/receipt guarantees the current evidence cannot prove.

## Proposed, not yet decided
- Start with a mobile-first PWA.
- Use a remote isolated Python runtime for the first vertical slice.
- Add JavaScript/Node.js or PowerShell later based on evidence.
- Use copy/paste AI handoff before building direct integrations.
- Offer a free tier or paid plans.
- Choose a specific cloud provider, sandbox vendor, or framework.

## D-V1: PocketCode v1 is a static HTML/CSS/JS runner (2026-12-28)
- **Status:** Accepted. Decided by Claude under owner delegation: "for pocketcode, do whatever fits our project best. be self autonomous. make the choices that are best for us."
- **Decision:** HTML/CSS/JS first (no Python in v1); CDN libraries blocked; verdict "NO ERRORS OBSERVED" instead of PASS; build in `docs/`. See `docs/HANDOFF.md`.
- **Boundary:** $0, no accounts or publishing. Does not change the P39/P40 orchestration gates. GitHub Pages stays an owner action.

## D-V2: Python runs in the browser with self-hosted Pyodide (2026-12-29)
- **Status:** Proposed on `design/v5-2026-12-29`; accepted when the owner publishes v5.0. The owner asked for Python in the app.
- **Decision:** Pyodide 314.0.8 (MPL-2.0) served from `docs/vendor/pyodide/`, loaded only when a project runs Python, in a worker made by the sandboxed frame. No pip and no network.
- **Policy change:** the CSP gains `'wasm-unsafe-eval'` and `blob:` in `script-src`, and `blob:` in `worker-src`. Needed for WebAssembly, for the Python worker, and for real error messages in Safari. `connect-src 'none'`, no `'unsafe-eval'` and no `allow-same-origin` stay.
- **Rejected:** MicroPython (too little of the standard library), Skulpt and Brython (need `eval`), a server (cost, accounts).
- **Boundary:** $0. This is not a claim that WebAssembly is a hostile-code sandbox for a server; the code runs on the user's own device, with no network and no access to the app's storage. It does not change the P39/P40 gates.

## D-V3: Popular libraries are served from the app itself (2026-12-29)
- **Status:** Proposed on `design/v5.2-libraries-2026-12-29`; accepted when the owner publishes v5.2. Replaces "CDN libraries blocked" of D-V1 for the libraries listed.
- **Decision:** a fixed set of MIT and ISC libraries lives in `docs/vendor/libs/` (4.3 MB, each downloaded only when a project uses it). A CDN address or import that means one of them gets that copy. JSX and TypeScript are turned into JavaScript on the phone with Sucrase.
- **Policy change:** none. The CSP and the sandbox stay as they were; nothing is loaded from other sites.
- **Rejected:** opening the CSP to CDNs (any page could then send data out through addresses), Babel (3 MB), Vue and Alpine (need `eval`), p5.js (LGPL, 1 MB; only if asked for).
- **Boundary:** $0. One version of each library, not the version a page asks for.
