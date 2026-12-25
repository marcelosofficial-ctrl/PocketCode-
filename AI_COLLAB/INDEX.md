# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |

## Product
Older product and contract rows live in git history. This file tracks the current queue.

## Owner-authorized Issue #1 model-only derivations

- T1–T9 reports: `CHATGPT_ISSUE1_T1` through `T9` model-only derivation files. T8 adds format-1 verdict precedence; golden-byte freeze not performed. Not implementation proof. Tests/CI NOT RUN.

## G2 mobile-preview audits through U254

- U244 EyeDropper — `CHATGPT_G2_MOBILE_PREVIEW_EYEDROPPER_API_AUDIT_20261224.md`; M244-01 gated.
- U245 Contact Picker — `020a7727a9db9dacd9da9323ee2b34ceb0ea761f`; M245-01 gated.
- U246 Local Font Access — `53949cc5a42cf95f3946392795712b3218cf3593`; M246-01 gated.
- U247 Compute Pressure — `a9f0320b8dd8d51fb5d8739f676f38f0408bfd27`; M247-01 gated.
- U248 Window Management — `b26d03d53384aa6ce65578c70a6422ec6af0a0cc`; M248-01 gated.
- U249 Presentation — corrected `5209138aed269b94ae814daa26eadbecfa954d70`; M249-01 gated.
- U250 Badging — `5d4f4b9ed875db84826845edc8b4a90455bff7b2`; M250-01 gated.
- U251 Shape Detection — `900282a446d5fd922686e2b91a9555a6a971d4c9`; M251-01 gated.
- U252 Document Picture-in-Picture — `4992bb614a9c216f9ed8056b2b3549b19afc116d`; M252-01 gated.
- U253 WebOTP — `f16411f8faa70b696b8c5567125a1c3788a25369`; M253-01 gated.
- U254 Keyboard Lock and Pointer Lock — `0b923422e115ed39c83d21ce9161560765eca987`; M254-01 gated.

Pins for U245–U254: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No dedicated guard, fixture, or preview use found. Tests/CI NOT RUN. Next candidates are listed in CHECKPOINT.md. Older G2 reports remain in this directory.
