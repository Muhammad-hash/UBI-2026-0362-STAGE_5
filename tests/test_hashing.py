#!/bin/python

from recon.evidence.hashing import EvidenceHasher


def test_sha256(tmp_path):

    sample = tmp_path / "sample.txt"

    sample.write_text("hello world")

    hasher = EvidenceHasher()

    result = hasher.hash_file(sample)

    assert result["file"] == "sample.txt"

    assert len(result["sha256"]) == 64

    assert isinstance(result["sha256"], str)
