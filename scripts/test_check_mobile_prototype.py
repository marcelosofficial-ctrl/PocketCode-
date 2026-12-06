"""Regression tests for the mobile intake preview's static safety checker."""
import importlib.util
from pathlib import Path
import unittest

CHECKER = Path(__file__).with_name("check_mobile_prototype.py").resolve()
spec = importlib.util.spec_from_file_location("mobile_checker", CHECKER)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)

VALID = """<!doctype html>
<meta name="viewport" content="width=device-width">
<label for="sourceEditor">Python source</label><p id="sourceHelp">Maximum 65,536 characters. Current page only.</p><textarea id="sourceEditor" maxlength="65536" aria-label="Python source" aria-describedby="sourceHelp"></textarea>
<label for="filePicker">Choose files</label><input id="filePicker" type="file" accept=".txt,.csv,text/plain,text/csv" multiple>
<div id="fileList" role="list" aria-labelledby="filesHeading" aria-live="polite"><div role="listitem">No files selected.</div></div><button id="clearFiles" disabled>Clear</button>
<button id="runButton" disabled>Run task</button><span id="runExplanation">Execution unavailable in this preview</span>
<div id="status" role="status">NOT SUBMITTED NOT RUN NONE</div><div id="copyStatus" role="status">Sample not copied.</div>
<textarea id="sampleReport" readonly aria-label="Selectable illustrative AI handoff report">file contents are not read; not uploaded; 256 KiB; 1 MiB; Source: Not included in this illustrative sample</textarea>
<button id="copySample">Copy</button><button id="selectSample">Select</button>
<script>
const MAX_FILE = 256 * 1024;
const MAX_TOTAL = 1024 * 1024;
const MAX_FILES = 5;
const extensionOK = /\.(txt|csv)$/i.test(file.name);
navigator.clipboard.writeText(text);
sample.select();
editor.addEventListener("input", () => { updateSourceCount(); });
function rejectSelection(message) {
    picker.value = "";
    status.textContent = message + " Existing inventory is unchanged.";
  }
const additions = incoming;
selected.splice(0, selected.length, ...candidates);
Re-selecting a file adds another entry
empty.setAttribute("role", "listitem");
row.setAttribute("role", "listitem");
clearButton.addEventListener("click", () => {
    selected.splice(0, selected.length);
    picker.value = "";
    renderFiles();
  });
if (file.size > MAX_FILE) {}
if (total > MAX_TOTAL) {}
@media(max-width:560px) .file-actions{display:flex;flex-wrap:wrap;} .lower{grid-template-columns:1fr;}
button:focus-visible,textarea:focus-visible,input:focus-visible{}
rejectSelection("Selection rejected: choose no more than 5 files.");
rejectSelection("Selection rejected: only .txt and .csv filename extensions are accepted.");
rejectSelection("Selection rejected: each file must be 256 KiB or smaller.");
rejectSelection("Selection rejected: the combined selection must not exceed 1 MiB.");
</script>
"""


