"""Mutation regressions for fixed sample handoff provenance and immutability."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "prototypes/mobile-runner/index.html").read_text(encoding="utf-8")
CHECKER_PATH = Path(__file__).with_name("check_sample_handoff.py")
SPEC = importlib.util.spec_from_file_location("sample_handoff_checker", CHECKER_PATH)
CHECKER = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(CHECKER)


class SampleHandoffProvenanceTests(unittest.TestCase):
    def test_accepts_fixed_generic_sample_and_sample_only_actions(self):
        self.assertEqual(CHECKER.check_sample_handoff(HTML), [])

    def test_rejects_changed_generic_sample_literal(self):
        mutated = HTML.replace("This generic example contains no details from your draft.",
                               "This example includes your current task details.", 1)
        self.assertNotEqual(mutated, HTML)
        self.assertTrue(any("exact fixed generic literal" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_sample_populated_from_editor(self):
        mutated = HTML.replace("const sample = document.getElementById(\"sampleReport\");",
                               "const sample = document.getElementById(\"sampleReport\"); sample.value = editor.value;", 1)
        self.assertTrue(any("assign or dynamically populate" in e or "must not mutate" in e
                            for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_copy_payload_switched_to_draft(self):
        mutated = HTML.replace("navigator.clipboard.writeText(sample.value);",
                               "navigator.clipboard.writeText(editor.value);", 1)
        self.assertTrue(any("payload must be exactly" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_copy_payload_augmented_with_selected_file_metadata(self):
        mutated = HTML.replace("navigator.clipboard.writeText(sample.value);",
                               "navigator.clipboard.writeText(sample.value + selected.map(file => file.name).join());", 1)
        self.assertTrue(any("payload must be exactly" in e or "must not read draft, file inventory" in e
                            for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_copy_handler_reading_file_inventory(self):
        mutated = HTML.replace("copyStatus.textContent = \"Copying illustrative sample…\";",
                               "const names = selected.map(file => file.name); copyStatus.textContent = \"Copying illustrative sample…\";", 1)
        self.assertTrue(any("must not read draft, file inventory" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_select_handler_reading_editor(self):
        mutated = HTML.replace("sample.focus();\n    sample.select();",
                               "const draft = editor.value;\n    sample.focus();\n    sample.select();", 1)
        self.assertTrue(any("must not read draft, file inventory" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_select_handler_reading_file_inventory(self):
        mutated = HTML.replace("sample.focus();\n    sample.select();",
                               "const files = selected.map(file => file.size);\n    sample.focus();\n    sample.select();", 1)
        self.assertTrue(any("must not read draft, file inventory" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_submit_or_dispatch_from_sample_action(self):
        mutated = HTML.replace("sample.select();\n    copyStatus.textContent",
                               "sample.select();\n    document.getElementById(\"sourceEditor\").form.requestSubmit();\n    copyStatus.textContent", 1)
        self.assertTrue(any("must not submit" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_dynamic_assignment_through_direct_dom_lookup(self):
        mutated = HTML.replace('sample.focus();', 'document.getElementById("sampleReport").value = document.getElementById("sourceEditor").value;\n    sample.focus();', 1)
        self.assertTrue(any("assign or dynamically populate" in e for e in CHECKER.check_sample_handoff(mutated)))

    def test_rejects_select_action_mutating_sample_content(self):
        mutated = HTML.replace("sample.select();\n    copyStatus.textContent",
                               "sample.select();\n    sample.value = editor.value;\n    copyStatus.textContent", 1)
        self.assertTrue(any("must not mutate" in e or "must not read draft" in e
                            for e in CHECKER.check_sample_handoff(mutated)))


    def test_rejects_sample_mutation_through_local_alias(self):
        mutated = HTML.replace('const sample = document.getElementById("sampleReport");',
                               'const sample = document.getElementById("sampleReport"); const alias = sample; alias.value = "changed";', 1)
        self.assertTrue(any("No alias may assign" in e for e in CHECKER.check_sample_handoff(mutated)))


if __name__ == "__main__":
    unittest.main()
