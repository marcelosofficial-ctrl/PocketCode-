# Unit 208 — mobile-preview static JavaScript module-import audit

**Date:** 2026-12-10  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed branch HEAD:** d21960dcae8dea28c5a1ad773fde53d39cc29c4f  
**Disposition:** exact-head static source/test inventory only. No checker/test edits, test execution, CI, browser, device or external actions.

## Scope and separation

This pass examines static ECMAScript module dependency declarations inside inline `<script type="module">` blocks. It is separate from U188–U191 navigation/resource markup, U204 dynamic DOM resource sinks, U205 CSSOM mutation, U206 constructable stylesheets, U207 indirect function invocation, and the existing dynamic `import()` guard.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT`, inline-script extraction and static asset checks |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | focused checker tests; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | script type and module syntax inventory |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | outbound-network design boundary |

## Verified source observations

1. `FORBIDDEN_SCRIPT` contains a pattern for dynamic `import(`, but no pattern for static `import … from`, side-effect-only `import "specifier"`, or re-export declarations such as `export {name} from "specifier"` / `export * from "specifier"`.
2. `check_html()` extracts inline script bodies and applies the finite forbidden-script patterns. It does not parse module grammar or require/reject `type="module"` on inline scripts.
3. Existing checks reject external `<script src=…>` and external-resource `<link href=…>` markup. Those checks do not inspect module dependency specifiers embedded in an inline module script.
4. The focused suite has 252 statically counted test methods. It has a dynamic-import rejection fixture (`import('/unapproved.js')`), but no static import declaration, side-effect import, re-export-from, or inline-module-type fixture.
5. The current preview uses a classic inline script; inspection found no `type="module"`, static import declaration, re-export-from declaration, or dynamic import.

## Finding — static module dependency declarations are outside the dynamic-import guard

**VERIFIED:** the checker has a dynamic `import(` pattern but no static module-declaration pattern or inline module-type restriction.

**INFERRED:** an inline module script can declare a dependency using static import or re-export syntax, causing the browser's module loader to resolve and fetch that dependency without matching the dynamic `import(` expression. Examples (source-only, not executed):

```html
<script type="module">
  import value from "https://example.invalid/module.js";
</script>
<script type="module">
  export { value } from "./module.js";
</script>
```

Static module declarations are valid only in module code; therefore the meaningful checker mutation should set `type="module"` as well as add the declaration. Side-effect imports and bare specifiers may also resolve through browser module resolution/import maps. This is a bounded static-checker coverage gap, not evidence that the current preview loads a module or performs network activity.

## M208-01 — proposed bounded regression delta (owner-gated)

If the preview contract continues to prohibit all external/module dependency loading, consider inert mutation fixtures for:
1. inline `type="module"` with a side-effect static import;
2. inline `type="module"` with a named/default import-from declaration;
3. inline `type="module"` with `export … from` re-export syntax;
4. a benign local classic-script positive control and the unmodified preview.

Use fixed `https://example.invalid/` specifiers as text only; do not load, resolve or execute them. Assert checker rejection, not browser behavior. Avoid rejecting the ordinary identifier `import` or every use of `export` indiscriminately. If a bounded regex cannot distinguish module declarations reliably, record the limitation and seek an owner decision on a parser-based strategy. Do not represent a few fixtures as complete JavaScript module security analysis.

**Owner gate:** M208-01 is a proposal only. It does not authorize checker/test edits, broaden Slice 1, select a runtime/provider/host/transport/origin, or permit external actions.

## Evidence and limits

- **VERIFIED:** branch HEAD and exact blob pins; dynamic-import-only pattern; inline-script extraction; external script/link checks; 252 focused test methods; dynamic-import fixture present; no static module fixture or module script in the current preview.
- **INFERRED:** static module import/re-export declarations in an inline module script can load dependencies without matching the dynamic-import expression.
- **NOT RUN:** checker, Python tests, CI, browser, network observation, module resolution, JavaScript parser, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source, test, preview, SECURITY, runtime, provider, host, storage, transport, origin or deployment edits; no spend, account creation, provider workload, external submission or data sharing.
- **GATE:** G2 implementation remains unauthorized; M208-01 is owner-gated. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 208 result:** a distinct static module-dependency loading gap is documented. Next: Unit 209 — refresh the live queue and inspect a separate unreviewed boundary without implementing owner-gated proposals.
