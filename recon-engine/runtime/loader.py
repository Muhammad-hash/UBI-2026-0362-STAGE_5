#!/bin/python

#!/usr/bin/env python3

import json
from pathlib import Path


class RuntimeLoader:

    REQUIRED_FIELDS = (
        "authorized_ports",
        "bind_address",
        "entry_url",
        "marker",
        "maximum_rate_per_second",
        "profile",
        "request_budget",
        "runtime_id",
        "schema_version",
        "started_at",
    )

    def __init__(self, filename):

        self.filename = Path(filename)

        self.data = {}

    def load(self):

        if not self.filename.exists():
            raise FileNotFoundError(self.filename)

        with self.filename.open(
            "r",
            encoding="utf-8",
        ) as f:

            self.data = json.load(f)

        missing = [
            field
            for field in self.REQUIRED_FIELDS
            if field not in self.data
        ]

        if missing:
            raise ValueError(
                f"Missing required fields: {missing}"
            )

        return self

    @property
    def authorized_ports(self):
        return self.data["authorized_ports"]

    @property
    def bind_address(self):
        return self.data["bind_address"]

    @property
    def entry_url(self):
        return self.data["entry_url"]

    @property
    def marker(self):
        return self.data["marker"]

    @property
    def rate_limit(self):
        return self.data["maximum_rate_per_second"]

    @property
    def profile(self):
        return self.data["profile"]

    @property
    def request_budget(self):
        return self.data["request_budget"]

    @property
    def runtime_id(self):
        return self.data["runtime_id"]

    @property
    def schema_version(self):
        return self.data["schema_version"]

    @property
    def started_at(self):
        return self.data["started_at"]

    def to_dict(self):
        return self.data
