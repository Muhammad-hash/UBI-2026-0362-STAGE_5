#!/bin/python

from recon.reporting.html import HTMLReport


def test_html_report(tmp_path):

    report = HTMLReport()

    assets = [
        {
            "host": "127.0.0.1",
            "port": 80,
            "service": "http",
        }
    ]

    outfile = tmp_path / "report.html"

    report.write(
        assets,
        outfile,
    )

    html = outfile.read_text()

    assert "127.0.0.1" in html
    assert "http" in html
    assert "<table" in html
