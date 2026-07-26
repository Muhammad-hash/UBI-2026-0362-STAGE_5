#!/bin/python

#!/usr/bin/env python3

import json
from pathlib import Path

from recon.evidence.hashing import EvidenceHasher


class EvidenceVerifier:

    def __init__(self):

        self.hasher = EvidenceHasher()

    def verify(self, manifest_file):

        manifest_file = Path(manifest_file)

        with manifest_file.open("r", encoding="utf-8") as f:
            manifest = json.load(f)

        results = []

        for evidence in manifest["evidence"]:

            filename = Path(evidence["path"])

            if not filename.exists():

                results.append({
                    "file": str(filename),
                    "status": "missing",
                })

                continue

            digest = self.hasher.sha256(filename)

            results.append({

                "file": str(filename),

                "expected": evidence["sha256"],

                "actual": digest,

                "verified": digest == evidence["sha256"],

            })

        return results
