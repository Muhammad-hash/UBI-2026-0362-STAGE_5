#!/bin/python

from recon.evidence.manifest import Manifest
from recon.evidence.verifier import EvidenceVerifier


def test_manifest_verification(tmp_path):

    evidence = tmp_path / "sample.txt"

    evidence.write_text("hello")

    manifest = Manifest()

    manifest.add(evidence)

    manifest_file = tmp_path / "manifest.json"

    manifest.write(manifest_file)

    verifier = EvidenceVerifier()

    result = verifier.verify(manifest_file)

    assert result[0]["verified"] is True
