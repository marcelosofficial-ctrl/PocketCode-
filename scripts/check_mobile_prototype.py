#!/usr/bin/env python3
"""Static safety/structure checks for the dependency-free intake preview.

This checker reads source text only. It does not run browser JavaScript or user code.
"""
from collections import Counter
from pathlib import Path
import re
import sys

HTML_PATH = Path("prototypes/mobile-runner/index.html")
REQUIRED_IDS = {
    "sourceEditor", "filePicker", "fileList", "clearFiles", "runButton",
    "runExplanation", "status", "sampleReport", "copySample", "selectSample",
}
FORBIDDEN_SCRIPT = (
    r"\bfetch\s*\(", r"\bXMLHttpRequest\b", r"\bWebSocket\b",
    r"\bEventSource\b", r"\bindexedDB\b", r"\blocalStorage\b",
    r"\bsessionStorage\b", r"serviceWorker", r"\beval\s*\(",
    r"\bnew\s+Function\b", r"\bimportScripts\s*\(",
    r"\bWorker\s*\(", r"\bSharedWorker\s*\(",
    r"\bsendBeacon\s*\(", r"\bWebTransport\b", r"\bRTCPeerConnection\b",
    r"\bFileReader\b", r"\.arrayBuffer\s*\(", r"\.stream\s*\(", r"\.text\s*\(",
)


def check_html(html: str) -> list[str]:
    errors: list[str] = []
    ids = re.findall(r'\bid=["\']([^"\']+)["\']', html)
    duplicates = sorted(name for name, count in Counter(ids).items() if count > 1)
    if duplicates:
        errors.append("Duplicate HTML IDs: " + ", ".join(duplicates))
    missing = sorted(REQUIRED_IDS - set(ids))
    if missing:
        errors.append("Missing required controls: " + ", ".join(missing))

    if not re.search(r'<meta\s+name=["\']viewport["\']', html, re.I):
        errors.append("Responsive viewport metadata is missing")
    if not re.search(r'<textarea\b[^>]*\bid=["\']sourceEditor["\'][^>]*\bmaxlength=["\']65536["\']', html, re.I):
        errors.append("Source editor must have the 65,536-character limit")
    if not re.search(r'<input\b(?=[^>]*\bid=["\']filePicker["\'])(?=[^>]*\btype=["\']file["\'])(?=[^>]*\bmultiple\b)(?=[^>]*\baccept=["\'][^"\']*\.txt[^"\']*\.csv)', html, re.I):
        errors.append("Explicit multi-file .txt/.csv picker is missing")
    for control_id in ("sourceEditor", "filePicker"):
        if f'for="{control_id}"' not in html:
            errors.append("Control is missing an associated label: " + control_id)
    if not re.search(r'<button\b(?=[^>]*\bid=["\']runButton["\'])(?=[^>]*\bdisabled\b)', html, re.I):
        errors.append("Run must remain disabled")
    for phrase in (
        "Execution unavailable in this preview", "256 KiB", "1 MiB",
        "NOT SUBMITTED", "NOT RUN", "NONE", "No files selected.",
        "file contents are not read", "not uploaded",
    ):
        if phrase.lower() not in html.lower():
            errors.append("Missing explicit boundary/limit text: " + phrase)

    for required in ("MAX_FILE = 256 * 1024", "MAX_TOTAL = 1024 * 1024", "MAX_FILES = 5", "file.size > MAX_FILE", "total > MAX_TOTAL"):
        if required not in html:
            errors.append("Missing enforced file-selection bound: " + required)

    script_blocks = re.findall(r"<script\b[^>]*>(.*?)</script\s*>", html, re.I | re.S)
    inline_script = "\n".join(script_blocks)
    for pattern in FORBIDDEN_SCRIPT:
        if re.search(pattern, inline_script, re.I):
            errors.append("Forbidden persistence, network, worker or dynamic-code API: " + pattern)
    if re.search(r"<(?:script|link|img|iframe)\b[^>]*(?:src|href)=['\"]https?://", html, re.I):
        errors.append("External network-loaded asset is not allowed")
    if re.search(r'\bdownload\s*=', html, re.I):
        errors.append("Downloadable output artifact control is not allowed")
    if re.search(r'<button\b[^>]*>\s*Run\s*</button>', html, re.I):
        errors.append("An enabled-looking Run control is not allowed")
    if not re.search(r'role=["\']status["\']', html, re.I):
        errors.append("Accessible status feedback is missing")
    for textarea in re.findall(r"<textarea\b([^>]*)>", html, re.I):
        if not re.search(r'\baria-label=["\']', textarea, re.I):
            errors.append("Textarea is missing an accessible label")
    if "Source: Not included in this illustrative sample" not in html:
        errors.append("Illustrative handoff must not imply it includes the live draft")
    if "extensionOK = /\\.(txt|csv)$/i" not in inline_script:
        errors.append("File extension allowlist is missing")
    if "typeOK" in inline_script:
        errors.append("MIME-type filtering is not part of the declared filename-only preview")
    if "navigator.clipboard.writeText" not in inline_script or "sample.select()" not in inline_script:
        errors.append("Copy action must retain a selectable-text fallback")

    rejection = re.search(r"function rejectSelection\\(message\\)\\s*\\{(.*?)\\}", inline_script, re.S)
    if not rejection or 'picker.value = "";' not in rejection.group(1) or "Existing inventory is unchanged" not in rejection.group(1):
        errors.append("Rejected file batches must reset the picker and preserve the existing inventory")
    if inline_script.count('rejectSelection("Selection rejected:') != 4:
        errors.append("Every file-selection rejection path must use the atomic rejection helper")
    if "const additions = incoming;" not in inline_script or "selected.splice(0, selected.length, ...candidates);" not in inline_script:
        errors.append("Explicit repeated selections must remain separate inventory entries")
    if "Re-selecting a file adds another entry" not in inline_script:
        errors.append("Repeated-selection behavior must be disclosed to the user")
    clear_start = inline_script.find('clearButton.addEventListener("click"')
    clear_end = inline_script.find("});", clear_start)
    clear_block = inline_script[clear_start:clear_end]
    if clear_start < 0 or 'selected.splice(0, selected.length);' not in clear_block or 'picker.value = "";' not in clear_block or "renderFiles();" not in clear_block:
        errors.append("Clear-selection must reset both inventory and picker state")
    if "file.size > MAX_FILE" not in inline_script or "total > MAX_TOTAL" not in inline_script or ">= MAX_FILE" in inline_script or ">= MAX_TOTAL" in inline_script:
        errors.append("Exact per-file and aggregate size boundaries must be inclusive")
    if inline_script.find("selected.splice(0, selected.length, ...candidates);") < inline_script.find("if (total > MAX_TOTAL)"):
        errors.append("Selection inventory must not mutate before all batch validations pass")
    return errors


def main() -> int:
    html = HTML_PATH.read_text(encoding="utf-8")
    errors = check_html(html)
    if errors:
        print("Mobile prototype static checks FAILED:")
        for error in errors:
            print("- " + error)
        return 1
    print("Mobile prototype static checks passed:")
    print("- required task editor, explicit file picker, inventory and disabled Run are present")
    print("- source/file limits and honest execution boundary are visible")
    print("- persistence, network, worker and dynamic-code APIs are absent from inline scripts")
    print("- sample handoff has copy and selectable-text fallback")
    print("Note: static checks do not execute browser JavaScript or user code.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
