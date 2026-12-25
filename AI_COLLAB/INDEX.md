# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
[see git history for the long product/contract index — not repeated here]

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. T8 adds format-1 verdict precedence; golden-byte freeze not performed. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits through U248

- U244 `CHATGPT_G2_MOBILE_PREVIEW_EYEDROPPER_API_AUDIT_20261224.md` — EyeDropper; M244-01 gated.
- U245 `CHATGPT_G2_MOBILE_PREVIEW_CONTACT_PICKER_API_AUDIT_20261224.md` — Contact Picker; commit `020a7727a9db9dacd9da9323ee2b34ceb0ea761f`; M245-01 gated.
- U246 `CHATGPT_G2_MOBILE_PREVIEW_LOCAL_FONT_ACCESS_API_AUDIT_20261224.md` — Local Font Access; commit `53949cc5a42cf95f3946392795712b3218cf3593`; M246-01 gated.
- U247 `CHATGPT_G2_MOBILE_PREVIEW_COMPUTE_PRESSURE_API_AUDIT_20261224.md` — Compute Pressure; commit `a9f0320b8dd8d51fb5d8739f676f38f0408bfd27`; M247-01 gated.
- U248 `CHATGPT_G2_MOBILE_PREVIEW_WINDOW_MANAGEMENT_API_AUDIT_20261224.md` — Window Management; commit `b26d03d53384aa6ce65578c70a6422ec6af0a0cc`; M248-01 gated.

Pins for U245–U248: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No API use, dedicated guard, or fixture found. Tests/CI NOT RUN. Next: another unreviewed boundary. Older G2 reports remain in this directory; this index no longer inlines every historical unit.
