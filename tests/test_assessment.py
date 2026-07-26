#!/bin/python3

from recon.reporting.assessment import AssessmentReport


def test_assessment_report(tmp_path):

    report = AssessmentReport()

    outfile = tmp_path / "assessment.json"

    report.write(

        outfile=outfile,

        assessment_id="abc123",

        target="127.0.0.1",

        assets=[

            {"host": "127.0.0.1"}

        ],

        requests_used=1,

        remaining_budget=99,

        reports={

            "json": "report.json"

        },

        evidence={

            "manifest": "manifest.json"

        },

    )

    assert outfile.exists()
