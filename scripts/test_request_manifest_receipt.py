import unittest

from request_manifest import build_request_manifest
from result_receipts import ReceiptConflict, ResultReceiptStore


def _receipt(store, manifest_sha=None):
    kwargs = {}
    if manifest_sha is not None:
        kwargs["request_manifest_sha256"] = manifest_sha
    return store.create_receipt(
        revision_key="rev-1", effect_id="effect-1", attempt_id="attempt-1",
        contract_version="1", execution_outcome="succeeded", collection_state="complete",
        lifecycle_disposition="finished", cleanup_state="cleaned",
        evidence_refs=("evidence-1",), evidence_sha256=("a"*64,),
        artifact_ids=(), created_at_ms=10, **kwargs,
    )


class RequestManifestReceiptTests(unittest.TestCase):
    def test_omitted_digest_keeps_the_old_receipt_shape(self):
        first = _receipt(ResultReceiptStore())
        second = _receipt(ResultReceiptStore())
        self.assertIsNone(first.request_manifest_sha256)
        self.assertEqual(first.receipt_sha256, second.receipt_sha256)

    def test_manifest_digest_is_bound_and_source_text_is_absent(self):
        source = b"print(1)\n"
        manifest = build_request_manifest(source, (("notes.csv", b"a,b\n"),))
        plain = _receipt(ResultReceiptStore())
        bound = _receipt(ResultReceiptStore(), manifest.manifest_sha256)
        self.assertEqual(bound.request_manifest_sha256, manifest.manifest_sha256)
        self.assertNotEqual(bound.receipt_sha256, plain.receipt_sha256)
        self.assertNotIn(source.decode(), str(bound))

    def test_changed_source_changes_the_receipt(self):
        one = build_request_manifest(b"print(1)\n")
        two = build_request_manifest(b"print(2)\n")
        left = _receipt(ResultReceiptStore(), one.manifest_sha256)
        right = _receipt(ResultReceiptStore(), two.manifest_sha256)
        self.assertNotEqual(left.receipt_sha256, right.receipt_sha256)

    def test_bad_digest_is_rejected(self):
        with self.assertRaises(ReceiptConflict):
            _receipt(ResultReceiptStore(), "not-a-digest")


if __name__ == "__main__":
    unittest.main()
