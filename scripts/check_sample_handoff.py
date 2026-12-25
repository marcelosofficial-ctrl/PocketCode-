#!/usr/bin/env python3
"""Static provenance and immutability checks for the illustrative handoff."""
import re


EXPECTED_SAMPLE = """POCKETCODE — ILLUSTRATIVE INTAKE SUMMARY
Status: DRAFT ONLY — NOT SUBMITTED
Execution: UNAVAILABLE IN THIS PREVIEW
Source: No source text from your draft is included
Inputs: No selected-file metadata from your draft is included
This generic example contains no details from your draft.
Python execution: NOT RUN
Files uploaded: NONE
Output artifacts: NONE
Execution ID: NONE
Evidence: No process or runtime facts observed.

Review this intake-only example. Suggest what evidence a real execution report should include. Do not infer code has run."""

SAMPLE_ELEMENT = r'document\.getElementById\(["\']sampleReport["\']\)'


def check_sample_handoff(html: str) -> list[str]:
    errors: list[str] = []
    matches = list(re.finditer(
        r'<textarea\b([^>]*)id=["\']sampleReport["\']([^>]*)>(.*?)</textarea\s*>',
        html, re.I | re.S,
    ))
    if len(matches) != 1:
        return ["Sample handoff must exist exactly once as a static textarea"]
    attrs = matches[0].group(1) + matches[0].group(2)
    if matches[0].group(3) != EXPECTED_SAMPLE:
        errors.append("Sample handoff must remain the exact fixed generic literal, with no draft or file-derived content")
    if not re.search(r"\breadonly(?:\s|$)", attrs, re.I):
        errors.append("Fixed sample must remain natively read-only")

    scripts = re.findall(r"<script\b(?![^>]*\bsrc\s*=)[^>]*>(.*?)</script\s*>", html, re.I | re.S)
    script = "\n".join(scripts)
    copy_matches = list(re.finditer(
        r'document\.getElementById\(["\']copySample["\']\)\.addEventListener\(["\']click["\'],\s*async\s*\(\)\s*=>\s*\{(.*?)\n  \}\);',
        script, re.S,
    ))
    select_matches = list(re.finditer(
        r'document\.getElementById\(["\']selectSample["\']\)\.addEventListener\(["\']click["\'],\s*\(\)\s*=>\s*\{(.*?)\n  \}\);',
        script, re.S,
    ))
    if len(re.findall(SAMPLE_ELEMENT, script)) != 2:
        errors.append("Only the Copy and Select handlers may obtain the fixed sample textarea")
    if len(copy_matches) != 1:
        errors.append("Copy action must have exactly one auditable click handler")
    else:
        code = copy_matches[0].group(1)
        if not re.search(r'const sample = document\.getElementById\(["\']sampleReport["\']\);', code):
            errors.append("Copy action must bind its source directly to the fixed sample textarea")
        if code.count("navigator.clipboard.writeText(") != 1 or "navigator.clipboard.writeText(sample.value);" not in code:
            errors.append("Clipboard payload must be exactly the fixed sample textarea value")
        if re.search(r"\b(?:editor|picker|fileList|clearButton|status|sourceEditor|filePicker)\b|\bselected\s*(?:\.|\[)", code):
            errors.append("Copy action must not read draft, file inventory, picker or task-status state")
        if re.search(r"\b(?:submit|requestSubmit|dispatchEvent|fetch|XMLHttpRequest|sendBeacon)\s*\(", code, re.I):
            errors.append("Copy action must not submit, dispatch or transmit task data")
        if re.search(r"\bsample\.(?:value|textContent|innerHTML)\s*=", code):
            errors.append("Copy action must not mutate the fixed sample content")
    if len(select_matches) != 1:
        errors.append("Select action must have exactly one auditable click handler")
    else:
        code = select_matches[0].group(1)
        if not re.search(r'const sample = document\.getElementById\(["\']sampleReport["\']\);', code):
            errors.append("Select action must bind directly to the fixed sample textarea")
        if not all(token in code for token in ("sample.focus();", "sample.select();")):
            errors.append("Select action may focus and select only the fixed sample textarea")
        if re.search(r"\b(?:editor|picker|fileList|clearButton|status|sourceEditor|filePicker)\b|\bselected\s*(?:\.|\[)", code):
            errors.append("Select action must not read draft, file inventory, picker or task-status state")
        if re.search(r"\b(?:submit|requestSubmit|dispatchEvent|fetch|XMLHttpRequest|sendBeacon)\s*\(", code, re.I):
            errors.append("Select action must not submit, dispatch or transmit task data")
        if re.search(r"\bsample\.(?:value|textContent|innerHTML)\s*=", code):
            errors.append("Select action must not mutate the fixed sample content")

    # Catch assignments through either a local sample alias or a direct DOM lookup.
    dynamic_assignment = re.compile(
        r'''\b(?:sample|document\.getElementById\(["']sampleReport["']\))\.(?:value|textContent|innerHTML)\s*='''
    )
    if dynamic_assignment.search(script):
        errors.append("No script path may assign or dynamically populate the fixed sample content")
    sample_aliases = re.findall(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*sample\s*;", script)
    for alias in sample_aliases:
        alias_assignment = re.compile(
            rf"\b{re.escape(alias)}\.(?:value|textContent|innerHTML)\s*="
        )
        if alias_assignment.search(script):
            errors.append("No alias may assign or dynamically populate the fixed sample content")
            break
    script_without_expected_refs = re.sub(SAMPLE_ELEMENT, "", script)
    if re.search(r"\bsampleReport\b", script_without_expected_refs):
        errors.append("Sample textarea reference must remain confined to its two explicit action handlers")
    return errors
