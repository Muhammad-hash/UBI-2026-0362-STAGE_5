#!/bin/python

from recon.reporting.json_report import JSONReport
import json


def test_json_report(tmp_path):

    report = JSONReport()

    assets = [
        {
            "host": "127.0.0.1",
            "port": 80,
        }
    ]

    outfile = tmp_path / "report.json"

    report.write(
        assets,
        outfile,
    )

    data = json.loads(outfile.read_text())

    assert data[0]["host"] == "127.0.0.1"
