# Unit 245 — Contact Picker API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed starting HEAD: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static checker/test/preview/security inventory; documentation only.

## Executive finding

The pinned mobile intake preview contains no Contact Picker API reference. The static checker has no contact-picker forbidden-pattern rule, and the focused test suite has no contact-picker mutation fixture. `SECURITY.md` contains no explicit contacts, address-book, or PII-import policy for this API. The checker is a finite static scan of inline scripts, not a browser capability monitor. These are coverage observations, not proof that every indirect, computed, aliased, imported, or runtime-mediated path is absent.

The Contact Picker API is a distinct user-gesture-gated address-book boundary. A future call could return names, emails, telephone numbers, addresses, or icons from the device contacts database. That use is not present in the current preview, and this audit does not authorize it.

This boundary is distinct from the explicit file picker (metadata-only `.txt`/`.csv` inventory) and from U227 credential/WebAuthn ceremonies. Neither of those audits establishes contact-picker coverage.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | focused mutation fixtures; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | inline preview source |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning-level security requirements |

All four files were fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Blob SHAs were recomputed as Git blob identifiers from those bytes.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains network, storage, worker, dynamic-code, clipboard-read, and markup-injection patterns. It contains no `contacts`, `ContactsManager`, `select()`, `getProperties()`, or `ContactAddress` pattern.
2. The test module has 252 statically counted `test_*` methods and no occurrence of the inspected contact-picker identifiers. No fixture covers property selection, multi-contact return, cancellation, or icon bytes. This is a source inventory, not a test run.
3. The preview uses a native `<input type="file">` for filename/size inventory only. It does not call `navigator.contacts` and does not render contact fields.
4. `SECURITY.md` requires isolation, quotas, network restriction, credential separation, retention, and redaction before public execution. It does not define an address-book, contact-import, or contact-PII policy.

**VERIFIED:** no contact-picker-specific guard or fixture was found in the pinned checker/tests; no Contact Picker API use was found in the pinned preview; no explicit contact-picker policy was found in the pinned SECURITY file.

**INFERRED:** a future direct `navigator.contacts.select` call in an inline script is not covered by a contact-specific prohibition. Unrelated structural predicates may still fail some mutations. No claim is made about external scripts, dynamic code, aliasing, reflection, imports, or runtime paths.

## Boundary and threat considerations

The relevant surface includes `navigator.contacts.getProperties()`, `navigator.contacts.select(properties, options)`, the returned contact records, optional multiple selection, and user cancellation. Selected properties can include email, telephone, name, address, and icon. Those values are personal data. A browser picker is not a substitute for purpose limitation, field minimization, retention limits, or a decision about whether contact data may enter a task, a report, or any network path.

For this intake preview, address-book access is unnecessary and remains outside Slice 1. If a future owner-approved requirement is proposed, separately specify supported browsers, the exact property allowlist, whether multiple contacts are permitted, icon/byte bounds, whether any field may be stored or transmitted, and the user-visible purpose. Do not infer that a browser gesture or a static lexical guard establishes privacy safety.

Upstream standards and current browser support were **NOT RESEARCHED** in this pass.

## M245-01 — bounded regression proposal (owner-gated)

If the owner decides the preview must explicitly prohibit the Contact Picker API:

- Consider a focused forbidden-pattern rule for `navigator.contacts` and `contacts.select`.
- Add inert fixtures for `getProperties`, `select` with email/tel/name/address/icon, multiple selection, and cancellation handling.
- Keep a positive control proving the existing metadata-only file picker remains allowed.
- Document that lexical checks do not prove absence of alias, computed, reflective, or indirect paths.

This is a proposal only. M245-01 does not authorize checker or test edits, contact prompts, address-book reads, telemetry, deployment, or a Slice 1 scope change.

## Evidence classification

- **VERIFIED:** exact source pins; 252 static test methods; absence of the inspected identifiers in the four pinned files.
- **INFERRED:** no contact-picker-specific direct-API guard exists in the reviewed checker tuple.
- **UNKNOWN:** browser support, picker UX, and any future product requirement.
- **NOT RESEARCHED:** current upstream specification and browser compatibility.
- **NOT RUN:** checker, tests, CI, browser, contact picker, runtime, or host.
- **UNCHANGED:** no source, test, preview, SECURITY, runtime, provider, host, budget, acceptance ID, issue, or PR changed. Issue #1 remains OPEN. WP-09 remains BLOCKED. M245-01 remains owner-gated.

**Unit 245 result:** a distinct Contact Picker address-book boundary is documented. Do not implement M245-01 without owner approval.
