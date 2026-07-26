#!/bin/python

import csv
from pathlib import Path
from datetime import datetime, UTC


class RequestLedger:

    def __init__(self, output="run/request-ledger.csv"):

        self.output = Path(output)

        self.output.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.output.exists():

            with open(self.output, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow([
                    "timestamp",
                    "host",
                    "port",
                    "protocol",
                    "action",
                    "status"
                ])

    def record(
        self,
        host,
        port,
        protocol,
        action,
        status,
    ):

        timestamp = datetime.now(UTC).isoformat()

        with open(
            self.output,
            "a",
            newline=""
        ) as f:

            writer = csv.writer(f)

            writer.writerow([
                timestamp,
                host,
                port,
                protocol,
                action,
                status,
            ])
