"""Immutable semantic-request manifest.

Digests only. Source text and file bytes are not retained.
This is not a host, a store, or acceptance evidence.
"""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json


class ManifestRejected(ValueError):
    pass


def _sha256(data: bytes) -> str:
    return sha256(data).hexdigest()


@dataclass(frozen=True)
class InputRecord:
    logical_name: str
    byte_length: int
    sha256: str


@dataclass(frozen=True)
class RequestManifest:
    source_byte_length: int
    source_sha256: str
    inputs: tuple[InputRecord, ...]
    input_manifest_sha256: str
    manifest_sha256: str

    def public_view(self) -> dict:
        return {
            "source_byte_length": self.source_byte_length,
            "source_sha256": self.source_sha256,
            "inputs": [
                {"logical_name": item.logical_name, "byte_length": item.byte_length, "sha256": item.sha256}
                for item in self.inputs
            ],
            "input_manifest_sha256": self.input_manifest_sha256,
            "manifest_sha256": self.manifest_sha256,
        }


def build_request_manifest(source: bytes, inputs: tuple[tuple[str, bytes], ...] = ()) -> RequestManifest:
    if not isinstance(source, (bytes, bytearray)) or isinstance(source, str):
        raise ManifestRejected("source must be bytes")
    source = bytes(source)
    records = []
    for name, content in inputs:
        if not isinstance(name, str) or not name or "/" in name or "\\" in name or name.strip() != name:
            raise ManifestRejected("input name must be a single safe path segment")
        if not isinstance(content, (bytes, bytearray)) or isinstance(content, str):
            raise ManifestRejected("input content must be bytes")
        content = bytes(content)
        records.append(InputRecord(name, len(content), _sha256(content)))
    encoded_inputs = json.dumps(
        [item.__dict__ for item in records],
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")
    body = {
        "source_byte_length": len(source),
        "source_sha256": _sha256(source),
        "input_manifest_sha256": _sha256(encoded_inputs),
    }
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("ascii")
    return RequestManifest(
        source_byte_length=body["source_byte_length"],
        source_sha256=body["source_sha256"],
        inputs=tuple(records),
        input_manifest_sha256=body["input_manifest_sha256"],
        manifest_sha256=_sha256(encoded),
    )


def report_fields(source: bytes, inputs: tuple[tuple[str, bytes], ...] = ()) -> dict[str, str]:
    """Return the one report field a caller may pass to format_report.

    This does not run the source. The returned dict has no source text.
    """
    manifest = build_request_manifest(source, inputs)
    return {"request_manifest_sha256": manifest.manifest_sha256}
