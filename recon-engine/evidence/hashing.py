#!/bin/python

#!/usr/bin/env python3

import hashlib
from pathlib import Path


class EvidenceHasher:

    def sha256(self, filename):

        filename = Path(filename)

        digest = hashlib.sha256()

        with filename.open("rb") as f:

            while True:

                chunk = f.read(8192)

                if not chunk:
                    break

                digest.update(chunk)

        return digest.hexdigest()

    def hash_file(self, filename):

        filename = Path(filename)

        return {
            "file": filename.name,
            "sha256": self.sha256(filename),
        }
