import unittest

from report_contract import format_report
from request_manifest import report_fields


class ReportFieldTests(unittest.TestCase):
    def test_fields_carry_the_digest_and_not_the_source(self):
        source = b"print('secret-source')\n"
        fields = report_fields(source, (("notes.csv", b"a,b\n"),))
        self.assertEqual(set(fields), {"request_manifest_sha256"})
        self.assertEqual(len(fields["request_manifest_sha256"]), 64)
        report = format_report({
            "execution_status": "succeeded",
            "exit_code": 0,
            **fields,
        })
        self.assertIn("Request manifest: " + fields["request_manifest_sha256"], report)
        self.assertNotIn("secret-source", report)
        self.assertNotIn(source.decode(), str(fields))

    def test_changed_source_changes_the_field(self):
        left = report_fields(b"print(1)\n")
        right = report_fields(b"print(2)\n")
        self.assertNotEqual(left, right)


if __name__ == "__main__":
    unittest.main()
