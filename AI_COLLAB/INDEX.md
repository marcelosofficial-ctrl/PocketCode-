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

## G2 mobile-preview audits, latest units

- U249 Presentation — corrected `5209138aed269b94ae814daa26eadbecfa954d70`.
- U250 Badging — `5d4f4b9ed875db84826845edc8b4a90455bff7b2`.
- U251 Shape Detection — `900282a446d5fd922686e2b91a9555a6a971d4c9`.
- U252 Document Picture-in-Picture — `4992bb614a9c216f9ed8056b2b3549b19afc116d`.
- U253 WebOTP — `f16411f8faa70b696b8c5567125a1c3788a25369`.
- U254 Keyboard / Pointer Lock — `0b923422e115ed39c83d21ce9161560765eca987`.
- U255 File Handling — `81d7cd73a072e8843ec69c51ee390b2ce45d4e49`; M255-01 gated.
- U256 Installed Related Apps — `a59ee88d7dbb9a9cf58ea4dda3c0c39989f8d8cb`; M256-01 gated.
- U257 Virtual Keyboard — `44222e1e5cf225760a658c453e8be939456b299f`; M257-01 gated.
- U258 Device Posture — `2b27893b1f0c2e1491abbdcbe82bc6d107c764cf`; M258-01 gated.
- U259 File System Access pickers — `a5f0c890fe045d8d11c319b24c5b23560488eb7b`; M259-01 gated. Content-read bans are not picker coverage.
- U260 Cookie Store — `cd8d62abe4cb1938adf84f2c74322e4b58aea36f`; M260-01 gated. `document.cookie` not scanned.

Pins: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Tests/CI NOT RUN. U244–U248 commits remain in CHECKPOINT history. Next: `document.cookie`.