class MobilePrototypeCheckerTests(unittest.TestCase):
    def test_accepts_bounded_intake_markup(self):
        self.assertEqual(module.check_html(VALID), [])

    def test_rejects_enabled_run(self):
        html = VALID.replace('id="runButton" disabled', 'id="runButton"')
        self.assertIn("Run must remain disabled", module.check_html(html))

    def test_rejects_network_access(self):
        errors = module.check_html(VALID.replace("sample.select();", "fetch('/execute');"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_browser_persistence(self):
        errors = module.check_html(VALID.replace("sample.select();", "localStorage.setItem('x','y');"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_missing_file_picker_label(self):
        errors = module.check_html(VALID.replace('<label for="filePicker">Choose files</label>', ""))
        self.assertTrue(any("associated label" in error for error in errors))

    def test_rejects_missing_source_label(self):
        errors = module.check_html(VALID.replace('<label for="sourceEditor">Python source</label>', ""))
        self.assertTrue(any("sourceEditor" in error for error in errors))

    def test_rejects_file_content_read_api(self):
        errors = module.check_html(VALID.replace("sample.select();", "file.arrayBuffer();"))
        self.assertTrue(any("Forbidden" in error for error in errors))

    def test_rejects_live_draft_claim_in_sample(self):
        html = VALID.replace("Source: Not included in this illustrative sample", "Source: User source included")
        self.assertTrue(any("Illustrative handoff" in error for error in module.check_html(html)))

    def test_rejects_missing_extension_validation(self):
        html = VALID.replace(r"const extensionOK = /\.(txt|csv)$/i.test(file.name);", "")
        self.assertTrue(any("extension allowlist" in error for error in module.check_html(html)))

    def test_rejects_missing_file_limits(self):
        errors = module.check_html(VALID.replace("256 KiB", "unlimited"))
        self.assertTrue(any("256 KiB" in error for error in errors))

    def test_rejects_duplicate_ids(self):
        errors = module.check_html(VALID.replace("</button>", '</button><i id="status"></i>', 1))
        self.assertTrue(any("Duplicate HTML IDs" in error for error in errors))

    def test_rejects_external_assets(self):
        errors = module.check_html(VALID.replace("<script>", '<script src="https://example.invalid/app.js">'))
        self.assertTrue(any("External network" in error for error in errors))

    def test_rejects_missing_copy_fallback(self):
        errors = module.check_html(VALID.replace("sample.select();", "console.log('copy');"))
        self.assertTrue(any("selectable-text fallback" in error for error in module.check_html(VALID.replace("sample.select();", "console.log('copy');"))))

    def test_rejects_non_atomic_rejection_handler(self):
        html = VALID.replace('picker.value = "";\n    status.textContent', 'status.textContent')
        self.assertTrue(any("reset the picker and preserve" in error for error in module.check_html(html)))

    def test_rejects_a_rejection_path_that_bypasses_helper(self):
        html = VALID.replace('rejectSelection("Selection rejected: choose no more than 5 files.");', 'status.textContent = "Selection rejected: choose no more than 5 files.";')
        self.assertTrue(any("atomic rejection helper" in error for error in module.check_html(html)))

    def test_rejects_early_inventory_mutation(self):
        html = VALID.replace('if (total > MAX_TOTAL) {', 'selected.splice(0, selected.length, ...candidates);\n    if (total > MAX_TOTAL) {')
        self.assertTrue(any("must not mutate before" in error for error in module.check_html(html)))

    def test_rejects_clear_without_picker_reset(self):
        html = VALID.replace('selected.splice(0, selected.length);\n    picker.value = "";', 'selected.splice(0, selected.length);')
        self.assertTrue(any("reset both inventory and picker" in error for error in module.check_html(html)))

    def test_rejects_exclusive_size_boundary(self):
        html = VALID.replace("file.size > MAX_FILE", "file.size >= MAX_FILE")
        self.assertTrue(any("inclusive" in error for error in module.check_html(html)))

    def test_requires_reselection_to_be_explicitly_retained(self):
        html = VALID.replace("Re-selecting a file adds another entry", "Duplicate selections are ignored")
        self.assertTrue(any("Repeated-selection behavior" in error for error in module.check_html(html)))

    def test_rejects_aggregate_exclusive_boundary(self):
        html = VALID.replace("total > MAX_TOTAL", "total >= MAX_TOTAL")
        self.assertTrue(any("inclusive" in error for error in module.check_html(html)))

    def test_rejects_inventory_without_named_live_list_semantics(self):
        html = VALID.replace('role="list" aria-labelledby="filesHeading" aria-live="polite"', 'aria-live="polite"')
        self.assertTrue(any("named, politely announced list" in error for error in module.check_html(html)))

    def test_rejects_typing_that_updates_shared_live_status(self):
        html = VALID.replace('updateSourceCount(); });', 'updateSourceCount(); status.textContent = "Draft edited"; });')
        self.assertTrue(any("without spamming" in error for error in module.check_html(html)))

    def test_rejects_missing_narrow_screen_layout(self):
        html = VALID.replace('@media(max-width:560px) .file-actions{display:flex;flex-wrap:wrap;} .lower{grid-template-columns:1fr;}', '')
        self.assertTrue(any("Narrow-screen layout" in error for error in module.check_html(html)))

    def test_rejects_missing_source_instructions(self):
        html = VALID.replace('<p id="sourceHelp">Maximum 65,536 characters. Current page only.</p>', '')
        self.assertTrue(any("input and session-limit instructions" in error for error in module.check_html(html)))


if __name__ == "__main__":
    unittest.main()
