import unittest

from request_manifest import ManifestRejected, build_request_manifest


class RequestManifestTests(unittest.TestCase):
    def test_same_bytes_keep_the_same_digest(self):
        first = build_request_manifest(b"print(1)\n", (("notes.csv", b"a,b\n"),))
        second = build_request_manifest(b"print(1)\n", (("notes.csv", b"a,b\n"),))
        self.assertEqual(first.manifest_sha256, second.manifest_sha256)
        self.assertNotIn(b"print(1)", str(first.public_view()).encode())

    def test_changed_source_is_a_different_request(self):
        original = build_request_manifest(b"print(1)\n")
        changed = build_request_manifest(b"print(2)\n")
        self.assertNotEqual(original.source_sha256, changed.source_sha256)
        self.assertNotEqual(original.manifest_sha256, changed.manifest_sha256)

    def test_changed_input_is_a_different_request(self):
        original = build_request_manifest(b"print(1)\n", (("notes.csv", b"a\n"),))
        changed = build_request_manifest(b"print(1)\n", (("notes.csv", b"b\n"),))
        self.assertNotEqual(original.input_manifest_sha256, changed.input_manifest_sha256)
        self.assertEqual(original.source_sha256, changed.source_sha256)

    def test_input_order_is_part_of_the_manifest(self):
        left = build_request_manifest(b"x", (("a.txt", b"1"), ("b.txt", b"2")))
        right = build_request_manifest(b"x", (("b.txt", b"2"), ("a.txt", b"1")))
        self.assertNotEqual(left.manifest_sha256, right.manifest_sha256)

    def test_unsafe_name_is_rejected(self):
        with self.assertRaises(ManifestRejected):
            build_request_manifest(b"x", (("nested/a.txt", b"1"),))


if __name__ == "__main__":
    unittest.main()
