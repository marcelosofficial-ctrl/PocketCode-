"""Regression tests for the mobile intake preview's static safety checker."""
import importlib.util
import re
from pathlib import Path
import unittest

CHECKER = Path(__file__).with_name("check_mobile_prototype.py").resolve()
spec = importlib.util.spec_from_file_location("mobile_checker", CHECKER)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)

HTML_FIXTURE = Path(__file__).resolve().parents[1] / "prototypes/mobile-runner/index.html"
VALID = HTML_FIXTURE.read_text(encoding="utf-8")


class MobilePrototypeCheckerTests(unittest.TestCase):
    def test_accepts_bounded_intake_markup(self):
        self.assertEqual(module.check_html(VALID), [])

    def test_rejects_enabled_run(self):
        html = VALID.replace('id="runButton" type="button" disabled', 'id="runButton" type="button"')
        self.assertIn("Run must remain disabled", module.check_html(html))

    def test_rejects_network_access(self):
        errors = module.check_html(VALID.replace("sample.select();", "fetch('/execute');"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_browser_persistence(self):
        errors = module.check_html(VALID.replace("sample.select();", "localStorage.setItem('x','y');"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_missing_file_picker_label(self):
        errors = module.check_html(re.sub(r'<label class="hint" for="filePicker">.*?</label>', '', VALID, count=1, flags=re.S))
        self.assertTrue(any("associated label" in error for error in errors))

    def test_rejects_missing_source_label(self):
        errors = module.check_html(re.sub(r'<label class="hint" for="sourceEditor">.*?</label>', '', VALID, count=1, flags=re.S))
        self.assertTrue(any("sourceEditor" in error for error in errors))

    def test_rejects_file_content_read_api(self):
        errors = module.check_html(VALID.replace("sample.select();", "file.arrayBuffer();"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_live_draft_claim_in_sample(self):
        needle = "No source text from your draft is included"
        self.assertIn(needle, VALID)
        html = VALID.replace(needle, "Source: User source included", 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Illustrative handoff" in error for error in module.check_html(html)))

    def test_rejects_missing_extension_validation(self):
        html = VALID.replace(r"additions.some(file => !/\.(txt|csv)$/i.test(file.name))", "true")
        self.assertTrue(any("extension allowlist" in error for error in module.check_html(html)))

    def test_rejects_missing_file_limits(self):
        errors = module.check_html(VALID.replace("256 KiB", "unlimited"))
        self.assertTrue(any("256 KiB" in error for error in errors))

    def test_rejects_duplicate_ids(self):
        errors = module.check_html(VALID.replace("</button>", '</button><i id="status"></i>', 1))
        self.assertTrue(any("Duplicate HTML IDs" in error for error in errors))

    def test_rejects_external_assets(self):
        errors = module.check_html(VALID.replace("<script>", '<script src="https://example.invalid/app.js">'))
        self.assertTrue(any("External script loading" in error for error in errors))

    def test_rejects_missing_copy_fallback(self):
        errors = module.check_html(VALID.replace("sample.select();", "console.log('copy');"))
        self.assertTrue(any("selectable-text fallback" in error for error in module.check_html(VALID.replace("sample.select();", "console.log('copy');"))))

    def test_rejects_non_atomic_rejection_handler(self):
        html = VALID.replace("function rejectSelection(message) {", "function rejectSelection(message) { selected.splice(0, selected.length);")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not mutate" in error for error in module.check_html(html)))

    def test_rejects_a_rejection_path_that_bypasses_helper(self):
        call = 'rejectSelection("Selection rejected: the combined inventory may contain no more than 5 entries.");'
        html = VALID.replace(call, 'status.textContent = "Selection rejected: the combined inventory may contain no more than 5 entries.";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("atomic rejection helper" in error for error in module.check_html(html)))

    def test_rejects_early_inventory_mutation(self):
        html = VALID.replace('if (total > MAX_TOTAL) {', 'selected.splice(0, selected.length, ...candidates);\n    if (total > MAX_TOTAL) {')
        self.assertTrue(any("must not mutate before" in error for error in module.check_html(html)))

    def test_rejects_clear_without_picker_reset(self):
        old = """      selected.splice(0, selected.length);
    }
    picker.value = \"\";
    picker.focus();"""
        html = VALID.replace(old, """      selected.splice(0, selected.length);
    }
    picker.focus();""")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear must reset the picker exactly once" in error for error in module.check_html(html)))

    def test_rejects_exclusive_size_boundary(self):
        html = VALID.replace("file.size > MAX_FILE", "file.size >= MAX_FILE")
        self.assertTrue(any("inclusive" in error for error in module.check_html(html)))

    def test_requires_reselection_to_be_explicitly_retained(self):
        html = VALID.replace("Re-selecting a file adds another entry", "Duplicate selections are ignored")
        self.assertTrue(any("Repeated-selection behavior" in error for error in module.check_html(html)))

    def test_rejects_aggregate_exclusive_boundary(self):
        html = VALID.replace("total > MAX_TOTAL", "total >= MAX_TOTAL")
        self.assertTrue(any("inclusive" in error for error in module.check_html(html)))

    def test_rejects_count_message_that_omits_existing_inventory(self):
        html = VALID.replace("combined inventory may contain no more than 5 entries.", "choose no more than 5 files.")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Entry-count rejection" in error for error in module.check_html(html)))

    def test_rejects_aggregate_message_that_misstates_scope(self):
        html = VALID.replace("combined inventory must not exceed 1 MiB.", "combined selection must not exceed 1 MiB")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Aggregate rejection" in error for error in module.check_html(html)))

    def test_rejects_per_file_message_that_omits_256_kib_limit(self):
        html = VALID.replace("each file must be 256 KiB or smaller.", "file is too large.")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Per-file rejection" in error for error in module.check_html(html)))

    def test_rejects_aggregate_total_that_omits_existing_inventory(self):
        html = VALID.replace("candidates.reduce((sum, file) => sum + file.size, 0)", "additions.reduce((sum, file) => sum + file.size, 0)")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Aggregate byte total" in error for error in module.check_html(html)))

    def test_rejects_unstable_size_validation_precedence(self):
        html = VALID.replace(
            "if (additions.some(file => !/\\.(txt|csv)$/i.test(file.name))) {",
            "if (additions.some(file => file.size > MAX_FILE)) {\n      rejectSelection(\"Selection rejected: each file must be 256 KiB or smaller.\");\n      return;\n    }\n    if (additions.some(file => !/\\.(txt|csv)$/i.test(file.name))) {",
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("validation precedence" in error for error in module.check_html(html)))

    def test_rejects_per_file_check_that_revalidates_existing_entries(self):
        html = VALID.replace("additions.some(file => file.size > MAX_FILE)", "candidates.some(file => file.size > MAX_FILE)")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("validation precedence" in error or "per-file size" in error for error in module.check_html(html)))

    def test_rejects_inventory_without_named_live_list_semantics(self):
        html = VALID.replace('role="list" aria-labelledby="filesHeading"', 'role="list"')
        self.assertTrue(any("named semantic list" in error for error in module.check_html(html)))

    def test_rejects_typing_that_updates_shared_live_status(self):
        html = VALID.replace('''    updateSourceCount();
  });''', '''    updateSourceCount();
    status.textContent = "Draft edited";
  });''')
        self.assertTrue(any("without spamming" in error for error in module.check_html(html)))

    def test_rejects_missing_narrow_screen_layout(self):
        html = VALID.replace(".lower{grid-template-columns:1fr}", "")
        self.assertTrue(any("Narrow-screen layout" in error for error in module.check_html(html)))

    def test_rejects_missing_source_instructions(self):
        html = re.sub(r'<p class="hint" id="sourceHelp">.*?</p>', '', VALID, count=1, flags=re.S)
        self.assertTrue(any("input and session-limit instructions" in error for error in module.check_html(html)))

    def test_rejects_missing_five_file_count_enforcement(self):
        html = VALID.replace("if (candidates.length > MAX_FILES) {", "if (false) {")
        self.assertTrue(any("candidates.length > MAX_FILES" in error for error in module.check_html(html)))

    def test_rejects_dynamically_loaded_script(self):
        html = VALID.replace("<script>", '<script src="/unexpected.js">')
        self.assertTrue(any("External script loading" in error for error in module.check_html(html)))

    def test_rejects_clipboard_read_access(self):
        html = VALID.replace("sample.select();", "navigator.clipboard.readText();")
        self.assertTrue(any("Forbidden" in error for error in module.check_html(html)))

    def test_rejects_dynamic_import(self):
        html = VALID.replace("sample.select();", "import('/unapproved.js');")
        self.assertTrue(any("Forbidden" in error for error in module.check_html(html)))

    def test_rejects_drag_drop_file_capture(self):
        html = VALID.replace("sample.select();", 'document.addEventListener("drop", handleDrop);')
        self.assertTrue(any("Forbidden" in error for error in module.check_html(html)))

    def test_rejects_linked_asset_reference(self):
        html = VALID.replace("</head>", '<link rel="stylesheet" href="/extra.css"></head>')
        self.assertTrue(any("Externally loaded asset" in error for error in module.check_html(html)))

    def test_rejects_run_script_reference(self):
        html = VALID.replace("updateSourceCount();", 'document.getElementById("runButton").disabled = false; updateSourceCount();', 1)
        self.assertTrue(any("must not enable or attach execution behavior" in error for error in module.check_html(html)))


    def test_rejects_missing_chooser_cancellation_feedback(self):
        old = """picker.addEventListener(\"cancel\", () => {
    focusArbitrationSequence += 1;
    picker.value = \"\";
    status.textContent = \"File selection cancelled; inventory remains at \" + describeEntryCount(selected.length) + \".\";
  });"""
        html = VALID.replace(old, "")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Chooser cancellation" in error for error in module.check_html(html)))

    def test_rejects_zero_byte_file_policy_regression(self):
        html = VALID.replace("if (additions.some(file => file.size > MAX_FILE)) {", "if (additions.some(file => file.size === 0)) { rejectSelection('Empty file'); return; }\n    if (additions.some(file => file.size > MAX_FILE)) {")
        self.assertTrue(any("Zero-byte files must not be rejected" in error for error in module.check_html(html)))

    def test_requires_browser_accurate_source_length_wording(self):
        html = VALID.replace("UTF-16 code units", "characters").replace("0 / 65,536 code units", "0 / 65,536 characters")
        self.assertTrue(any("UTF-16 code-unit limit" in error for error in module.check_html(html)))

    def test_requires_copy_fallback_to_focus_and_select_sample(self):
        html = VALID.replace("sample.focus();\n      sample.select();", "sample.focus();")
        self.assertTrue(any("focus and select" in error for error in module.check_html(html)))

    def test_rejects_copy_success_claim_before_clipboard_write(self):
        html = VALID.replace("      await navigator.clipboard.writeText(sample.value);\n", "")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("wait for the clipboard write" in error for error in module.check_html(html)))

    def test_rejects_missing_file_picker_help_reference(self):
        html = VALID.replace('aria-describedby="filePickerHelp fileRules"', 'aria-describedby="filePickerHelp"')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("format/size instructions" in error for error in module.check_html(html)))

    def test_rejects_duplicate_inventory_live_announcements(self):
        html = VALID.replace('id="fileList" role="list" aria-labelledby="filesHeading"', 'id="fileList" role="list" aria-labelledby="filesHeading" aria-live="polite"')
        self.assertTrue(any("duplicate announcements" in error for error in module.check_html(html)))

    def test_requires_polite_atomic_task_and_copy_status_regions(self):
        html = VALID.replace('id="copyStatus" role="status" aria-live="polite" aria-atomic="true"', 'id="copyStatus" role="status" aria-live="assertive" aria-atomic="false"')
        self.assertTrue(any("polite, atomic status regions" in error for error in module.check_html(html)))

    def test_rejects_character_counter_unit_mismatch(self):
        html = VALID.replace('" / 65,536 code units";', '" / 65,536 characters";')
        self.assertTrue(any("UTF-16 code-unit limit" in error for error in module.check_html(html)))

    def test_requires_empty_selection_feedback(self):
        html = VALID.replace('status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";', 'status.textContent = "Nothing selected.";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection" in error for error in module.check_html(html)))

    def test_requires_clear_feedback(self):
        html = VALID.replace('"Selected-file inventory cleared; 0 entries remain."', '""')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear-selection must empty inventory" in error for error in module.check_html(html)))

    def test_rejects_rejection_helper_that_mutates_inventory(self):
        html = VALID.replace('picker.value = "";\n    status.textContent = message', 'picker.value = "";\n    selected.splice(0, selected.length);\n    status.textContent = message')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not mutate or rerender inventory" in error for error in module.check_html(html)))

    def test_requires_grammatical_exact_accepted_entry_count(self):
        html = VALID.replace('(count === 1 ? " entry" : " entries")', '" selection entry/entries"')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("grammatical wording" in error for error in module.check_html(html)))

    def test_rejects_accepted_status_that_implies_file_content_import(self):
        html = VALID.replace("file contents were not read or uploaded.", "file contents were imported.")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("metadata-only boundary" in error for error in module.check_html(html)))

    def test_rejected_batch_status_says_no_incoming_entries_were_added(self):
        html = VALID.replace(
            "No entries from this selection were added; inventory remains at ",
            "Selection rejected; inventory remains at ",
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Rejected file batches must report zero additions" in error for error in module.check_html(html)))

    def test_rejected_batch_feedback_uses_exact_committed_count(self):
        html = VALID.replace(
            'describeEntryCount(selected.length) + ".";',
            'describeEntryCount(0) + ".";',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact committed inventory count" in error for error in module.check_html(html)))

    def test_rejected_batch_feedback_never_uses_candidate_count(self):
        html = VALID.replace(
            'describeEntryCount(selected.length) + ".";',
            'describeEntryCount(candidates.length) + ".";',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact committed inventory count" in error for error in module.check_html(html)))

    def test_repeated_rejections_replace_instead_of_accumulating_status(self):
        html = VALID.replace(
            'status.textContent = message + " No entries from this selection were added;',
            'status.textContent += message + " No entries from this selection were added;',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace prior status" in error for error in module.check_html(html)))

    def test_rejection_helper_cannot_emit_a_second_status_update(self):
        html = VALID.replace(
            'describeEntryCount(selected.length) + ".";',
            'describeEntryCount(selected.length) + ".";\n    status.textContent = "Rejected."; ',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exactly one replacement status" in error for error in module.check_html(html)))

    def test_every_rejection_path_must_use_the_atomic_helper(self):
        html = VALID.replace(
            'rejectSelection("Selection rejected: the combined inventory may contain no more than 5 entries.");',
            'status.textContent = "Selection rejected: the combined inventory may contain no more than 5 entries."; ',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("atomic rejection helper" in error for error in module.check_html(html)))


    def test_requires_clipboard_fallback_feedback(self):
        html = VALID.replace('Clipboard unavailable. The sample text is selected for manual copying.', 'Clipboard failed.')
        self.assertTrue(any("Clipboard failure must announce" in error for error in module.check_html(html)))

    def test_requires_select_text_feedback(self):
        html = VALID.replace('Select and copy the illustrative sample text.', 'Text selected.')
        self.assertTrue(any("Select-text action must announce" in error for error in module.check_html(html)))


    def test_accepts_associated_label_as_editor_accessible_name(self):
        self.assertEqual(module.check_html(VALID), [])

    def test_rejects_textarea_without_label_or_aria_label(self):
        html = re.sub(r'<label class="hint" for="sourceEditor">.*?</label>', '', VALID, count=1)
        html = html.replace('id="sourceEditor" aria-describedby=', 'id="sourceEditor" aria-label="" aria-describedby=')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("associated label" in error for error in module.check_html(html)))

    def test_requires_source_counter_to_be_associated_with_editor(self):
        html = VALID.replace('aria-describedby="sourceHelp sourceCount"', 'aria-describedby="sourceHelp"')
        self.assertTrue(any("session-limit instructions" in error for error in module.check_html(html)))

    def test_requires_picker_selection_explanation_and_rules(self):
        html = VALID.replace('aria-describedby="filePickerHelp fileRules"', 'aria-describedby="fileRules"')
        self.assertTrue(any("selection explanation" in error for error in module.check_html(html)))

    def test_distinguishes_accept_filter_from_validation(self):
        html = VALID.replace("Chooser filter: .txt and .csv (not content validation).", "Allowed: .txt and .csv.")
        self.assertTrue(any("filter must be distinguished" in error for error in module.check_html(html)))

    def test_clear_returns_focus_before_disabling_itself(self):
        old = """    picker.value = \"\";
    picker.focus();
    if (!inventoryWasEmpty) renderFiles();"""
        new = """    picker.value = \"\";
    if (!inventoryWasEmpty) renderFiles();
    picker.focus();"""
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("return focus" in error for error in module.check_html(html)))

    def test_rejects_picker_focus_steal_after_selection(self):
        old = '    picker.value = "";\n  });\n  picker.addEventListener("cancel"'
        replacement = '    picker.value = "";\n    picker.focus();\n  });\n  picker.addEventListener("cancel"'
        html = VALID.replace(old, replacement)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Selection outcomes must not forcibly redirect" in error for error in module.check_html(html)))

    def test_rejects_focus_steal_to_unrelated_control(self):
        html = VALID.replace('    picker.value = "";\n  });\n  picker.addEventListener("cancel"', '    picker.value = "";\n    document.getElementById("sampleReport").focus();\n  });\n  picker.addEventListener("cancel"')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Selection outcomes must not forcibly redirect" in error for error in module.check_html(html)))

    def test_rejects_focus_steal_from_rejection_handler(self):
        html = VALID.replace('  function rejectSelection(message) {\n    picker.value = "";', '  function rejectSelection(message) {\n    picker.value = "";\n    editor.focus();')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Rejection outcomes must not forcibly redirect" in error for error in module.check_html(html)))

    def test_rejects_focus_steal_from_cancellation_handler(self):
        old = 'picker.addEventListener("cancel", () => {\n    focusArbitrationSequence += 1;\n    picker.value = "";'
        new = old + '\n    editor.focus();'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("forcibly redirect" in error for error in module.check_html(html)))

    def test_rejects_clear_focus_after_rerender(self):
        old = '    picker.value = "";\n    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        new = '    picker.value = "";\n    if (!inventoryWasEmpty) renderFiles();\n    picker.focus();'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("return focus" in error for error in module.check_html(html)))

    def test_rejects_negative_tabindex_focus_override(self):
        html = VALID.replace('<textarea class="editor"', '<textarea tabindex="-1" class="editor"')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("natural DOM keyboard order" in error for error in module.check_html(html)))

    def test_rejects_positive_tabindex_or_autofocus(self):
        html = VALID.replace('<textarea class="editor"', '<textarea autofocus tabindex="2" class="editor"')
        self.assertTrue(any("natural DOM keyboard order" in error for error in module.check_html(html)))

    def test_rejects_hero_copy_that_implies_file_attachment(self):
        html = VALID.replace("review metadata for files you select", "review the files you choose to attach", 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Task-intake copy must describe metadata review" in error for error in module.check_html(html)))

    def test_rejects_file_picker_copy_that_implies_content_validation(self):
        html = VALID.replace("Only the filename extension is checked; MIME labels and file contents are not inspected.", "File MIME types and contents are validated.", 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("filename-extension-only checking" in error for error in module.check_html(html)))

    def test_requires_starter_code_disclosure(self):
        html = VALID.replace("Example starter code — editable only; not executed or connected to selected files.", "Python code")
        self.assertTrue(any("Starter source" in error for error in module.check_html(html)))

    def test_requires_file_inventory_execution_boundary(self):
        html = VALID.replace("Selected files are not attached to the source or available to Python in this preview.", "Files selected here are inputs.")
        self.assertTrue(any("not imply selected files are executable inputs" in error for error in module.check_html(html)))

    def test_handoff_must_exclude_draft_source_and_file_metadata(self):
        html = VALID.replace("No selected-file metadata from your draft is included", "Inputs: file list included")
        errors = module.check_html(html)
        self.assertTrue(any("no draft file metadata" in error for error in errors))

    def test_handoff_must_identify_generic_example(self):
        html = VALID.replace("This generic example contains no details from your draft.", "This is your report.")
        self.assertTrue(any("identify itself as generic" in error for error in module.check_html(html)))

    def test_handoff_prompt_must_request_future_evidence_requirements(self):
        html = VALID.replace("Suggest what evidence a real execution report should include.", "Review my task and fix it.")
        self.assertTrue(any("future evidence requirements" in error for error in module.check_html(html)))

    def test_rejects_missing_session_and_reload_lifecycle_disclosure(self):
        html = VALID.replace("Reloading this page discards the draft.", "Drafts remain available.")
        self.assertTrue(any("reload discard" in error for error in module.check_html(html)))

    def test_rejects_source_counter_without_initialization(self):
        html = VALID.replace("  updateSourceCount();\n  renderFiles();", "  renderFiles();")
        self.assertTrue(any("Initial source counter" in error for error in module.check_html(html)))

    def test_rejects_file_picker_not_reset_after_success(self):
        html = VALID.replace('picker.value = "";\n  });\n  picker.addEventListener("cancel"', '/* picker retained */\n  });\n  picker.addEventListener("cancel"')
        self.assertTrue(any("Accepted selections must render" in error for error in module.check_html(html)))

    def test_rejects_cancellation_that_mutates_inventory(self):
        old = 'picker.addEventListener("cancel", () => {\n    focusArbitrationSequence += 1;\n    picker.value = "";\n    status.textContent = "File selection cancelled; inventory remains at " + describeEntryCount(selected.length) + ".";'
        new = 'picker.addEventListener("cancel", () => {\n    focusArbitrationSequence += 1;\n    picker.value = "";\n    selected.splice(0, selected.length);\n    status.textContent = "File selection cancelled; inventory remains at " + describeEntryCount(selected.length) + ".";'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must report only" in error for error in module.check_html(html)))

    def test_rejects_cancellation_without_picker_reset(self):
        html = VALID.replace('    picker.value = "";\n    status.textContent = "File selection cancelled; inventory remains at "', '    status.textContent = "File selection cancelled; inventory remains at "')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Chooser cancellation must reset" in error for error in module.check_html(html)))

    def test_rejects_cancellation_reset_after_status(self):
        old = '    picker.value = "";\n    status.textContent = "File selection cancelled; inventory remains at "'
        replacement = '    status.textContent = "File selection cancelled; inventory remains at " + describeEntryCount(selected.length) + ".";\n    picker.value = "";'
        html = VALID.replace(old, replacement)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Chooser cancellation must reset" in error for error in module.check_html(html)))

    def test_rejects_rejection_without_picker_reset(self):
        html = VALID.replace('    picker.value = "";\n    status.textContent = message', '    status.textContent = message')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Rejected file batches must report zero additions" in error for error in module.check_html(html)))

    def test_rejects_rejection_reset_after_status(self):
        html = VALID.replace('    picker.value = "";\n    status.textContent = message', '    status.textContent = message + " No entries from this selection were added; inventory remains at " + describeEntryCount(selected.length) + ".";\n    picker.value = "";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Rejected file batches must reset the picker before reporting" in error for error in module.check_html(html)))

    def test_rejects_draft_coupled_generic_handoff(self):
        html = VALID.replace('const sample = document.getElementById("sampleReport");', 'const sample = document.getElementById("sampleReport"); const draft = editor.value;')
        self.assertTrue(any("remain independent" in error for error in module.check_html(html)))

    def test_rejects_missing_file_metadata_session_disclosure(self):
        html = VALID.replace("Draft source and selected-file metadata exist only in the current page session.", "File details are temporary.")
        self.assertTrue(any("session lifetime must be explicit" in error for error in module.check_html(html)))

    def test_rejects_header_that_cannot_wrap_on_narrow_screens(self):
        html = VALID.replace(".top{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;row-gap:10px;padding:22px 0}", ".top{display:flex;align-items:center;justify-content:space-between;flex-wrap:nowrap;padding:22px 0}")
        self.assertTrue(any("Header must wrap" in error for error in module.check_html(html)))

    def test_rejects_unshrinkable_native_file_picker(self):
        html = VALID.replace(".file-input{min-width:0;flex:1 1 220px;max-width:100%;font-size:12px;color:var(--muted)}", ".file-input{min-width:auto;flex:0 0 auto;max-width:100%;font-size:12px;color:var(--muted)}")
        self.assertTrue(any("Native file picker must be shrinkable" in error for error in module.check_html(html)))

    def test_rejects_filename_that_cannot_wrap(self):
        html = VALID.replace(".file-name{min-width:0;overflow-wrap:anywhere;white-space:normal;font-weight:700;unicode-bidi:isolate}", ".file-name{min-width:0;overflow-wrap:normal;white-space:normal;font-weight:700;unicode-bidi:isolate}")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Long selected filenames must wrap" in error for error in module.check_html(html)))

    def test_rejects_missing_file_input_focus_indicator(self):
        html = VALID.replace("button:focus-visible,textarea:focus-visible,input:focus-visible", "button:focus-visible,textarea:focus-visible")
        self.assertTrue(any("Keyboard focus indicators" in error for error in module.check_html(html)))

    def test_rejects_file_rows_that_do_not_stack_on_small_screens(self):
        html = VALID.replace(".file-row{align-items:flex-start;flex-direction:column;gap:3px}", ".file-row{align-items:flex-start;gap:3px}")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("file rows must stack" in error for error in module.check_html(html)))


    def test_rejects_untrusted_filename_html_insertion(self):
        html = VALID.replace("name.textContent = displayFileName(file.name);", "name.innerHTML = file.name;")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Forbidden" in error or "textContent rendering path" in error for error in module.check_html(html)))

    def test_requires_visible_escaping_for_filename_controls_and_bidi(self):
        html = VALID.replace("return name.replace(/", "return name.replaceAll(/")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Filename formatter" in error for error in module.check_html(html)))

    def test_requires_filename_direction_isolation(self):
        html = VALID.replace('name.dir = "auto";', "")
        self.assertTrue(any("Filename direction" in error for error in module.check_html(html)))
        html = VALID.replace("unicode-bidi:isolate", "unicode-bidi:normal")
        self.assertTrue(any("direction must be isolated" in error for error in module.check_html(html)))

    def test_extension_validation_uses_original_filename(self):
        html = VALID.replace(".test(file.name)", ".test(displayFileName(file.name))")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("extension allowlist" in error for error in module.check_html(html)))

    def test_rejects_ellipsized_filename_presentation(self):
        html = VALID.replace(".file-name{min-width:0;overflow-wrap:anywhere;white-space:normal;font-weight:700;unicode-bidi:isolate}", ".file-name{min-width:0;overflow-wrap:anywhere;white-space:nowrap;text-overflow:ellipsis;font-weight:700;unicode-bidi:isolate}")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must wrap" in error or "must not ellipsize" in error for error in module.check_html(html)))

    def test_rejects_filename_unicode_normalization(self):
        html = VALID.replace("return name.replace(/", 'return name.normalize("NFC").replace(/')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("without normalization" in error for error in module.check_html(html)))

    def test_requires_exact_labeled_byte_sizes(self):
        html = VALID.replace('const formatBytes = bytes => "Size: " + bytes.toLocaleString("en-US") + " bytes";', 'const formatBytes = bytes => Math.round(bytes / 1024) + " KiB";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact, unrounded byte counts" in error for error in module.check_html(html)))

    def test_accepted_status_distinguishes_batch_delta_from_resulting_inventory_count(self):
        html = VALID.replace('inventory now contains " + describeEntryCount(selected.length)', 'inventory now contains " + describeEntryCount(additions.length)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("batch delta and resulting inventory count" in error for error in module.check_html(html)))

    def test_empty_change_status_reports_unchanged_inventory_count(self):
        html = VALID.replace('status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";', 'status.textContent = "No new entries added; inventory remains empty.";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection" in error for error in module.check_html(html)))

    def test_clear_status_reports_zero_remaining_entries(self):
        html = VALID.replace('Selected-file inventory cleared; 0 entries remain.', 'Selected-file inventory cleared.')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("zero inventory entries remain" in error for error in module.check_html(html)))

    def test_rejection_status_reports_preserved_inventory_count(self):
        html = VALID.replace('describeEntryCount(selected.length)', 'selected.length', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact existing inventory count" in error for error in module.check_html(html)))

    def test_cancellation_status_reports_unchanged_inventory_count(self):
        html = VALID.replace('File selection cancelled; inventory remains at " + describeEntryCount(selected.length)', 'File selection cancelled; inventory unchanged.')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Chooser cancellation must report the unchanged inventory count" in error for error in module.check_html(html)))

    def test_cancellation_feedback_replaces_instead_of_appending(self):
        html = VALID.replace('status.textContent = "File selection cancelled; inventory remains at "', 'status.textContent += "File selection cancelled; inventory remains at "')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace feedback with an unchanged committed-inventory count" in error for error in module.check_html(html)))

    def test_cancellation_feedback_does_not_claim_inventory_was_added_or_removed(self):
        html = VALID.replace('File selection cancelled; inventory remains at ', 'File selection cancelled; 0 entries were removed; inventory remains at ')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace feedback with an unchanged committed-inventory count" in error for error in module.check_html(html)))

    def test_empty_change_returns_without_mutating_or_rendering_inventory(self):
        old = '      picker.value = "";\n      return;\n    }\n    // Keep each explicit selection entry;'
        replacement = '      renderFiles();\n      picker.value = "";\n      return;\n    }\n    // Keep each explicit selection entry;'
        html = VALID.replace(old, replacement)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection" in error for error in module.check_html(html)))

    def test_empty_change_requires_early_return(self):
        old = '      picker.value = "";\n      return;\n    }\n    // Keep each explicit selection entry;'
        replacement = '      picker.value = "";\n    }\n    // Keep each explicit selection entry;'
        html = VALID.replace(old, replacement)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection" in error for error in module.check_html(html)))

    def test_empty_change_resets_picker_before_return(self):
        old = '      picker.value = "";\n      return;\n    }\n    // Keep each explicit selection entry;'
        replacement = '      picker.focus();\n      return;\n    }\n    // Keep each explicit selection entry;'
        html = VALID.replace(old, replacement)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection" in error for error in module.check_html(html)))

    def test_empty_change_replaces_status_instead_of_appending(self):
        html = VALID.replace('status.textContent = "No new entries added; inventory remains at "', 'status.textContent += "No new entries added; inventory remains at "', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace the shared task-status message exactly once" in error for error in module.check_html(html)))

    def test_empty_change_publishes_only_one_status_update(self):
        old = 'status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";'
        html = VALID.replace(old, old + '\n      status.textContent = "Still empty.";' , 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace the shared task-status message exactly once" in error for error in module.check_html(html)))

    def test_repeated_selection_appends_without_deduplication(self):
        html = VALID.replace("const candidates = [...selected, ...additions];", "const candidates = [...new Set([...selected, ...additions])];")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("without deduplication" in error for error in module.check_html(html)))

    def test_inventory_rows_display_each_selected_files_exact_byte_size(self):
        html = VALID.replace("size.textContent = formatBytes(file.size);", "size.textContent = formatBytes(0);")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact selected File.size metadata" in error for error in module.check_html(html)))


    def test_rejects_task_status_without_polite_atomic_semantics(self):
        html = VALID.replace('id="status" role="status" aria-live="polite" aria-atomic="true"', 'id="status" role="status" aria-live="assertive" aria-atomic="false"')
        self.assertTrue(any("polite, atomic status regions" in error for error in module.check_html(html)))

    def test_rejects_an_additional_live_announcement_channel(self):
        html = VALID.replace('<div class="file-list" id="fileList"', '<div aria-live="polite" id="extraAnnouncements"></div><div class="file-list" id="fileList"')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("announcement channels" in error for error in module.check_html(html)))

    def test_rejects_accepted_announcement_before_inventory_render(self):
        old = '    renderFiles();\n    status.textContent = "Added "'
        replacement = '    status.textContent = "Added "'
        html = VALID.replace(old, replacement, 1)
        html = html.replace(' + "file contents were not read or uploaded.";\n    picker.value = "";', ' + "file contents were not read or uploaded.";\n    renderFiles();\n    picker.value = "";', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("follow the committed inventory update" in error for error in module.check_html(html)))

    def test_rejects_duplicate_selection_status_writes(self):
        old = '    picker.value = "";\n  });\n  picker.addEventListener("cancel"'
        replacement = '    status.textContent += " Updated.";\n    picker.value = "";\n  });\n  picker.addEventListener("cancel"'
        html = VALID.replace(old, replacement, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("announce once" in error for error in module.check_html(html)))

    def test_accepted_feedback_must_replace_not_append_prior_status(self):
        html = VALID.replace('status.textContent = "Added " + describeEntryCount(additions.length)',
                             'status.textContent += "Added " + describeEntryCount(additions.length)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace task status exactly once" in error for error in module.check_html(html)))

    def test_accepted_feedback_must_be_published_only_once(self):
        marker = 'file contents were not read or uploaded.";'
        html = VALID.replace(marker, marker + '\n    status.textContent = "Selection accepted."; ', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace task status exactly once" in error for error in module.check_html(html)))

    def test_accepted_feedback_cannot_precede_inventory_commit(self):
        old = '    selected.splice(0, selected.length, ...candidates);\n    renderFiles();\n    status.textContent = "Added "'
        new = '    status.textContent = "Added " + describeEntryCount(additions.length) + "; inventory now contains " + describeEntryCount(selected.length) + ". Re-selecting a file adds another entry to the metadata-only inventory; file contents were not read or uploaded.";\n    selected.splice(0, selected.length, ...candidates);\n    renderFiles();\n    status.textContent = "Added "'
        html = VALID.replace(old, new, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("follow the committed inventory update" in error or "no success may be published" in error or "replace task status exactly once" in error for error in module.check_html(html)))

    def test_rejects_copy_status_used_for_selection_feedback(self):
        html = VALID.replace('status.textContent = "Added " + describeEntryCount(additions.length)', 'document.getElementById("copyStatus").textContent = "Added " + describeEntryCount(additions.length)')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("task-status channel" in error for error in module.check_html(html)))


    def test_rejects_inventory_render_without_clearing_stale_children(self):
        html = VALID.replace("    fileList.replaceChildren();", "    // stale inventory children retained", 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace stale children" in error for error in module.check_html(html)))

    def test_rejects_empty_inventory_placeholder_without_listitem_role(self):
        html = VALID.replace('empty.setAttribute("role", "listitem");', 'empty.setAttribute("aria-hidden", "true");')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty inventory must expose one visible" in error for error in module.check_html(html)))

    def test_rejects_populated_inventory_row_without_listitem_role(self):
        html = VALID.replace('row.setAttribute("role", "listitem");', 'row.setAttribute("role", "group");')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Each populated inventory entry must be one exposed list item" in error for error in module.check_html(html)))

    def test_rejects_missing_populated_filename_or_size_text(self):
        html = VALID.replace("size.textContent = formatBytes(file.size);", 'size.textContent = "";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Each populated inventory entry must be one exposed list item" in error for error in module.check_html(html)))

    def test_rejects_clear_disabled_state_not_derived_from_inventory(self):
        html = VALID.replace("clearButton.disabled = selected.length === 0;", "clearButton.disabled = false;")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear-button disabled state" in error for error in module.check_html(html)))

    def test_rejects_inventory_without_visible_accessible_heading(self):
        html = VALID.replace('<h2 id="filesHeading">2. File inventory</h2>', '<h2 id="filesHeading">Files</h2>')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("visible section heading" in error for error in module.check_html(html)))

    def test_rejects_clear_disabled_state_written_outside_inventory_renderer(self):
        html = VALID.replace('    picker.value = "";\n    status.textContent = message', '    picker.value = "";\n    clearButton.disabled = true;\n    status.textContent = message')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("one source of truth" in error for error in module.check_html(html)))

    def test_rejects_clear_state_derived_from_incoming_batch_instead_of_inventory(self):
        html = VALID.replace("clearButton.disabled = selected.length === 0;", "clearButton.disabled = incoming.length === 0;")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("one source of truth" in error for error in module.check_html(html)))

    def test_rejects_empty_selection_status_with_hardcoded_count(self):
        html = VALID.replace('status.textContent = "No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";', 'status.textContent = "No new entries added; inventory remains at 0 entries.";')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exact current inventory count" in error for error in module.check_html(html)))

    def test_rejects_cancellation_count_from_a_non_inventory_value(self):
        html = VALID.replace('File selection cancelled; inventory remains at " + describeEntryCount(selected.length)', 'File selection cancelled; inventory remains at " + describeEntryCount(0)')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("derive its unchanged count" in error for error in module.check_html(html)))

    def test_rejects_rejection_count_from_rejected_candidates(self):
        html = VALID.replace('" + describeEntryCount(selected.length) + ".";', '" + describeEntryCount(candidates.length) + ".";', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("preserved inventory" in error for error in module.check_html(html)))

    def test_rejects_clear_announcement_before_empty_inventory_render(self):
        old = '    if (!inventoryWasEmpty) renderFiles();\n    status.textContent = inventoryWasEmpty\n      ? "Inventory is already empty; no entries were cleared."\n      : "Selected-file inventory cleared; 0 entries remain.";'
        new = '    status.textContent = inventoryWasEmpty\n      ? "Inventory is already empty; no entries were cleared."\n      : "Selected-file inventory cleared; 0 entries remain.";\n    if (!inventoryWasEmpty) renderFiles();'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear-selection must empty inventory" in error for error in module.check_html(html)))



    def test_rejects_unresolved_accessibility_id_reference(self):
        html = VALID.replace('aria-describedby="filePickerHelp fileRules"', 'aria-describedby="filePickerHelp missingRules"')
        self.assertTrue(any("does not resolve: missingRules" in error for error in module.check_html(html)))

    def test_rejects_hidden_accessibility_description_target(self):
        html = VALID.replace('<p id="filePickerHelp">', '<p id="filePickerHelp" hidden>')
        self.assertTrue(any("target must remain exposed: filePickerHelp" in error for error in module.check_html(html)))

    def test_rejects_empty_accessibility_name_target(self):
        html = VALID.replace('<h2 id="filesHeading">2. File inventory</h2>', '<h2 id="filesHeading"></h2>')
        self.assertTrue(any("meaningful description or name: filesHeading" in error for error in module.check_html(html)))

    def test_rejects_accessibility_description_hidden_at_responsive_breakpoint(self):
        html = VALID.replace('</style>', '#fileRules{display:none}</style>')
        self.assertTrue(any("must not be hidden by responsive styling: fileRules" in error for error in module.check_html(html)))

    def test_clear_must_use_native_disabled_state_and_visible_name(self):
        html = VALID.replace('id="clearFiles" type="button" disabled', 'id="clearFiles" type="button" aria-disabled="true"')
        self.assertTrue(any("native disabled state" in error for error in module.check_html(html)))
        html = VALID.replace('id="clearFiles" type="button" disabled>Clear selection</button>', 'id="clearFiles" type="button" disabled></button>')
        self.assertTrue(any("visible accessible name" in error for error in module.check_html(html)))

    def test_rejects_associated_label_without_visible_name(self):
        html = VALID.replace('<label class="hint" for="filePicker">Select .txt or .csv files</label>', '<label class="hint" for="filePicker"> </label>')
        self.assertTrue(any("non-empty control names: filePicker" in error for error in module.check_html(html)))


    def test_sample_handoff_must_remain_natively_read_only(self):
        html = VALID.replace('id="sampleReport" readonly', 'id="sampleReport"')
        self.assertTrue(any("natively read-only" in error for error in module.check_html(html)))

    def test_sample_handoff_must_retain_its_accessible_name(self):
        html = VALID.replace('aria-label="Selectable illustrative AI handoff report"', 'aria-label=""')
        self.assertTrue(any("meaningful accessible name" in error for error in module.check_html(html)))

    def test_sample_handoff_must_not_simulate_readonly_with_aria(self):
        html = VALID.replace('id="sampleReport" readonly', 'id="sampleReport" aria-readonly="true" readonly')
        self.assertTrue(any("native readonly" in error for error in module.check_html(html)))

    def test_copy_button_must_keep_visible_accessible_name(self):
        html = VALID.replace('Copy example handoff</button>', '</button>')
        self.assertTrue(any("copySample must retain" in error for error in module.check_html(html)))

    def test_select_button_must_keep_visible_accessible_name(self):
        html = VALID.replace('Select text</button>', '</button>')
        self.assertTrue(any("selectSample must retain" in error for error in module.check_html(html)))

    def test_copy_button_must_not_override_its_visible_name(self):
        html = VALID.replace('id="copySample" type="button"', 'id="copySample" aria-label="Submit task" type="button"')
        self.assertTrue(any("must not override its visible" in error for error in module.check_html(html)))

    def test_copy_feedback_must_keep_its_own_polite_atomic_region(self):
        html = VALID.replace('id="copyStatus" role="status" aria-live="polite" aria-atomic="true"', 'id="copyStatus" role="status" aria-live="assertive" aria-atomic="false"')
        self.assertTrue(any("own polite, atomic status region" in error for error in module.check_html(html)))

    def test_clipboard_success_must_not_write_to_task_status(self):
        html = VALID.replace('copyStatus.textContent = "Illustrative sample copied.', 'status.textContent = "Illustrative sample copied.')
        self.assertTrue(any("separate copy-status channel" in error for error in module.check_html(html)))

    def test_clipboard_fallback_must_report_manual_copy_truthfully(self):
        html = VALID.replace('Clipboard unavailable. The sample text is selected for manual copying.', 'Clipboard failed.')
        self.assertTrue(any("success and fallback messages" in error for error in module.check_html(html)))

    def test_select_action_must_report_through_copy_status(self):
        html = VALID.replace('copyStatus.textContent = "Select and copy the illustrative sample text."', 'status.textContent = "Select and copy the illustrative sample text."')
        self.assertTrue(any("Select-text action" in error or "copy-status channel" in error for error in module.check_html(html)))


    def test_copy_announces_pending_state_before_clipboard_work(self):
        html = VALID.replace('copyStatus.textContent = "Copying illustrative sample…";', '')
        self.assertTrue(any("pending state" in error for error in module.check_html(html)))

    def test_copy_request_must_advance_action_sequence(self):
        html = VALID.replace('const actionSequence = ++focusArbitrationSequence;', 'const actionSequence = focusArbitrationSequence;')
        self.assertTrue(any("pending state" in error for error in module.check_html(html)))

    def test_copy_success_must_ignore_stale_completion(self):
        html = VALID.replace('if (actionSequence !== focusArbitrationSequence) return;\n      copyStatus.textContent = "Illustrative sample copied.', 'copyStatus.textContent = "Illustrative sample copied.')
        self.assertTrue(any("stale completion" in error for error in module.check_html(html)))

    def test_copy_failure_must_ignore_stale_completion_before_focus(self):
        html = VALID.replace('if (actionSequence !== focusArbitrationSequence) return;\n      sample.focus();', 'sample.focus();')
        self.assertTrue(any("ignore stale work before focusing" in error for error in module.check_html(html)))

    def test_select_action_must_invalidate_pending_copy(self):
        html = VALID.replace('focusArbitrationSequence += 1;\n    sample.focus();', 'sample.focus();')
        self.assertTrue(any("invalidate pending copy work" in error for error in module.check_html(html)))

    def test_select_action_must_invalidate_before_moving_focus(self):
        html = VALID.replace('focusArbitrationSequence += 1;\n    sample.focus();', 'sample.focus();\n    focusArbitrationSequence += 1;')
        self.assertTrue(any("invalidate pending work before focus" in error for error in module.check_html(html)))

    def test_copy_pending_feedback_must_precede_clipboard_await(self):
        old = '    copyStatus.textContent = "Copying illustrative sample…";\n    try {\n      if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error("Clipboard unavailable");\n      await navigator.clipboard.writeText(sample.value);'
        new = '    try {\n      if (!navigator.clipboard || !navigator.clipboard.writeText) throw new Error("Clipboard unavailable");\n      await navigator.clipboard.writeText(sample.value);\n      copyStatus.textContent = "Copying illustrative sample…";'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("announce pending state" in error for error in module.check_html(html)))

    def test_select_status_must_follow_focus_and_selection(self):
        html = VALID.replace('    sample.focus();\n    sample.select();\n    copyStatus.textContent = "Select and copy the illustrative sample text.";','    copyStatus.textContent = "Select and copy the illustrative sample text.";\n    sample.focus();\n    sample.select();')
        self.assertTrue(any("invalidate pending work before focus" in error for error in module.check_html(html)))

    def test_copy_fallback_status_must_follow_manual_selection(self):
        html = VALID.replace('      sample.select();\n      copyStatus.textContent = "Clipboard unavailable.', '      copyStatus.textContent = "Clipboard unavailable.')
        self.assertTrue(any("ignore stale work before focusing/selecting" in error for error in module.check_html(html)))

    def test_copy_select_actions_must_have_one_pending_and_three_terminal_states(self):
        html = VALID.replace('copyStatus.textContent = "Copying illustrative sample…";', 'status.textContent = "Copying illustrative sample…";')
        self.assertTrue(any("pending state and exactly three terminal" in error or "pending, success and fallback" in error for error in module.check_html(html)))


    def test_sample_actions_must_share_one_initialized_sequence(self):
        html = VALID.replace("let focusArbitrationSequence = 0;", "let focusArbitrationSequence;")
        self.assertTrue(any("one initialized sequence" in error for error in module.check_html(html)))



    def test_draft_input_handler_cannot_mutate_selected_inventory(self):
        html = VALID.replace("    updateSourceCount();\n  });", "    updateSourceCount();\n    selected.splice(0, selected.length);\n  });")
        self.assertTrue(any("Draft input handler must call only" in error for error in module.check_html(html)))

    def test_draft_input_handler_cannot_mutate_generic_sample(self):
        html = VALID.replace("    updateSourceCount();\n  });", '    updateSourceCount();\n    document.getElementById("sampleReport").value = editor.value;\n  });')
        self.assertTrue(any("Draft input handler must call only" in error for error in module.check_html(html)))

    def test_draft_input_handler_cannot_reset_file_picker(self):
        html = VALID.replace("    updateSourceCount();\n  });", '    updateSourceCount();\n    picker.value = "";\n  });')
        self.assertTrue(any("Draft input handler must call only" in error for error in module.check_html(html)))

    def test_source_counter_cannot_write_task_status(self):
        html = VALID.replace('document.getElementById("sourceCount").textContent =',
                             'document.getElementById("status").textContent =', 1)
        self.assertTrue(any("Source counter must display" in error for error in module.check_html(html)))

    def test_source_counter_cannot_mutate_inventory(self):
        html = VALID.replace('editor.value.length.toLocaleString("en-US")',
                             'editor.value.length.toLocaleString("en-US"); selected.splice(0, selected.length)', 1)
        self.assertTrue(any("Source counter updater must not read or mutate" in error for error in module.check_html(html)))

    def test_source_counter_must_use_utf16_code_unit_length(self):
        html = VALID.replace("editor.value.length.toLocaleString", "Array.from(editor.value).length.toLocaleString", 1)
        self.assertTrue(any("UTF-16 code-unit length" in error for error in module.check_html(html)))

    def test_draft_must_not_be_programmatically_replaced(self):
        html = VALID.replace("editor.addEventListener(\"input\"", 'editor.value = "";\n  editor.addEventListener("input"', 1)
        self.assertTrue(any("programmatically replaced" in error for error in module.check_html(html)))

    def test_source_counter_must_be_the_only_draft_reader(self):
        html = VALID.replace("navigator.clipboard.writeText(sample.value);",
                             "navigator.clipboard.writeText(editor.value);", 1)
        self.assertTrue(any("Draft source may be read only" in error for error in module.check_html(html)))


    def test_draft_source_cannot_be_read_through_an_editor_alias(self):
        html = VALID.replace("const sample = document.getElementById(\"sampleReport\");",
                             'const draft = editor;\n    const sample = document.getElementById("sampleReport");', 1)
        html = html.replace("navigator.clipboard.writeText(sample.value);",
                            "navigator.clipboard.writeText(draft.value);", 1)
        self.assertTrue(any("Draft editor aliases must not read" in error for error in module.check_html(html)))

    def test_draft_source_cannot_be_read_through_a_second_dom_lookup(self):
        html = VALID.replace("navigator.clipboard.writeText(sample.value);",
                             'navigator.clipboard.writeText(document.getElementById("sourceEditor").value);', 1)
        self.assertTrue(any("DOM reference must remain limited" in error for error in module.check_html(html)))

    def test_file_selection_cannot_read_or_mutate_draft(self):
        html = VALID.replace("const incoming = Array.from(picker.files || []);",
                             'const incoming = Array.from(picker.files || []); editor.value = "changed";')
        self.assertTrue(any("File-selection handler must not read or mutate" in error for error in module.check_html(html)))

    def test_file_selection_cannot_read_or_mutate_generic_sample(self):
        html = VALID.replace("const incoming = Array.from(picker.files || []);",
                             'const incoming = Array.from(picker.files || []); sample.value = editor.value;')
        self.assertTrue(any("File-selection handler must not read or mutate" in error for error in module.check_html(html)))

    def test_file_selection_cannot_use_draft_alias(self):
        html = VALID.replace("const incoming = Array.from(picker.files || []);",
                             'const incoming = Array.from(picker.files || []); draft.value = "changed";')
        html = html.replace('const editor = document.getElementById("sourceEditor");',
                            'const editor = document.getElementById("sourceEditor"); const draft = editor;')
        self.assertTrue(any("File-selection handler must not read or mutate" in error for error in module.check_html(html)))

    def test_inventory_renderer_cannot_read_generic_sample(self):
        html = VALID.replace("name.textContent = displayFileName(file.name);",
                             'name.textContent = displayFileName(file.name) + sample.value;')
        self.assertTrue(any("Inventory renderer must not read or mutate" in error for error in module.check_html(html)))

    def test_clear_handler_cannot_mutate_draft(self):
        html = VALID.replace("selected.splice(0, selected.length);",
                             'selected.splice(0, selected.length); editor.value = "";', 1)
        self.assertTrue(any("Inventory clear handler must not read or mutate" in error for error in module.check_html(html)))

    def test_rejection_helper_cannot_mutate_generic_sample(self):
        html = VALID.replace('picker.value = "";\n    status.textContent = message',
                             'picker.value = ""; sample.value = "";\n    status.textContent = message', 1)
        self.assertTrue(any("Selection rejection helper must not read or mutate" in error for error in module.check_html(html)))

    def test_file_selection_cannot_read_file_text(self):
        html = VALID.replace("const incoming = Array.from(picker.files || []);",
                             "const incoming = Array.from(picker.files || []); incoming[0].text();")
        self.assertTrue(any("Forbidden" in error or "must not read or derive file content" in error
                            for error in module.check_html(html)))

    def test_inventory_must_not_inspect_file_mime_metadata(self):
        html = VALID.replace("displayFileName(file.name)", "displayFileName(file.name + file.type)")
        self.assertTrue(any("may inspect only selected-file name and size metadata" in error
                            for error in module.check_html(html)))

    def test_file_selection_cannot_read_mime_from_incoming_array(self):
        html = VALID.replace("const additions = incoming;",
                             "const additions = incoming; const mime = incoming[0].type;")
        self.assertTrue(any("may inspect only selected-file name and size metadata" in error
                            for error in module.check_html(html)))

    def test_file_selection_cannot_read_metadata_through_file_alias(self):
        html = VALID.replace("const additions = incoming;",
                             "const additions = incoming; const chosen = incoming[0]; const mime = chosen.type;")
        self.assertTrue(any("may inspect only selected-file name and size metadata" in error
                            for error in module.check_html(html)))

    def test_inventory_renderer_cannot_mutate_selected_array(self):
        html = VALID.replace("fileList.replaceChildren();",
                             "fileList.replaceChildren(); selected.push({name: 'x.txt', size: 1});", 1)
        self.assertTrue(any("Only accepted picker selection and Clear may mutate" in error
                            or "renderer must be a read-only projection" in error
                            for error in module.check_html(html)))

    def test_inventory_cannot_be_mutated_through_alias(self):
        html = VALID.replace("const selected = [];",
                             "const selected = []; const inventoryAlias = selected;")
        html = html.replace("fileList.replaceChildren();",
                            "fileList.replaceChildren(); inventoryAlias.push({name: 'x.txt', size: 1});", 1)
        self.assertTrue(any("writable local aliases" in error or "Only accepted picker selection" in error
                            for error in module.check_html(html)))

    def test_inventory_alias_cannot_be_created_for_later_mutation(self):
        html = VALID.replace("const selected = [];",
                             "const selected = []; let staleInventory; staleInventory = selected;")
        self.assertTrue(any("writable local aliases" in error or "Inventory array" in error
                            for error in module.check_html(html)))

    def test_rejection_handler_cannot_mutate_committed_inventory(self):
        html = VALID.replace('status.textContent = message + " No entries',
                             'selected.splice(0, selected.length); status.textContent = message + " No entries', 1)
        self.assertTrue(any("Only accepted picker selection and Clear may mutate" in error
                            or "rejection must not mutate" in error for error in module.check_html(html)))

    def test_cancellation_handler_cannot_mutate_committed_inventory(self):
        html = VALID.replace('status.textContent = "File selection cancelled;',
                             'selected.splice(0, selected.length); status.textContent = "File selection cancelled;', 1)
        self.assertTrue(any("Only accepted picker selection and Clear may mutate" in error
                            for error in module.check_html(html)))

    def test_picker_selection_cannot_bypass_snapshot_append_with_push(self):
        html = VALID.replace("selected.splice(0, selected.length, ...candidates);",
                             "selected.push(...additions);")
        self.assertTrue(any("Picker selection must append the validated candidate snapshot" in error
                            or "validation precedence" in error for error in module.check_html(html)))

    def test_inventory_indexed_write_is_rejected(self):
        html = VALID.replace("selected.splice(0, selected.length);",
                             "selected[0] = incoming[0]; selected.splice(0, selected.length);", 1)
        self.assertTrue(any("indexed/length writes" in error for error in module.check_html(html)))

    def test_inventory_length_write_is_rejected(self):
        html = VALID.replace("selected.splice(0, selected.length);",
                             "selected.length = 0; selected.splice(0, selected.length);", 1)
        self.assertTrue(any("indexed/length writes" in error for error in module.check_html(html)))

    def test_inventory_feedback_must_not_derive_from_uncommitted_candidates(self):
        html = VALID.replace('describeEntryCount(selected.length) + ". Re-selecting',
                             'describeEntryCount(candidates.length) + ". Re-selecting', 1)
        self.assertTrue(any("Accepted batches must report" in error
                            for error in module.check_html(html)))

    def test_inventory_renderer_cannot_write_indexed_entry(self):
        html = VALID.replace("fileList.replaceChildren();",
                             "fileList.replaceChildren(); selected[0] = file;", 1)
        self.assertTrue(any("indexed/length writes" in error for error in module.check_html(html)))

    def test_inventory_cannot_be_reassigned(self):
        html = VALID.replace("const selected = [];",
                             "const selected = []; selected = [];")
        self.assertTrue(any("indexed/length writes" in error for error in module.check_html(html)))

    def test_sample_action_cannot_mutate_inventory(self):
        html = VALID.replace('const sample = document.getElementById("sampleReport");',
                             'const sample = document.getElementById("sampleReport"); selected.push({name: "x.txt", size: 1});', 1)
        self.assertTrue(any("Only accepted picker selection and Clear may mutate" in error
                            for error in module.check_html(html)))

    def test_inventory_cannot_escape_to_global_state(self):
        html = VALID.replace("const selected = [];",
                             "const selected = []; window.savedInventory = selected;")
        self.assertTrue(any("must not escape to external state" in error for error in module.check_html(html)))

    def test_inventory_cannot_be_mutated_through_object_assign(self):
        html = VALID.replace("fileList.replaceChildren();",
                             "fileList.replaceChildren(); Object.assign(selected, []);", 1)
        self.assertTrue(any("must not escape to external state" in error for error in module.check_html(html)))

    def test_inventory_cannot_be_passed_to_unknown_function(self):
        html = VALID.replace("fileList.replaceChildren();",
                             "fileList.replaceChildren(); persistInventory(selected);", 1)
        self.assertTrue(any("must not escape to external state" in error for error in module.check_html(html)))



    def test_inventory_renderer_cannot_project_uncommitted_candidates(self):
        html = VALID.replace("for (const file of selected)", "for (const file of candidates)")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("project only committed selected entries" in error for error in module.check_html(html)))

    def test_inventory_renderer_cannot_project_the_incoming_batch(self):
        html = VALID.replace("for (const file of selected)", "for (const file of incoming)")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("project only committed selected entries" in error for error in module.check_html(html)))

    def test_count_projection_rejects_an_extra_candidate_count(self):
        html = VALID.replace('describeEntryCount(additions.length)', 'describeEntryCount(additions.length) + describeEntryCount(candidates.length)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Inventory entry counts must use committed" in error for error in module.check_html(html)))

    def test_count_projection_rejects_a_cached_or_literal_count(self):
        html = VALID.replace('describeEntryCount(selected.length)', 'describeEntryCount(0)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Inventory entry counts must use committed" in error for error in module.check_html(html)))

    def test_accepted_batch_delta_must_not_use_committed_total(self):
        html = VALID.replace('describeEntryCount(additions.length)', 'describeEntryCount(selected.length)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("batch delta and resulting inventory count" in error for error in module.check_html(html)))

    def test_clear_feedback_cannot_precede_inventory_commit(self):
        old = '    const inventoryWasEmpty = selected.length === 0;\n    if (!inventoryWasEmpty) {\n      selected.splice(0, selected.length);\n    }'
        new = '    status.textContent = "Selected-file inventory cleared; 0 entries remain.";\n    const inventoryWasEmpty = selected.length === 0;\n    if (!inventoryWasEmpty) {\n      selected.splice(0, selected.length);\n    }'
        html = VALID.replace(old, new, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear-selection must empty inventory" in error for error in module.check_html(html)))

    def test_rejection_feedback_cannot_use_pending_candidate_count(self):
        html = VALID.replace('describeEntryCount(selected.length)', 'describeEntryCount(candidates.length)', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("preserved inventory" in error for error in module.check_html(html)))

    def test_cancellation_feedback_cannot_use_a_stale_literal_count(self):
        html = VALID.replace('File selection cancelled; inventory remains at " + describeEntryCount(selected.length)',
                             'File selection cancelled; inventory remains at " + describeEntryCount(0)')
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("derive its unchanged count" in error or "Inventory entry counts must use committed" in error
                            for error in module.check_html(html)))

    def test_renderer_cannot_mix_committed_and_candidate_entries(self):
        html = VALID.replace("for (const file of selected)", "for (const file of selected.concat(candidates))")
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("project only committed selected entries" in error for error in module.check_html(html)))


    def test_picker_change_listener_must_be_registered_once(self):
        html = VALID.replace('picker.addEventListener("change", () => {',
                             'picker.addEventListener("change", () => {});\n  picker.addEventListener("change", () => {')
        self.assertTrue(any("exactly one registered handler" in error for error in module.check_html(html)))

    def test_picker_cancel_listener_must_be_registered_once(self):
        html = VALID.replace('picker.addEventListener("cancel", () => {',
                             'picker.addEventListener("cancel", () => {});\n  picker.addEventListener("cancel", () => {')
        self.assertTrue(any("exactly one registered handler" in error for error in module.check_html(html)))

    def test_empty_and_accepted_change_paths_each_reset_once(self):
        html = VALID.replace('    picker.value = "";\n  });\n  picker.addEventListener("cancel"',
                             '    picker.value = "";\n    picker.value = "";\n  });\n  picker.addEventListener("cancel"')
        self.assertTrue(any("mutually exclusive empty and accepted path" in error for error in module.check_html(html)))

    def test_accepted_selection_must_reset_after_its_status_announcement(self):
        old = '    status.textContent = "Added " + describeEntryCount(additions.length) + "; inventory now contains " + describeEntryCount(selected.length) + ". Re-selecting a file adds another entry to the metadata-only inventory; file contents were not read or uploaded.";\n    picker.value = "";'
        new = '    picker.value = "";\n' + old.replace('\n    picker.value = "";', '')
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("before resetting the picker" in error for error in module.check_html(html)))

    def test_rejection_must_not_reset_picker_twice(self):
        html = VALID.replace('    picker.value = "";\n    status.textContent = message',
                             '    picker.value = "";\n    picker.value = "";\n    status.textContent = message')
        self.assertTrue(any("reset the picker exactly once" in error for error in module.check_html(html)))

    def test_cancellation_must_not_reset_picker_twice(self):
        old = 'picker.addEventListener("cancel", () => {\n    focusArbitrationSequence += 1;\n    picker.value = "";'
        new = old + '\n    picker.value = "";'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("reset the picker exactly once" in error for error in module.check_html(html)))

    def test_clear_must_not_reset_picker_twice(self):
        old = '    picker.value = "";\n    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        new = '    picker.value = "";\n    picker.value = "";\n    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("reset the picker exactly once" in error for error in module.check_html(html)))

    def test_picker_lifecycle_requires_one_reset_per_terminal_outcome(self):
        old = '    picker.value = "";\n    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        new = '    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        html = VALID.replace(old, new)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("reset exactly once" in error for error in module.check_html(html)))


    def test_clear_noop_announces_inventory_was_already_empty(self):
        html = VALID.replace(
            '? "Inventory is already empty; no entries were cleared."',
            '? "Selected-file inventory cleared; 0 entries remain."',
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("distinguish an already-empty no-op" in error for error in module.check_html(html)))

    def test_clear_noop_must_not_mutate_inventory(self):
        html = VALID.replace(
            '    if (!inventoryWasEmpty) {\n      selected.splice(0, selected.length);\n    }',
            '    selected.splice(0, selected.length);',
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("only when it was non-empty" in error for error in module.check_html(html)))

    def test_clear_noop_must_not_rerender_inventory(self):
        html = VALID.replace(
            'if (!inventoryWasEmpty) renderFiles();',
            'renderFiles();',
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("no-op Clear must not rerender" in error for error in module.check_html(html)))

    def test_populated_clear_keeps_zero_remaining_feedback(self):
        html = VALID.replace(
            ': "Selected-file inventory cleared; 0 entries remain.";',
            ': "Inventory is already empty; no entries were cleared."'
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("distinguish an already-empty no-op" in error for error in module.check_html(html)))

    def test_repeated_empty_picker_changes_remain_inventory_noops(self):
        html = VALID.replace(
            'status.textContent = "No new entries added; inventory remains at "',
            'selected.splice(0, selected.length);\n      status.textContent = "No new entries added; inventory remains at "',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Empty selection must report the unchanged count" in error for error in module.check_html(html)))

    def test_empty_picker_feedback_cannot_use_a_stale_zero_count(self):
        html = VALID.replace(
            '"No new entries added; inventory remains at " + describeEntryCount(selected.length) + ".";',
            '"No new entries added; inventory remains at " + describeEntryCount(0) + ".";',
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Inventory entry counts must use committed" in error
                            or "Empty selection must report the unchanged count" in error
                            for error in module.check_html(html)))


    def test_cancellation_status_must_replace_feedback_from_prior_outcomes(self):
        html = VALID.replace(
            'status.textContent = "File selection cancelled; inventory remains at "',
            'status.textContent += "File selection cancelled; inventory remains at "',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace prior feedback" in error for error in module.check_html(html)))

    def test_clear_status_must_replace_feedback_from_prior_outcomes(self):
        html = VALID.replace(
            'status.textContent = inventoryWasEmpty',
            'status.textContent += inventoryWasEmpty',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("replace prior feedback" in error for error in module.check_html(html)))

    def test_clear_outcome_must_publish_only_one_task_status_update(self):
        marker = ': "Selected-file inventory cleared; 0 entries remain.";'
        html = VALID.replace(marker, marker + '\n    status.textContent = "Clear completed."; ', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("five chooser outcomes" in error or "distinguish an already-empty no-op" in error
                            for error in module.check_html(html)))

    def test_task_status_must_use_status_role(self):
        html = VALID.replace(
            'id="status" role="status" aria-live="polite" aria-atomic="true"',
            'id="status" role="alert" aria-live="polite" aria-atomic="true"',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("explicitly polite, atomic status region" in error
                            for error in module.check_html(html)))

    def test_task_status_must_be_polite_not_assertive(self):
        html = VALID.replace(
            'id="status" role="status" aria-live="polite" aria-atomic="true"',
            'id="status" role="status" aria-live="assertive" aria-atomic="true"',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("explicitly polite, atomic status region" in error
                            for error in module.check_html(html)))

    def test_task_status_must_remain_atomic(self):
        html = VALID.replace(
            'id="status" role="status" aria-live="polite" aria-atomic="true"',
            'id="status" role="status" aria-live="polite" aria-atomic="false"',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("explicitly polite, atomic status region" in error
                            for error in module.check_html(html)))

    def test_task_status_must_not_be_hidden_from_accessibility_tree(self):
        html = VALID.replace(
            'id="status" role="status" aria-live="polite" aria-atomic="true"',
            'id="status" role="status" aria-live="polite" aria-atomic="true" aria-hidden="true"',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("remain exposed and available" in error
                            for error in module.check_html(html)))

    def test_task_status_must_have_truthful_initial_content(self):
        html = VALID.replace(
            'Your draft has not been submitted.',
            'No task activity.',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("truthful initial message" in error
                            for error in module.check_html(html)))

    def test_clear_must_return_focus_to_picker_once(self):
        html = VALID.replace(
            '    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();',
            '    if (!inventoryWasEmpty) renderFiles();',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("return focus to the enabled picker once" in error
                            for error in module.check_html(html)))

    def test_clear_must_restore_picker_focus_before_render_and_announcement(self):
        html = VALID.replace(
            '    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();',
            '    if (!inventoryWasEmpty) renderFiles();\n    picker.focus();',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("return focus to the enabled picker once" in error
                            for error in module.check_html(html)))

    def test_copy_action_cannot_write_chooser_status(self):
        html = VALID.replace(
            'copyStatus.textContent = "Copying illustrative sample…";',
            'status.textContent = "Copying illustrative sample…";',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not read, mutate or address the chooser task-status channel" in error
                            for error in module.check_html(html)))

    def test_copy_action_cannot_address_chooser_status_by_dom_lookup(self):
        html = VALID.replace(
            'copyStatus.textContent = "Copying illustrative sample…";',
            'document.getElementById("status").textContent = "Copying illustrative sample…";',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not read, mutate or address the chooser task-status channel" in error
                            for error in module.check_html(html)))

    def test_select_action_cannot_write_chooser_status(self):
        html = VALID.replace(
            'copyStatus.textContent = "Select and copy the illustrative sample text.";',
            'status.textContent = "Select and copy the illustrative sample text.";',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not read, mutate or address the chooser task-status channel" in error
                            for error in module.check_html(html)))

    def test_accepted_picker_action_cannot_write_copy_status(self):
        html = VALID.replace(
            'status.textContent = "Added " + describeEntryCount(additions.length)',
            'copyStatus.textContent = "Wrong channel";\\n    status.textContent = "Added " + describeEntryCount(additions.length)',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not read or mutate the draft editor or generic sample" in error
                            for error in module.check_html(html)))

    def test_clear_action_cannot_write_copy_status(self):
        old = '    picker.focus();\n    if (!inventoryWasEmpty) renderFiles();'
        new = '    picker.focus();\n    copyStatus.textContent = "Wrong channel";\n    if (!inventoryWasEmpty) renderFiles();'
        html = VALID.replace(old, new, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must not read or mutate the draft editor or generic sample" in error
                            for error in module.check_html(html)))

    def test_copy_action_cannot_read_chooser_inventory(self):
        html = VALID.replace(
            'const actionSequence = ++focusArbitrationSequence;',
            'const actionSequence = ++focusArbitrationSequence;\\n    const inventoryCount = selected.length;',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("must remain isolated from chooser, inventory and draft state" in error
                            for error in module.check_html(html)))

    def test_copy_status_must_keep_distinct_initial_guidance(self):
        html = VALID.replace(
            'The sample remains selectable if clipboard access is unavailable.',
            'Your draft has not been submitted.',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("truthful initial fallback guidance distinct from chooser status" in error
                            for error in module.check_html(html)))

    def test_copy_success_path_must_not_focus_sample(self):
        marker = 'copyStatus.textContent = "Illustrative sample copied. No task was submitted.";'
        html = VALID.replace(marker, marker + '\n      sample.focus();', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("only Copy-path focus and selection operation" in error for error in module.check_html(html)))

    def test_copy_success_path_must_not_select_sample(self):
        marker = 'copyStatus.textContent = "Illustrative sample copied. No task was submitted.";'
        html = VALID.replace(marker, marker + '\n      sample.select();', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("only Copy-path focus and selection operation" in error for error in module.check_html(html)))

    def test_explicit_select_must_not_focus_sample_twice(self):
        html = VALID.replace('    sample.focus();\n    sample.select();', '    sample.focus();\n    sample.focus();\n    sample.select();', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exactly once" in error for error in module.check_html(html)))

    def test_explicit_select_must_not_select_sample_twice(self):
        marker = '    sample.select();\n    copyStatus.textContent = "Select and copy the illustrative sample text.";'
        html = VALID.replace(marker, '    sample.select();\n    sample.select();\n    copyStatus.textContent = "Select and copy the illustrative sample text."; ', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exactly once" in error for error in module.check_html(html)))

    def test_picker_activation_invalidates_pending_copy_before_opening_chooser(self):
        html = VALID.replace(
            'picker.addEventListener("click", () => {\n    focusArbitrationSequence += 1;\n  });',
            'picker.addEventListener("click", () => {});',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("activation must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_keyboard_picker_activation_invalidates_pending_copy(self):
        html = VALID.replace(
            'picker.addEventListener("keydown", event => {\n    if (event.key === " " || event.key === "Enter" || event.key === "Spacebar") {\n      focusArbitrationSequence += 1;\n    }\n  });',
            'picker.addEventListener("keydown", event => {});',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("keyboard activation must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_keyboard_picker_activation_guard_covers_space_and_enter_only(self):
        html = VALID.replace(
            'event.key === "Enter"',
            'event.key === "Tab"',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Space/Enter keyboard activation must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_picker_change_invalidates_pending_copy_before_reading_files(self):
        html = VALID.replace(
            'picker.addEventListener("change", () => {\n    focusArbitrationSequence += 1;',
            'picker.addEventListener("change", () => {',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("change must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_picker_cancel_invalidates_pending_copy_before_reset(self):
        html = VALID.replace(
            'picker.addEventListener("cancel", () => {\n    focusArbitrationSequence += 1;',
            'picker.addEventListener("cancel", () => {',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("cancellation must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_clear_invalidates_pending_copy_before_picker_focus(self):
        html = VALID.replace(
            'clearButton.addEventListener("click", () => {\n    focusArbitrationSequence += 1;',
            'clearButton.addEventListener("click", () => {',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clear must invalidate pending clipboard fallback" in error
                            for error in module.check_html(html)))

    def test_clipboard_fallback_must_check_sequence_before_focus(self):
        html = VALID.replace(
            'if (actionSequence !== focusArbitrationSequence) return;\n      sample.focus();',
            'sample.focus();',
            1,
        )
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Clipboard fallback must ignore stale work before focusing/selecting" in error
                            for error in module.check_html(html)))

    def test_pointerdown_invalidates_pending_copy_before_target_handlers(self):
        old = 'document.addEventListener("pointerdown", () => {\n    focusArbitrationSequence += 1;\n  }, true);'
        html = VALID.replace(old, 'document.addEventListener("pointerdown", () => {}, true);', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Pointer interaction must invalidate" in error for error in module.check_html(html)))

    def test_duplicate_pointerdown_arbitration_listener_is_rejected(self):
        marker = 'document.addEventListener("pointerdown", () => {\n    focusArbitrationSequence += 1;\n  }, true);'
        html = VALID.replace(marker, marker + "\n  " + marker, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exactly one document-level focus-arbitration listener" in error for error in module.check_html(html)))

    def test_focusin_invalidates_pending_copy_for_keyboard_focus_changes(self):
        old = 'document.addEventListener("focusin", () => {\n    focusArbitrationSequence += 1;\n  }, true);'
        html = VALID.replace(old, 'document.addEventListener("focusin", () => {}, true);', 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("Keyboard/programmatic focus change must invalidate" in error for error in module.check_html(html)))

    def test_duplicate_focusin_arbitration_listener_is_rejected(self):
        marker = 'document.addEventListener("focusin", () => {\n    focusArbitrationSequence += 1;\n  }, true);'
        html = VALID.replace(marker, marker + "\n  " + marker, 1)
        self.assertNotEqual(html, VALID)
        self.assertTrue(any("exactly one document-level focus-arbitration listener" in error for error in module.check_html(html)))

if __name__ == "__main__":
    unittest.main()
