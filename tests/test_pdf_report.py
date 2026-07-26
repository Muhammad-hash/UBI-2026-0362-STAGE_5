#!/bin/python

from recon.reporting.pdf import PDFReport


def test_pdf_report(tmp_path):

    report = PDFReport()

    assets = [
        {
            "host": "127.0.0.1",
            "port": 80,
            "service": "http",
        }
    ]

    outfile = tmp_path / "report.pdf"

    report.write(
        assets,
        outfile,
    )

    assert outfile.exists()

    assert outfile.stat().st_size > 0
