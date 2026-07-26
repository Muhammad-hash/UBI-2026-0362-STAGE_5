#!/bin/python

from pathlib import Path

from recon.evidence.manifest import Manifest


def test_manifest(tmp_path):

    evidence = tmp_path / "asset.json"

    evidence.write_text("{}")

    manifest = Manifest()

    manifest.add(evidence)

    outfile = tmp_path / "manifest.json"

    manifest.write(outfile)

    assert outfile.exists()

    text = outfile.read_text()

    assert "assessment_id" in text

    assert "created_at" in text

    assert "schema_version" in text

    assert "sha256" in text
