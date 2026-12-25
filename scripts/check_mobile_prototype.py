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
    "sourceHelp", "sourceCount", "filePickerHelp", "filesHeading", "fileRules", "copyStatus",
}
FORBIDDEN_SCRIPT = (
    r"\bfetch\s*\(", r"\bXMLHttpRequest\b", r"\bWebSocket\b",
    r"\bEventSource\b", r"\bindexedDB\b", r"\blocalStorage\b",
    r"\bsessionStorage\b", r"serviceWorker", r"\beval\s*\(",
    r"\bnew\s+Function\b", r"\bimportScripts\s*\(",
    r"\bWorker\s*\(", r"\bSharedWorker\s*\(",
    r"\bimport\s*\(", r"createElement\s*\(\s*[\"']script[\"']\s*\)",
    r"navigator\.clipboard\.read(?:Text)?\s*\(", r"addEventListener\s*\(\s*[\"']drop[\"']",
    r"\bsendBeacon\s*\(", r"\bWebTransport\b", r"\bRTCPeerConnection\b",
    r"\bFileReader\b", r"\.arrayBuffer\s*\(", r"\.stream\s*\(", r"\.text\s*\(",
    r"\binnerHTML\b", r"\bouterHTML\b", r"\binsertAdjacentHTML\s*\(", r"\bdocument\.write\s*\(",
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

    # Every static ARIA IDREF must resolve to a unique, exposed, non-empty target.
    id_elements = {}
    for opening in re.finditer(r"<([a-z][a-z0-9:-]*)\b([^>]*)>", html, re.I):
        tag_name, attributes = opening.group(1), opening.group(2)
        id_match = re.search(r'\bid=["\']([^"\']+)["\']', attributes, re.I)
        if not id_match:
            continue
        closing = re.search(r"</" + re.escape(tag_name) + r"\s*>", html[opening.end():], re.I)
        body = html[opening.end():opening.end() + closing.start()] if closing else ""
        id_elements[id_match.group(1)] = (attributes, body)
    for opening in re.finditer(r"<([a-z][a-z0-9:-]*)\b([^>]*)>", html, re.I):
        for relation in ("aria-labelledby", "aria-describedby"):
            reference = re.search(r'\b' + relation + r'=["\']([^"\']*)["\']', opening.group(2), re.I)
            if not reference:
                continue
            for target_id in reference.group(1).split():
                target = id_elements.get(target_id)
                if target is None:
                    errors.append("ARIA " + relation + " reference does not resolve: " + target_id)
                    continue
                target_attributes, target_body = target
                if re.search(r'\bhidden\b|\binert\b|aria-hidden=["\']true["\']', target_attributes, re.I):
                    errors.append("ARIA " + relation + " target must remain exposed: " + target_id)
                if re.search(r"#" + re.escape(target_id) + r"\s*\{[^}]*display\s*:\s*none", html, re.I):
                    errors.append("ARIA " + relation + " target must not be hidden by responsive styling: " + target_id)
                target_text = re.sub(r"<[^>]+>", " ", target_body)
                if not re.sub(r"\s+", "", target_text):
                    errors.append("ARIA " + relation + " target must contain a meaningful description or name: " + target_id)
    for label in re.finditer(r"<label\b([^>]*)>(.*?)</label\s*>", html, re.I | re.S):
        label_for = re.search(r'\bfor=["\']([^"\']+)["\']', label.group(1), re.I)
        if label_for and not re.sub(r"<[^>]+>|\s+", "", label.group(2)):
            errors.append("Associated labels must retain visible, non-empty control names: " + label_for.group(1))
    clear_control = re.search(r'<button\b(?=[^>]*\bid=["\']clearFiles["\'])([^>]*)>(.*?)</button\s*>', html, re.I | re.S)
    if (not clear_control or not re.search(r"\bdisabled\b", clear_control.group(1), re.I)
            or re.search(r"\baria-disabled\s*=", clear_control.group(1), re.I)
            or not re.sub(r"<[^>]+>|\s+", "", clear_control.group(2))):
        errors.append("Clear must keep its visible accessible name and native disabled state; do not simulate disabled with ARIA")

    if not re.search(r'<meta\s+name=["\']viewport["\']', html, re.I):
        errors.append("Responsive viewport metadata is missing")
    if not re.search(r'<p\b(?=[^>]*\bid=["\']sourceHelp["\'])', html, re.I) or not re.search(r'<textarea\b(?=[^>]*\bid=["\']sourceEditor["\'])(?=[^>]*\baria-describedby=["\'][^"\']*sourceHelp[^"\']*sourceCount[^"\']*["\'])', html, re.I):
        errors.append("Source editor must expose concise input and session-limit instructions")
    file_list = re.search(r'<div\b(?=[^>]*\bid=["\']fileList["\'])([^>]*)>', html, re.I)
    if not file_list or not re.search(r'\brole=["\']list["\']', file_list.group(1)) or not re.search(r'\baria-labelledby=["\']filesHeading["\']', file_list.group(1)):
        errors.append("Selected-file inventory must remain a named semantic list")
    elif re.search(r'\baria-live\s*=', file_list.group(1), re.I):
        errors.append("Inventory must not duplicate announcements; concise task status is the single selection feedback channel")
    for status_id in ("status", "copyStatus"):
        status_region = re.search(r'<div\b(?=[^>]*\bid=["\']' + status_id + r'["\'])([^>]*)>', html, re.I)
        if not status_region or not re.search(r'\brole=["\']status["\']', status_region.group(1)) or not re.search(r'\baria-live=["\']polite["\']', status_region.group(1)) or not re.search(r'\baria-atomic=["\']true["\']', status_region.group(1)):
            errors.append("Task and sample-copy feedback must use polite, atomic status regions: " + status_id)
    if not re.search(r'empty.setAttribute\("role", "listitem"\)', html) or not re.search(r'row.setAttribute\("role", "listitem"\)', html):
        errors.append("Empty and populated inventory entries must retain list-item semantics")
    if not re.search(r'@media\(max-width:560px\)', html) or not re.search(r'\.file-actions\{[^}]*flex-wrap:wrap', html) or not re.search(r'\.lower\{grid-template-columns:1fr\}', html):
        errors.append("Narrow-screen layout must wrap file actions, stack file rows and lower panels")
    if not re.search(r"[.]top[{][^}]*flex-wrap:wrap[^}]*row-gap:10px", html):
        errors.append("Header must wrap its brand and preview tag on narrow screens")
    if not re.search(r"[.]file-input[{][^}]*min-width:0[^}]*flex:1 1 220px", html):
        errors.append("Native file picker must be shrinkable and wrap without forcing horizontal overflow")
    if not re.search(r"[.]file-name[{][^}]*overflow-wrap:anywhere", html) or not re.search(r"[.]file-name[{][^}]*white-space:normal", html):
        errors.append("Long selected filenames must wrap without forced truncation")
    if re.search(r"[.]file-name[{][^}]*(?:text-overflow:|line-clamp:|white-space:nowrap)", html):
        errors.append("Filename presentation must not ellipsize, clamp or suppress wrapping")
    if not re.search(r"[.]file-name[{][^}]*unicode-bidi:isolate", html):
        errors.append("Filename direction must be isolated from surrounding inventory metadata")
    if not re.search(r"[.]file-row[{][^}]*flex-direction:column", html):
        errors.append("Narrow-screen file rows must stack to keep filename and size readable")
    if not re.search(r'button:focus-visible,textarea:focus-visible,input:focus-visible', html):
        errors.append("Keyboard focus indicators are missing from interactive controls")
    if not re.search(r'<textarea\b[^>]*\bid=["\']sourceEditor["\'][^>]*\bmaxlength=["\']65536["\']', html, re.I):
        errors.append("Source editor must have the 65,536-character limit")
    if not re.search(r'<input\b(?=[^>]*\bid=["\']filePicker["\'])(?=[^>]*\btype=["\']file["\'])(?=[^>]*\bmultiple\b)(?=[^>]*\baccept=["\'][^"\']*\.txt[^"\']*\.csv)', html, re.I):
        errors.append("Explicit multi-file .txt/.csv picker is missing")
    for control_id in ("sourceEditor", "filePicker"):
        if not re.search(r'<label\b(?=[^>]*\bfor=["\']' + re.escape(control_id) + r'["\'])', html, re.I):
            errors.append("Control is missing an associated label: " + control_id)
    for target_id in ("sourceHelp", "filesHeading", "fileRules", "runExplanation", "copyStatus"):
        if target_id not in ids:
            errors.append("Missing referenced accessibility/help target: " + target_id)
    if not re.search(r'<input\b(?=[^>]*\bid=["\']filePicker["\'])(?=[^>]*\baria-describedby=["\'][^"\']*filePickerHelp[^"\']*fileRules[^"\']*["\'])', html, re.I) or not re.search(r'<p\b(?=[^>]*\bid=["\']filePickerHelp["\'])', html, re.I):
        errors.append("File picker must reference both the selection explanation and format/size instructions")
    if not re.search(r'<button\b(?=[^>]*\bid=["\']runButton["\'])(?=[^>]*\baria-describedby=["\']runExplanation["\'])', html, re.I):
        errors.append("Disabled Run control must reference its unavailable explanation")
    if not re.search(r'<textarea\b(?=[^>]*\bid=["\']sampleReport["\'])(?=[^>]*\breadonly\b)', html, re.I):
        errors.append("Illustrative sample must remain read-only")
    if not re.search(r'<button\b(?=[^>]*\bid=["\']runButton["\'])(?=[^>]*\bdisabled\b)', html, re.I):
        errors.append("Run must remain disabled")
    if "review metadata for files you select" not in html or "files you choose to attach" in html.lower():
        errors.append("Task-intake copy must describe metadata review, not imply file attachment")
    if "Only the filename extension is checked; MIME labels and file contents are not inspected." not in html:
        errors.append("File picker must state filename-extension-only checking and no MIME/content inspection")
    for phrase in (
        "Execution unavailable in this preview", "256 KiB", "1 MiB", "5 inventory entries maximum", "1 MiB combined inventory size",
        "NOT SUBMITTED", "NOT RUN", "NONE", "No files selected.",
    ):
        if phrase.lower() not in html.lower():
            errors.append("Missing explicit boundary/limit text: " + phrase)
    if "contents are not read or uploaded" not in html.lower() and not (
        "file contents are not read" in html.lower() and "not uploaded" in html.lower()
    ):
        errors.append("Missing explicit boundary/limit text: file contents are not read")

    for required in (
        "MAX_FILE = 256 * 1024", "MAX_TOTAL = 1024 * 1024",
        "MAX_FILES = 5", "additions.some(file => file.size > MAX_FILE)",
        "const total = candidates.reduce((sum, file) => sum + file.size, 0);",
        "total > MAX_TOTAL", "candidates.length > MAX_FILES",
    ):
        if required not in html:
            errors.append("Missing enforced file-selection bound: " + required)

    script_blocks = re.findall(r"<script\b[^>]*>(.*?)</script\s*>", html, re.I | re.S)
    inline_script = "\n".join(script_blocks)
    if "runButton" in inline_script:
        errors.append("Inline script must not enable or attach execution behavior to Run")
    for pattern in FORBIDDEN_SCRIPT:
        if re.search(pattern, inline_script, re.I):
            errors.append("Forbidden persistence, network, worker or dynamic-code API: " + pattern)
    if re.search(r"<script\b(?=[^>]*\bsrc\s*=)[^>]*>", html, re.I):
        errors.append("External script loading is not allowed")
    if re.search(r"<(?:link|img|iframe)\b(?=[^>]*(?:src|href)\s*=)[^>]*>", html, re.I):
        errors.append("Externally loaded asset references are not allowed")
    if re.search(r'\bdownload\s*=', html, re.I):
        errors.append("Downloadable output artifact control is not allowed")
    if re.search(r'<button\b[^>]*>\s*Run\s*</button>', html, re.I):
        errors.append("An enabled-looking Run control is not allowed")
    if re.search(r"\bautofocus\b|\btabindex\s*=", html, re.I):
        errors.append("Controls must retain natural DOM keyboard order without autofocus or tabindex overrides")
    clear_handler = re.search(r'clearButton.addEventListener\("click",\s*\(\)\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    clear_code = clear_handler.group(1) if clear_handler else ""
    clear_order = [
        clear_code.find("selected.splice(0, selected.length);"),
        clear_code.find('picker.value = "";'),
        clear_code.find("picker.focus();"),
        clear_code.find("renderFiles();"),
    ]
    if not clear_handler or any(position < 0 for position in clear_order) or clear_order != sorted(clear_order) or clear_code.count("picker.focus();") != 1:
        errors.append("Clear must empty inventory, reset and focus the enabled picker exactly once, then rerender and disable Clear")
    if "Chooser filter:" not in html or "not content validation" not in html or "Filename extensions are checked after selection" not in html:
        errors.append("File chooser filter must be distinguished from post-selection extension validation")
    if not re.search(r'role=["\']status["\']', html, re.I):
        errors.append("Accessible status feedback is missing")
    for textarea in re.findall(r"<textarea\b([^>]*)>", html, re.I):
        textarea_id = re.search(r'\bid=["\']([^"\']+)["\']', textarea, re.I)
        has_aria_label = re.search(r'\baria-label=["\']\S[^"\']*["\']', textarea, re.I)
        has_for_label = bool(textarea_id and re.search(r'<label\b(?=[^>]*\bfor=["\']' + re.escape(textarea_id.group(1)) + r'["\'])[^>]*>\s*\S.*?</label>', html, re.I | re.S))
        if not has_aria_label and not has_for_label:
            errors.append("Textarea is missing an accessible name from a label or aria-label")
    for phrase, message in (
        ("Example starter code — editable only; not executed or connected to selected files.", "Starter source must be disclosed as illustrative and unexecuted"),
        ("Selected files are not attached to the source or available to Python in this preview.", "File inventory must not imply selected files are executable inputs"),
        ("No source text from your draft is included", "Illustrative handoff must disclose that it contains no draft source"),
        ("No selected-file metadata from your draft is included", "Illustrative handoff must disclose that it contains no draft file metadata"),
        ("This generic example contains no details from your draft.", "Illustrative handoff must identify itself as generic, not draft-specific"),
        ("Suggest what evidence a real execution report should include.", "Handoff request must ask for future evidence requirements, not missing task details"),
    ):
        if phrase not in html:
            errors.append(message)
    if "additions.some(file => !/\\.(txt|csv)$/i.test(file.name))" not in inline_script:
        errors.append("File extension allowlist is missing")
    if 'name.dir = "auto";' not in inline_script:
        errors.append("Filename direction must follow its own text, not surrounding UI")
    formatter = re.search(r"function displayFileName\(name\)\s*\{(.*?)\n  \}", inline_script, re.S)
    if not formatter or ".normalize(" in formatter.group(1):
        errors.append("Filename display must preserve original valid Unicode code points without normalization")
    if 'const formatBytes = bytes => "Size: " + bytes.toLocaleString("en-US") + " bytes";' not in inline_script:
        errors.append("Inventory sizes must be labelled and shown as exact, unrounded byte counts")
    if "size.textContent = formatBytes(file.size);" not in inline_script or "row.append(name, size);" not in inline_script:
        errors.append("Each inventory row must pair its safely rendered filename with the exact selected File.size metadata")
    if "name.textContent = displayFileName(file.name);" not in inline_script or "name.innerHTML" in inline_script:
        errors.append("Untrusted filenames must use the sanitized textContent rendering path")
    for required in ("function displayFileName(name)", "return name.replace(/", r"\u0000-\u001F", r"\u007F-\u009F", r"\u202A-\u202E", r"\u2060-\u206F", "character.codePointAt(0)", r"\\u{"):
        if required not in inline_script:
            errors.append("Filename formatter must visibly escape control and bidirectional formatting code points: " + required)
    if r"For safe display, invisible control and bidirectional formatting code points in filenames appear as \u{...} escapes; extension checks use the original filename." not in html:
        errors.append("Filename display sanitization and original-name validation must be disclosed")
    if "typeOK" in inline_script:
        errors.append("MIME-type filtering is not part of the declared filename-only preview")
    if "navigator.clipboard.writeText" not in inline_script or "sample.select()" not in inline_script:
        errors.append("Copy action must retain a selectable-text fallback")
    cancel_handler = re.search(r'picker.addEventListener\("cancel",\s*\(\)\s*=>\s*\{(.*?)\}\);', inline_script, re.S)
    if "Zero-byte files are valid; only the upper size bound applies." not in inline_script:
        errors.append("Zero-byte text/CSV files must remain valid metadata entries")
    if re.search(r"file\.size\s*(?:===?|<=)\s*0|!\s*file\.size", inline_script):
        errors.append("Zero-byte files must not be rejected as empty")
    if "UTF-16 code units" not in html or "0 / 65,536 code units" not in html or '" / 65,536 code units"' not in inline_script:
        errors.append("Source limit text and counter must describe the browser UTF-16 code-unit limit")
    copy_handler = re.search(r'document.getElementById\("copySample"\)\.addEventListener\("click", async \(\) => \{(.*?)\n  \}\);', inline_script, re.S)
    if not copy_handler or "await navigator.clipboard.writeText(sample.value);" not in copy_handler.group(1):
        errors.append("Copy success must wait for the clipboard write to complete")
    elif copy_handler.group(1).find("await navigator.clipboard.writeText(sample.value);") > copy_handler.group(1).find("Illustrative sample copied. No task was submitted."):
        errors.append("Copy success must not be announced before the clipboard write completes")
    if not copy_handler or not re.search(r'catch \{.*?sample\.focus\(\);\s*sample\.select\(\);', copy_handler.group(1), re.S):
        errors.append("Clipboard failure must focus and select the sample for manual copying")

    # The fixed handoff is a named, native read-only control; its action buttons
    # keep their visible labels as their accessible names.
    sample_textarea = re.search(r'<textarea\b([^>]*)id=["\']sampleReport["\']([^>]*)>', html, re.I)
    sample_attributes = (sample_textarea.group(1) + sample_textarea.group(2)) if sample_textarea else ""
    if not sample_textarea or not re.search(r'\breadonly(?:\s|$)', sample_attributes, re.I):
        errors.append("Sample handoff must remain natively read-only")
    if not re.search(r'\baria-label=["\']Selectable illustrative AI handoff report["\']', sample_attributes, re.I):
        errors.append("Sample handoff must retain its meaningful accessible name")
    if re.search(r'\baria-readonly\b', sample_attributes, re.I):
        errors.append("Sample handoff must use native readonly rather than simulated aria-readonly")
    for control_id, visible_name in (("copySample", "Copy example handoff"), ("selectSample", "Select text")):
        button = re.search(r'<button\b([^>]*)id=["\']' + control_id + r'["\']([^>]*)>(.*?)</button>', html, re.I | re.S)
        attributes = (button.group(1) + button.group(2)) if button else ""
        visible_text = re.sub(r'<[^>]+>', '', button.group(3)).strip() if button else ""
        if not button or visible_text != visible_name:
            errors.append(control_id + " must retain its clear visible accessible name")
        if re.search(r'\baria-label\s*=|\baria-labelledby\s*=', attributes, re.I):
            errors.append(control_id + " must not override its visible accessible name")
    copy_status_tag = re.search(r'<div\b(?=[^>]*\bid=["\']copyStatus["\'])[^>]*>', html, re.I)
    if not copy_status_tag or not re.search(r'\brole=["\']status["\']', copy_status_tag.group(0), re.I) or not re.search(r'\baria-live=["\']polite["\']', copy_status_tag.group(0), re.I) or not re.search(r'\baria-atomic=["\']true["\']', copy_status_tag.group(0), re.I):
        errors.append("Copy feedback must retain its own polite, atomic status region")
    select_handler = re.search(r'document.getElementById\("selectSample"\)\.addEventListener\("click",\s*\(\)\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    select_code = select_handler.group(1) if select_handler else ""
    sample_action_code = "\n".join((copy_handler.group(1) if copy_handler else "", select_code))
    task_status_access = re.compile(
        r"\bstatus\b|document\.getElementById\([\"']status[\"']\)|"
        r"document\.querySelector\([\"'][^\"']*#status"
    )
    if task_status_access.search(sample_action_code):
        errors.append("Copy/select actions must not read, mutate or address the chooser task-status channel")
    if re.search(r"\b(?:picker|clearButton|fileList|sourceCount|renderFiles|rejectSelection)\b|\bselected\s*(?:\.|\[)|\beditor\b", sample_action_code):
        errors.append("Copy/select actions must remain isolated from chooser, inventory and draft state")
    if select_handler and len(re.findall(r"\bcopyStatus\.textContent\s*=", select_code)) != 1:
        errors.append("Select-text action must publish exactly one update through copy-status")
    task_status_binding = bool(re.search(r'const status = document\.getElementById\("status"\);', inline_script))
    if not task_status_binding or inline_script.count('document.getElementById("status")') != 1:
        errors.append("Chooser feedback must use its single dedicated task-status element reference")
    if inline_script.count('document.getElementById("copyStatus")') != 1:
        errors.append("Sample feedback must use its own single dedicated copy-status element reference")
    if not re.search(
            r'<div\b(?=[^>]*\bid=["\']copyStatus["\'])[^>]*>\s*The sample remains selectable if clipboard access is unavailable\.\s*</div>',
            html, re.I):
        errors.append("Copy-status region must retain truthful initial fallback guidance distinct from chooser status")
    if not select_handler or not all(token in select_code for token in ("focusArbitrationSequence += 1;", "sample.focus();", "sample.select();", 'copyStatus.textContent = "Select and copy the illustrative sample text."')):
        errors.append("Select-text action must invalidate pending copy work, focus/select the handoff and report through copy-status")
    select_order = [select_code.find(token) for token in ("focusArbitrationSequence += 1;", "sample.focus();", "sample.select();", "copyStatus.textContent =")]
    if not select_handler or any(position < 0 for position in select_order) or select_order != sorted(select_order):
        errors.append("Select-text action must invalidate pending work before focus, selection and feedback")
    if select_code and (select_code.count("sample.focus();") != 1 or select_code.count("sample.select();") != 1):
        errors.append("Explicit Select action must focus and select the sample exactly once")
    if select_code and ("status.textContent" in select_code or "navigator.clipboard" in select_code):
        errors.append("Select-text feedback must stay in the copy-status channel without claiming clipboard success")
    if inline_script.count("let focusArbitrationSequence = 0;") != 1:
        errors.append("Focus-sensitive actions must share one initialized sequence for stale asynchronous completion protection")
    copy_status_declared = bool(re.search(r'const copyStatus = document.getElementById\("copyStatus"\);', inline_script))
    if not copy_status_declared:
        errors.append("Copy status must be held as the dedicated status-region reference")
    if copy_handler:
        copy_code = copy_handler.group(1)
        copy_order = [
            copy_code.find("const actionSequence = ++focusArbitrationSequence;"),
            copy_code.find('copyStatus.textContent = "Copying illustrative sample…";'),
            copy_code.find("await navigator.clipboard.writeText(sample.value);"),
            copy_code.find("if (actionSequence !== focusArbitrationSequence) return;", copy_code.find("await navigator.clipboard.writeText(sample.value);")),
            copy_code.find("copyStatus.textContent = \"Illustrative sample copied. No task was submitted.\";"),
        ]
        if any(position < 0 for position in copy_order) or copy_order != sorted(copy_order):
            errors.append("Copy must announce pending state, await clipboard, ignore stale completion and only then announce success")
        catch_start = copy_code.find("} catch {")
        failure_guard = copy_code.find("if (actionSequence !== focusArbitrationSequence) return;", catch_start)
        failure_focus = copy_code.find("sample.focus();", catch_start)
        failure_select = copy_code.find("sample.select();", catch_start)
        failure_status = copy_code.find("copyStatus.textContent = \"Clipboard unavailable.", catch_start)
        if min(catch_start, failure_guard, failure_focus, failure_select, failure_status) < 0 or not (catch_start < failure_guard < failure_focus < failure_select < failure_status):
            errors.append("Clipboard fallback must ignore stale work before focusing/selecting and reporting manual copy")
        if copy_code.count("sample.focus();") != 1 or copy_code.count("sample.select();") != 1:
            errors.append("Clipboard fallback must be the only Copy-path focus and selection operation")
        if len(re.findall(r'copyStatus\.textContent\s*=', copy_code)) != 3 or "status.textContent" in copy_code:
            errors.append("Copy pending, success and fallback must update only the separate copy-status channel")
        if "Illustrative sample copied. No task was submitted." not in copy_code or "Clipboard unavailable. The sample text is selected for manual copying." not in copy_code:
            errors.append("Clipboard success and fallback messages must remain distinct and truthful")
    if len(re.findall(r'copyStatus\.textContent\s*=', inline_script)) != 4:
        errors.append("Copy/select actions must have one pending state and exactly three terminal copy-status outcomes")
    for event_name, event_label in (("pointerdown", "Pointer interaction"), ("focusin", "Keyboard/programmatic focus change")):
        event_handler = re.search(r'document.addEventListener\("' + event_name + r'"[^\n]*\{([^}]*)\},\s*true\);', inline_script, re.S)
        if len(re.findall(r'document\.addEventListener\("' + event_name + r'"', inline_script)) != 1:
            errors.append(event_label + " must have exactly one document-level focus-arbitration listener")
        elif not event_handler or event_handler.group(1).strip() != "focusArbitrationSequence += 1;":
            errors.append(event_label + " must invalidate pending clipboard fallback in the capture phase")
    picker_keydown_handler = re.search(r'picker.addEventListener\("keydown",\s*event\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    if len(re.findall(r'picker\.addEventListener\("keydown"', inline_script)) != 1:
        errors.append("Native picker keyboard activation must have exactly one focus-arbitration listener")
    elif not picker_keydown_handler or not re.search(
            r'if\s*\(\s*event\.key\s*===\s*" "\s*\|\|\s*event\.key\s*===\s*"Enter"\s*\|\|\s*event\.key\s*===\s*"Spacebar"\s*\)\s*\{\s*focusArbitrationSequence\s*\+=\s*1;\s*\}',
            picker_keydown_handler.group(1)):
        errors.append("Space/Enter keyboard activation must invalidate pending clipboard fallback before the native picker default action")
    picker_click_handler = re.search(r'picker.addEventListener\("click",\s*\(\)\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    if len(re.findall(r'picker\.addEventListener\("click"', inline_script)) != 1:
        errors.append("Native picker activation must have exactly one focus-arbitration invalidation listener")
    elif not picker_click_handler or picker_click_handler.group(1).strip() != "focusArbitrationSequence += 1;":
        errors.append("Native picker activation must invalidate pending clipboard fallback before the chooser opens")
    selection_handler = re.search(r'picker.addEventListener\("change",\s*\(\)\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    reject_selection = re.search(r'function rejectSelection\(message\)\s*\{(.*?)\n  \}', inline_script, re.S)
    focus_sensitive_handlers = (
        ("Selection", selection_handler.group(1) if selection_handler else ""),
        ("Rejection", reject_selection.group(1) if reject_selection else ""),
        ("Cancellation", cancel_handler.group(1) if cancel_handler else ""),
    )
    for handler_name, handler_code in focus_sensitive_handlers:
        if not handler_code:
            errors.append(handler_name + " handler is missing; keyboard focus continuity cannot be checked")
        elif re.search(r'\b(?:focus|blur)\s*\(', handler_code):
            errors.append(handler_name + " outcomes must not forcibly redirect keyboard focus from the file picker")
    selection_code = selection_handler.group(1) if selection_handler else ""
    if not selection_code.strip().startswith("focusArbitrationSequence += 1;"):
        errors.append("Picker change must invalidate pending clipboard fallback before reading selection state")
    if cancel_handler and not cancel_handler.group(1).strip().startswith("focusArbitrationSequence += 1;"):
        errors.append("Picker cancellation must invalidate pending clipboard fallback before resetting the chooser")
    empty_start = selection_code.find("if (incoming.length === 0) {")
    empty_end = selection_code.find("\n    }", empty_start) if empty_start >= 0 else -1
    empty_block = selection_code[empty_start:empty_end] if empty_end >= 0 else ""
    empty_order = [
        empty_block.find('status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";'),
        empty_block.find('picker.value = "";'),
        empty_block.find("return;"),
    ]
    candidates_at = selection_code.find("const candidates = [...selected, ...additions];")
    if empty_start < 0 or empty_end < 0 or any(position < 0 for position in empty_order) or empty_order != sorted(empty_order) or any(token in empty_block for token in ("selected.splice", "renderFiles()", "fileList.")) or candidates_at < 0 or empty_start > candidates_at:
        errors.append("Empty selection must report the unchanged count, reset the chooser and return before inventory mutation or rendering")
    if empty_block and (len(re.findall(r'\bstatus\.textContent\s*=', empty_block)) != 1 or re.search(r'\bstatus\.textContent\s*\+=', empty_block)):
        errors.append("Each empty picker change must replace the shared task-status message exactly once")
    if "Selected-file inventory cleared; 0 entries remain." not in inline_script:
        errors.append("Clear action must announce that zero inventory entries remain")
    if "Clipboard unavailable. The sample text is selected for manual copying." not in inline_script:
        errors.append("Clipboard failure must announce the manual-copy fallback")
    if "Select and copy the illustrative sample text." not in inline_script:
        errors.append("Select-text action must announce the sample-selection outcome")
    editor_input = re.search(r'editor.addEventListener\("input",\s*\(\)\s*=>\s*\{(.*?)\}\);', inline_script, re.S)
    if not editor_input or "updateSourceCount()" not in editor_input.group(1) or "status.textContent" in editor_input.group(1):
        errors.append("Typing must update the source counter without spamming the shared live status region")

    editor_input_handlers = re.findall(
        r'editor.addEventListener\("input",\s*\(\)\s*=>\s*\{(.*?)\}\);',
        inline_script, re.S,
    )
    if len(editor_input_handlers) != 1 or re.sub(r"\s+", "", editor_input_handlers[0]) != "updateSourceCount();":
        errors.append("Draft input handler must call only the source-counter updater; it must not touch inventory, sample, picker or task state")
    source_counter = re.search(r"function updateSourceCount\(\)\s*\{(.*?)\n  \}", inline_script, re.S)
    if not source_counter:
        errors.append("Source counter updater is missing")
    else:
        counter_code = source_counter.group(1)
        if not re.search(
            r'document\.getElementById\("sourceCount"\)\.textContent\s*=\s*editor\.value\.length\.toLocaleString\("en-US"\)\s*\+\s*" / 65,536 code units";',
            counter_code,
        ):
            errors.append("Source counter must display the editor's UTF-16 code-unit length and must not derive from another value")
        if re.search(r"\b(?:selected|picker|sample|status|fileList|clearButton)\b|\b(?:fetch|sendBeacon|localStorage|sessionStorage|indexedDB)\b", counter_code):
            errors.append("Source counter updater must not read or mutate file, sample, task, persistence or network state")
    editor_value_reads = list(re.finditer(r"\beditor\.value\b", inline_script))
    if len(editor_value_reads) != 1 or not source_counter or not (
        source_counter.start(1) <= editor_value_reads[0].start() <= source_counter.end(1)
    ):
        errors.append("Draft source may be read only by the source counter; it must not feed handoff or inventory")
    if re.search(r'(?:\beditor|document\.getElementById\(["\']sourceEditor["\']\))\.value\s*=', inline_script):
        errors.append("Draft editor contents must not be programmatically replaced during the page session")
    if inline_script.count('"sourceEditor"') + inline_script.count("'sourceEditor'") != 1:
        errors.append("Draft editor DOM reference must remain limited to its single page-session binding")
    editor_aliases = re.findall(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*editor\s*;", inline_script)
    if any(re.search(r"\b" + re.escape(alias) + r"\.value\b", inline_script) for alias in editor_aliases):
        errors.append("Draft editor aliases must not read or replace source outside the counter")

    # The inventory is a stable named list whose children are replaced as one state snapshot.
    render_match = re.search(r"function renderFiles\(\)\s*\{(.*?)\n  \}", inline_script, re.S)
    if not render_match:
        errors.append("Inventory renderer is missing; dynamic list semantics cannot be checked")
    else:
        render_code = render_match.group(1)
        if not render_code.lstrip().startswith("fileList.replaceChildren();"):
            errors.append("Every inventory render must replace stale children before constructing the current state")
        empty_branch = re.search(r"if \(!selected\.length\)\s*\{(.*?)\}\s*else\s*\{", render_code, re.S)
        populated_branch = re.search(r"\}\s*else\s*\{(.*?)\n    \}", render_code, re.S)
        if not empty_branch:
            errors.append("Empty inventory state must have its own list-item placeholder branch")
        else:
            empty_code = empty_branch.group(1)
            if not all(token in empty_code for token in (
                'document.createElement("div")', 'empty.className = "empty";',
                'empty.setAttribute("role", "listitem");',
                'empty.textContent = "No files selected.";', "fileList.append(empty);",
            )):
                errors.append("Empty inventory must expose one visible, named list item rather than an unstructured message")
            if "aria-hidden" in empty_code or "aria-live" in empty_code:
                errors.append("Empty-state list item must remain exposed in the named list and must not become another live region")
        if not populated_branch:
            errors.append("Populated inventory state must render its entries as list items")
        else:
            populated_code = populated_branch.group(1)
            if not all(token in populated_code for token in (
                "for (const file of selected)", 'document.createElement("div")',
                'row.setAttribute("role", "listitem");',
                'name.className = "file-name";', 'name.dir = "auto";',
                "name.textContent = displayFileName(file.name);",
                'size.className = "file-size";', "size.textContent = formatBytes(file.size);",
                "row.append(name, size);", "fileList.append(row);",
            )):
                errors.append("Each populated inventory entry must be one exposed list item with its safely rendered filename and exact size")
            if "aria-hidden" in populated_code or "aria-live" in populated_code:
                errors.append("Populated list items must remain exposed and must not create duplicate live announcements")
        clear_state = render_code.find("clearButton.disabled = selected.length === 0;")
        append_positions = [render_code.find("fileList.append(empty);"), render_code.find("fileList.append(row);")]
        if clear_state < 0 or render_code.count("clearButton.disabled =") != 1 or any(p < 0 or p > clear_state for p in append_positions):
            errors.append("Clear-button disabled state must be derived once from the final inventory after rendering either list state")
    if len(re.findall(r'\.setAttribute\("role", "listitem"\)', inline_script)) != 2:
        errors.append("Only the empty placeholder and populated inventory rows may be generated as list items")
    if not re.search(r'<h2\b(?=[^>]*\bid=["\']filesHeading["\'])[^>]*>\s*2\. File inventory\s*</h2>', html, re.I):
        errors.append("The dynamic inventory list must retain its visible section heading as its accessible name")
    if not re.search(r'updateSourceCount\(\);\s*renderFiles\(\);', inline_script):
        errors.append("Initial empty inventory must be rendered through the same semantic renderer used by later state changes")

    # Selection feedback has one dedicated channel; copy feedback remains separate.
    live_region_tags = re.findall(r'<[a-z][^>]*(?:aria-live\s*=|role\s*=\s*["\']status["\'])[^>]*>', html, re.I)
    live_region_ids = []
    for tag in live_region_tags:
        match = re.search(r'\bid=["\']([^"\']+)["\']', tag, re.I)
        live_region_ids.append(match.group(1) if match else "")
    if sorted(live_region_ids) != ["copyStatus", "status"]:
        errors.append("Only the task-status and separate copy-status regions may be live announcement channels")
    task_status_tag = re.search(r'<div\b(?=[^>]*\bid=["\']status["\'])[^>]*>', html, re.I)
    if (not task_status_tag
            or not re.search(r'\brole=["\']status["\']', task_status_tag.group(0), re.I)
            or not re.search(r'\baria-live=["\']polite["\']', task_status_tag.group(0), re.I)
            or not re.search(r'\baria-atomic=["\']true["\']', task_status_tag.group(0), re.I)):
        errors.append("Task feedback must be one explicitly polite, atomic status region")
    elif (re.search(r'\b(?:hidden|inert)\b', task_status_tag.group(0), re.I)
            or re.search(r'\baria-hidden=["\']true["\']', task_status_tag.group(0), re.I)
            or re.search(r'\bstyle=["\'][^"\']*display\s*:\s*none', task_status_tag.group(0), re.I)):
        errors.append("Task status region must remain exposed and available for announcements")
    if not re.search(
            r'<div\b(?=[^>]*\bid=["\']status["\'])[^>]*>\s*Your draft has not been submitted\.\s*</div>',
            html, re.I):
        errors.append("Task status region must have a truthful initial message before any chooser outcome occurs")
    if len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', inline_script)) != 5:
        errors.append("All five chooser outcomes must announce once through the single task-status channel")
    if (len(re.findall(r'\bstatus\.textContent\s*=', inline_script)) != 5
            or re.search(r'\bstatus\.textContent\s*\+=', inline_script)):
        errors.append("Every task-status update across all chooser outcomes must replace prior feedback; appending can preserve stale announcements")
    if len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', selection_code)) != 2 or "copyStatus" in selection_code:
        errors.append("Accepted and empty selection feedback must use the task-status channel exactly once per outcome")
    if reject_selection and len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', reject_selection.group(1))) != 1:
        errors.append("Rejected selection must update the task-status channel exactly once")
    if cancel_handler and len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', cancel_handler.group(1))) != 1:
        errors.append("Chooser cancellation must update the task-status channel exactly once")
    if cancel_handler:
        cancel_feedback = 'status.textContent = "File selection cancelled; inventory remains at " + describeEntryCount(selected.length) + ".";'
        if cancel_feedback not in cancel_handler.group(1) or re.search(r'\bstatus\.textContent\s*\+=', cancel_handler.group(1)):
            errors.append("Chooser cancellation must replace feedback with an unchanged committed-inventory count, without implying additions or removals")
    success_mutation = selection_code.find("selected.splice(0, selected.length, ...candidates);")
    success_render = selection_code.find("renderFiles();", success_mutation)
    success_announce = selection_code.find("status.textContent =", success_mutation)
    if min(success_mutation, success_render, success_announce) < 0 or not success_mutation < success_render < success_announce:
        errors.append("Accepted selection feedback must follow the committed inventory update and rendered list")
    accepted_feedback = 'status.textContent = "Added " + describeEntryCount(additions.length) + "; inventory now contains " + describeEntryCount(selected.length) + ". Re-selecting a file adds another entry to the metadata-only inventory; file contents were not read or uploaded.";'
    accepted_reset = selection_code.find('picker.value = "";', success_announce)
    if (selection_code.count("status.textContent =") != 2
            or len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', selection_code)) != 2
            or re.search(r'\bstatus\.textContent\s*\+=', selection_code)
            or selection_code.count(accepted_feedback) != 1):
        errors.append("Accepted and empty outcomes must each replace task status exactly once with their own truthful feedback")
    if min(success_mutation, success_render, success_announce, accepted_reset) < 0 or not success_mutation < success_render < success_announce < accepted_reset:
        errors.append("Accepted feedback must follow commit and render, then reset the picker; no success may be published for uncommitted inventory")

    rejection = re.search(r"function rejectSelection\(message\)\s*\{(.*?)\}", inline_script, re.S)
    if not rejection or 'picker.value = "";' not in rejection.group(1) or "No entries from this selection were added" not in rejection.group(1) or "inventory remains at " not in rejection.group(1) or "describeEntryCount(selected.length)" not in rejection.group(1):
        errors.append("Rejected file batches must report zero additions, reset the picker and preserve the exact existing inventory count")
    elif rejection.group(1).find('picker.value = "";') > rejection.group(1).find("status.textContent ="):
        errors.append("Rejected file batches must reset the picker before reporting the unchanged inventory")
    elif any(token in rejection.group(1) for token in ("selected.splice", "renderFiles()", "fileList.")):
        errors.append("Rejected file batches must report only; they must not mutate or rerender inventory state")
    if rejection:
        reject_code = rejection.group(1)
        exact_rejection_feedback = re.search(
            r'status\.textContent\s*=\s*message\s*\+\s*" No entries from this selection were added; inventory remains at "\s*'
            r'\+\s*describeEntryCount\(selected\.length\)\s*\+\s*"\.";',
            reject_code,
        )
        if not exact_rejection_feedback:
            errors.append("Rejected-batch feedback must replace prior status with zero additions and the exact committed inventory count")
        if len(re.findall(r'\bstatus\.textContent\s*(?:\+=|=)', reject_code)) != 1:
            errors.append("Each rejected batch must publish exactly one replacement status, never append stale feedback")
        if re.search(r'\b(?:incoming|additions|candidates)\b', reject_code):
            errors.append("Rejected-batch feedback must not derive its count or claims from rejected candidate entries")

    if inline_script.count('rejectSelection("Selection rejected:') != 4:
        errors.append("Every file-selection rejection path must use the atomic rejection helper")
    if "const additions = incoming;" not in selection_code or "const candidates = [...selected, ...additions];" not in selection_code or "selected.splice(0, selected.length, ...candidates);" not in selection_code:
        errors.append("Explicit repeated selections must append every incoming entry without deduplication")
    if "Re-selecting a file adds another entry" not in inline_script:
        errors.append("Repeated-selection behavior must be disclosed to the user")
    if "function describeEntryCount(count)" not in inline_script or 'count === 1 ? " entry" : " entries"' not in inline_script or "describeEntryCount(additions.length)" not in selection_code or 'inventory now contains " + describeEntryCount(selected.length)' not in selection_code or "Added " not in inline_script or "to the metadata-only inventory;" not in inline_script or "file contents were not read or uploaded." not in inline_script:
        errors.append("Accepted batches must report the batch delta and resulting inventory count with grammatical wording and preserve the metadata-only boundary")
    clear_start = inline_script.find('clearButton.addEventListener("click"')
    clear_end = inline_script.find("});", clear_start)
    clear_block = inline_script[clear_start:clear_end]
    clear_order = [clear_block.find('selected.splice(0, selected.length);'), clear_block.find('picker.value = "";'), clear_block.find("renderFiles();"), clear_block.find('"Selected-file inventory cleared; 0 entries remain."')]
    if clear_start < 0 or any(position < 0 for position in clear_order) or clear_order != sorted(clear_order):
        errors.append("Clear-selection must empty inventory, reset picker, render empty state, then announce the clear")
    clear_focus_order = [
        clear_block.find('picker.value = "";'),
        clear_block.find("picker.focus();"),
        clear_block.find("renderFiles();"),
        clear_block.find("status.textContent = inventoryWasEmpty"),
    ]
    if (clear_block.count("picker.focus();") != 1
            or inline_script.count("picker.focus();") != 1
            or any(position < 0 for position in clear_focus_order)
            or clear_focus_order != sorted(clear_focus_order)):
        errors.append("Clear must reset the chooser, return focus to the enabled picker once, render the new inventory, then announce the outcome")
    clear_empty_guard = re.search(
        r'const inventoryWasEmpty = selected\.length === 0;\s*'
        r'if \(!inventoryWasEmpty\) \{\s*selected\.splice\(0, selected\.length\);\s*\}',
        clear_block,
    )
    if not clear_empty_guard:
        errors.append("Clear must mutate committed inventory only when it was non-empty before the action")
    if not re.search(r'if \(!inventoryWasEmpty\) renderFiles\(\);', clear_block):
        errors.append("A no-op Clear must not rerender or imply an inventory transition")
    if not re.search(
        r'status\.textContent = inventoryWasEmpty\s*'
        r'\? "Inventory is already empty; no entries were cleared\."\s*'
        r': "Selected-file inventory cleared; 0 entries remain\.";?',
        clear_block,
    ):
        errors.append("Clear feedback must distinguish an already-empty no-op from clearing a populated inventory")

    # Clear availability is a projection of committed inventory, never a second state.
    disabled_writes = re.findall(r'\bclearButton\.disabled\s*=', inline_script)
    if len(disabled_writes) != 1 or not render_match or "clearButton.disabled = selected.length === 0;" not in render_match.group(1):
        errors.append("Clear availability must have one source of truth: derive disabled from current inventory only inside renderFiles")
    clear_projection = render_match.group(1).find("clearButton.disabled = selected.length === 0;") if render_match else -1
    if clear_projection < 0 or render_match.group(1).find("fileList.append(empty);") > clear_projection or render_match.group(1).find("fileList.append(row);") > clear_projection:
        errors.append("Clear availability must be projected after the empty or populated list has been rendered")
    if not reject_selection or "describeEntryCount(selected.length)" not in reject_selection.group(1):
        errors.append("Rejected batches must derive their unchanged count from the preserved inventory, not rejected candidates")
    if not cancel_handler or "describeEntryCount(selected.length)" not in cancel_handler.group(1):
        errors.append("Cancellation must derive its unchanged count from the preserved inventory")
    empty_status = 'status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";'
    if empty_status not in selection_code:
        errors.append("An empty chooser change must report the exact current inventory count")
    if 'inventory now contains " + describeEntryCount(selected.length)' not in selection_code:
        errors.append("Accepted append and repeated selections must announce the resulting combined inventory count")
    if "additions.some(file => file.size > MAX_FILE)" not in inline_script or "total > MAX_TOTAL" not in inline_script or ">= MAX_FILE" in inline_script or ">= MAX_TOTAL" in inline_script:
        errors.append("Exact per-file and aggregate size boundaries must be inclusive")
    selection_code = selection_handler.group(1) if selection_handler else ""
    validation_order = [
        selection_code.find("if (candidates.length > MAX_FILES)"),
        selection_code.find("if (additions.some(file => !/\\.(txt|csv)$/i.test(file.name)))"),
        selection_code.find("if (additions.some(file => file.size > MAX_FILE))"),
        selection_code.find("const total = candidates.reduce((sum, file) => sum + file.size, 0);"),
        selection_code.find("if (total > MAX_TOTAL)"),
        selection_code.find("selected.splice(0, selected.length, ...candidates);"),
    ]
    if any(position < 0 for position in validation_order) or validation_order != sorted(validation_order):
        errors.append("Selection validation precedence must be count, extension, per-file size, aggregate size, then inventory mutation")
    if "combined inventory may contain no more than 5 entries." not in selection_code:
        errors.append("Entry-count rejection must identify the combined inventory and five-entry limit")
    if "each file must be 256 KiB or smaller." not in selection_code:
        errors.append("Per-file rejection must identify the 256 KiB limit")
    if "combined inventory must not exceed 1 MiB." not in selection_code or "combined selection must not exceed 1 MiB" in selection_code:
        errors.append("Aggregate rejection must identify the combined inventory and 1 MiB limit")
    if "const total = candidates.reduce((sum, file) => sum + file.size, 0);" not in selection_code:
        errors.append("Aggregate byte total must include existing inventory and incoming entries")
    if "selected.splice(0, selected.length, ...candidates);" in selection_code and selection_code.find("selected.splice(0, selected.length, ...candidates);") < selection_code.find("if (total > MAX_TOTAL)"):
        errors.append("Selection inventory must not mutate before all batch validations pass")
    # File-picker, inventory and clear actions may handle File metadata only.
    # They must remain completely independent of the editable draft and generic sample.
    selection_code = selection_handler.group(1) if selection_handler else ""
    render_code = render_match.group(1) if render_match else ""
    clear_match = re.search(r'clearButton.addEventListener\("click",\s*\(\)\s*=>\s*\{(.*?)\n  \}\);', inline_script, re.S)
    clear_code = clear_match.group(1) if clear_match else ""
    if not clear_code.strip().startswith("focusArbitrationSequence += 1;"):
        errors.append("Clear must invalidate pending clipboard fallback before returning focus to the picker")
    reject_code = reject_selection.group(1) if reject_selection else ""
    cancel_code = cancel_handler.group(1) if cancel_handler else ""
    file_scopes = {
        "File-selection handler": selection_code,
        "Inventory renderer": render_code,
        "Inventory clear handler": clear_code,
        "Selection rejection helper": reject_code,
        "Selection cancellation handler": cancel_code,
    }
    draft_aliases = re.findall(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*editor\s*;", inline_script)
    sample_aliases = re.findall(
        r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*document\.getElementById\([\"']sampleReport[\"']\)\s*;",
        inline_script,
    )
    forbidden_file_scope = re.compile(
        r"\b(?:editor|sourceEditor|sourceCount|sample|sampleReport|copySample|selectSample|copyStatus|navigator|FileReader|Blob)\b"
        + ("|" + "|".join(re.escape(alias) for alias in draft_aliases + sample_aliases) if draft_aliases or sample_aliases else ""),
        re.I,
    )
    for scope_name, scope_code in file_scopes.items():
        if not scope_code:
            errors.append(scope_name + " is missing; metadata provenance cannot be checked")
        elif forbidden_file_scope.search(scope_code) or re.search(r"document\.getElementById\([\"'](?:sourceEditor|sampleReport)[\"']\)", scope_code):
            errors.append(scope_name + " must not read or mutate the draft editor or generic sample")
        file_aliases = re.findall(
            r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:incoming|additions|candidates|selected)\s*\[[^\]]+\]\s*;",
            scope_code,
        )
        disallowed_metadata = re.search(
            r"\b(?:file|candidate|addition|incomingFile)\.(?!name\b|size\b)[A-Za-z_$][\w$]*"
            r"|\b(?:incoming|additions|candidates|selected)\s*\[[^\]]+\]\.(?!name\b|size\b)[A-Za-z_$][\w$]*",
            scope_code,
        )
        if disallowed_metadata or any(
            re.search(r"\b" + re.escape(alias) + r"\.(?!name\b|size\b)[A-Za-z_$][\w$]*", scope_code)
            for alias in file_aliases
        ):
            errors.append(scope_name + " may inspect only selected-file name and size metadata")
        if re.search(r"\b(?:FileReader|Blob)\b|\.(?:text|arrayBuffer|stream)\s*\(|\.slice\s*\(", scope_code, re.I):
            errors.append(scope_name + " must not read or derive file content")
    if "const incoming = Array.from(picker.files || []);" not in selection_code:
        errors.append("File selection must enumerate only the explicitly chosen picker entries")
    if not all(token in selection_code for token in ("file.name", "file.size")):
        errors.append("File-selection validation must use the original filename and exact byte-size metadata")

    # The selected array is the sole inventory authority. Only a fully validated
    # picker change may append a batch; only Clear may empty it. Rendering and
    # feedback are projections and must never mutate or retain a writable alias.
    selected_aliases = re.findall(
        r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*selected\s*;",
        inline_script,
    )
    selected_aliases += re.findall(
        r"(?<![.$\w])([A-Za-z_$][\w$]*)\s*=\s*selected\s*(?:;|,|\))",
        inline_script,
    )
    selected_aliases = sorted(set(alias for alias in selected_aliases if alias != "selected"))
    selected_targets = ["selected"] + selected_aliases
    selected_target_pattern = r"(?:\b" + "|".join(re.escape(name) for name in selected_targets) + r"\b)"
    selected_mutator = re.compile(
        selected_target_pattern + r"\s*\.\s*(?:push|pop|shift|unshift|splice|sort|reverse|copyWithin|fill)\s*\("
    )
    selected_index_write = re.compile(selected_target_pattern + r"\s*\[[^\]]+\]\s*(?:=(?!=)|\+\+|--)")
    selected_length_write = re.compile(selected_target_pattern + r"\s*\.\s*length\s*(?:=(?!=)|\+\+|--)")
    selected_escape = re.compile(
        r"\b(?:Object\.assign|Object\.defineProperty|Reflect\.set)\s*\(\s*" + selected_target_pattern
        + r"|\b(?:window|globalThis|document)\.[A-Za-z_$][\w$]*\s*=\s*" + selected_target_pattern
        + r"|\b[A-Za-z_$][\w$]*\s*\(\s*" + selected_target_pattern + r"\s*[,)]"
        + r"|\b(?:return|yield)\s+" + selected_target_pattern
    )
    selected_assignments = list(re.finditer(r"\bselected\s*(?:=(?!=)|\+=|-=)", inline_script))
    selected_reassignments = [
        match for match in selected_assignments
        if not re.search(r"\b(?:const|let|var)\s+$", inline_script[max(0, match.start() - 20):match.start()])
    ]
    selection_mutations = list(selected_mutator.finditer(selection_code))
    clear_mutations = list(selected_mutator.finditer(clear_code))
    all_mutations = list(selected_mutator.finditer(inline_script))
    expected_selection_mutation = "selected.splice(0, selected.length, ...candidates);"
    expected_clear_mutation = "selected.splice(0, selected.length);"
    if selected_aliases:
        errors.append("Inventory array must not be retained through writable local aliases")
    if selected_escape.search(inline_script):
        errors.append("Inventory array must not escape to external state or unknown mutating code")
    if selected_reassignments or selected_index_write.search(inline_script) or selected_length_write.search(inline_script):
        errors.append("Inventory state must not be reassigned or mutated through indexed/length writes")
    if len(all_mutations) != 2 or len(selection_mutations) != 1 or len(clear_mutations) != 1:
        errors.append("Only accepted picker selection and Clear may mutate the inventory array")
    if selection_code.count(expected_selection_mutation) != 1 or clear_code.count(expected_clear_mutation) != 1:
        errors.append("Picker selection must append the validated candidate snapshot and Clear must empty the inventory")
    selection_start = inline_script.find(selection_code)
    clear_start = inline_script.find(clear_code, selection_start + len(selection_code))
    for match in all_mutations:
        in_selection = bool(selection_start >= 0 and selection_start <= match.start() and match.end() <= selection_start + len(selection_code))
        in_clear = bool(clear_start >= 0 and clear_start <= match.start() and match.end() <= clear_start + len(clear_code))
        if not (in_selection or in_clear):
            errors.append("Inventory mutation is forbidden outside accepted picker selection and Clear")
            break
    if render_code and (selected_mutator.search(render_code) or selected_index_write.search(render_code) or selected_length_write.search(render_code)):
        errors.append("Inventory renderer must be a read-only projection of committed inventory")
    if reject_code and (selected_mutator.search(reject_code) or selected_index_write.search(reject_code) or selected_length_write.search(reject_code)):
        errors.append("Selection rejection must not mutate committed inventory")
    if cancel_code and (selected_mutator.search(cancel_code) or selected_index_write.search(cancel_code) or selected_length_write.search(cancel_code)):
        errors.append("Selection cancellation must not mutate committed inventory")
    if len(re.findall(r"\bconst\s+selected\s*=\s*\[\s*\]\s*;", inline_script)) != 1:
        errors.append("Inventory authority must be initialized exactly once as the page-session selected array")
    if "const candidates = [...selected, ...additions];" not in selection_code:
        errors.append("Candidate inventory must be a snapshot of committed entries plus the explicit incoming batch")

    # Source and inventory lifecycle must match the session-only UI claims.
    if "Your draft stays in this page session." not in html or "Reloading this page discards the draft." not in html:
        errors.append("Source lifecycle must disclose session-only handling and reload discard")
    if "Draft source and selected-file metadata exist only in the current page session." not in html:
        errors.append("Source and inventory session lifetime must be explicit")
    if not editor_input or "updateSourceCount()" not in editor_input.group(1) or "editor.value =" in editor_input.group(1):
        errors.append("Source edits must update only the counter; no hidden source reset or persistence")
    if '  updateSourceCount();\n  renderFiles();' not in inline_script:
        errors.append("Initial source counter must be populated after listener setup")
    if 'const selected = [];' not in inline_script or "empty.textContent = \"No files selected.\";" not in inline_script or '  renderFiles();' not in inline_script:
        errors.append("Initial inventory must render its truthful empty state")
    selection_code = selection_handler.group(1) if selection_handler else ""
    success_order = [
        selection_code.find("selected.splice(0, selected.length, ...candidates);"),
        selection_code.find("renderFiles();", selection_code.find("selected.splice(0, selected.length, ...candidates);")),
        selection_code.find("inventory now contains "),
        selection_code.find('picker.value = "";', selection_code.find("inventory now contains ")),
    ]
    if any(position < 0 for position in success_order) or success_order != sorted(success_order):
        errors.append("Accepted selections must render, report addition, then reset the chooser")
    if cancel_handler and any(token in cancel_handler.group(1) for token in ("selected.splice", "renderFiles()", "fileList.")):
        errors.append("Chooser cancellation must report only; it must not mutate inventory state")
    if not cancel_handler or "inventory remains at " not in cancel_handler.group(1) or "describeEntryCount(selected.length)" not in cancel_handler.group(1):
        errors.append("Chooser cancellation must report the unchanged inventory count")
    # Counts are projections, not independent state. Every visible entry count must
    # come directly from the committed inventory, except the accepted batch delta.
    count_sources = re.findall(r"(?<!function )describeEntryCount\(([^()]*)\)", inline_script)
    if sorted(count_sources) != sorted(["selected.length"] * 4 + ["additions.length"]):
        errors.append("Inventory entry counts must use committed selected.length for current state and additions.length only for the accepted batch delta")
    if render_code and re.search(r"\b(?:incoming|additions|candidates)\b", render_code):
        errors.append("Inventory renderer must project only committed selected entries, never picker candidates or a pending batch")
    if "No new entries added; inventory remains at " not in inline_script or "describeEntryCount(selected.length)" not in inline_script:
        errors.append("An empty change event must report zero additions and the unchanged combined-inventory count")
    if copy_handler and any(token in copy_handler.group(1) for token in ("sourceEditor", "filePicker", "fileList", "selected.length", "selected[", "selected.splice", "editor.value")):
        errors.append("Generic sample handoff must remain independent of current draft and inventory")
    if cancel_handler:
        cancel_code = cancel_handler.group(1)
        cancel_order = [cancel_code.find('picker.value = "";'), cancel_code.find("status.textContent =")]
        if any(position < 0 for position in cancel_order) or cancel_order != sorted(cancel_order):
            errors.append("Chooser cancellation must reset the picker before reporting the unchanged inventory")
        if any(token in cancel_code for token in ("selected.splice", "renderFiles()", "fileList.")):
            errors.append("Chooser cancellation must report only; it must not mutate inventory state")

    # Picker lifecycle is a single event channel. Every terminal path resets the
    # native chooser exactly once, and each outcome publishes one task-status update.
    if len(re.findall(r'picker\.addEventListener\("change"', inline_script)) != 1:
        errors.append("File-picker change lifecycle must have exactly one registered handler")
    if len(re.findall(r'picker\.addEventListener\("cancel"', inline_script)) != 1:
        errors.append("File-picker cancellation lifecycle must have exactly one registered handler")
    if len(re.findall(r'\bpicker\.value\s*=', inline_script)) != 5:
        errors.append("Picker lifecycle must reset exactly once for empty, accepted, rejected, cancelled and cleared outcomes")
    if selection_handler:
        change_resets = re.findall(r'\bpicker\.value\s*=', selection_code)
        empty_reset = empty_block.count('picker.value = "";')
        accepted_reset = selection_code.count('picker.value = "";') - empty_reset
        accepted_status = selection_code.find('status.textContent = "Added "')
        accepted_reset_at = selection_code.find('picker.value = "";', accepted_status)
        if len(change_resets) != 2 or empty_reset != 1 or accepted_reset != 1:
            errors.append("Change handler must reset once in each mutually exclusive empty and accepted path")
        if accepted_status < 0 or accepted_reset_at < accepted_status:
            errors.append("Accepted selection must publish its committed outcome before resetting the picker")
    if reject_selection and reject_selection.group(1).count('picker.value = "";') != 1:
        errors.append("Rejected selection must reset the picker exactly once")
    if cancel_handler and cancel_handler.group(1).count('picker.value = "";') != 1:
        errors.append("Cancelled selection must reset the picker exactly once")
    if clear_match and clear_code.count('picker.value = "";') != 1:
        errors.append("Clear must reset the picker exactly once")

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
