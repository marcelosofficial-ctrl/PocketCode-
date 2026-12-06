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
<label for="sourceEditor">Python source</label><textarea id="sourceEditor" maxlength="65536" aria-label="Python source"></textarea>
<label for="filePicker">Choose files</label><input id="filePicker" type="file" accept=".txt,.csv,text/plain,text/csv" multiple>
<div id="fileList">No files selected.</div><button id="clearFiles" disabled>Clear</button>
<button id="runButton" disabled>Run task</button><span id="runExplanation">Execution unavailable in this preview</span>
<div id="status" role="status">NOT SUBMITTED NOT RUN NONE</div>
<textarea id="sampleReport" readonly aria-label="Example handoff">file contents are not read; not uploaded; 256 KiB; 1 MiB; Source: Not included in this illustrative sample</textarea>
<button id="copySample">Copy</button><button id="selectSample">Select</button>
<script>
navigator.clipboard.writeText(text);
sample.select();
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
        self.assertTrue(any("selectable-text fallback" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
