#!/bin/python

#!/bin/python

#!/usr/bin/env python3

from dataclasses import dataclass, asdict
from datetime import datetime, UTC


@dataclass
class Asset:

    observed_at: str

    host: str

    port: int

    protocol: str

    service: str

    source_tool: str

    source_file: str

    confidence: str

    notes: str = ""

    banner: str = ""

    def to_dict(self):

        return asdict(self)

    @staticmethod
    def now():

        return datetime.now(UTC).isoformat()
