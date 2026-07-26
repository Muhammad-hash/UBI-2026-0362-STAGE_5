#!/bin/python

#!/bin/python

#!/usr/bin/env python3

import json
import uuid
from pathlib import Path
from datetime import datetime, timezone

from recon.evidence.hashing import EvidenceHasher


class Manifest:

    def __init__(self):

        self.hasher = EvidenceHasher()

        self.entries = []

        self.assessment_id = str(uuid.uuid4())

        self.created_at = datetime.now(
            timezone.utc
        ).isoformat()

        self.schema_version = "1.0"

        self.tool = "Recon Engine"

    def add(self, filename):

        filename = Path(filename)

        if not filename.exists():
            return

        record = self.hasher.hash_file(filename)

        record["path"] = str(filename)

        record["size"] = filename.stat().st_size

        self.entries.append(record)

    def write(self, outfile):

        outfile = Path(outfile)

        outfile.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        manifest = {

            "assessment_id": self.assessment_id,

            "created_at": self.created_at,

            "tool": self.tool,

            "schema_version": self.schema_version,

            "evidence": self.entries,

        }

        with outfile.open(
            "w",
            encoding="utf-8",
        ) as f:

            json.dump(
                manifest,
                f,
                indent=4,
            )
