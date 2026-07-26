#!/bin/python

from recon.discovery.fingerprint import FingerprintDiscovery


def test_http_fingerprint():

    fp = FingerprintDiscovery()

    result = fp.fingerprint(
        {
            "service": "http"
        }
    )

    assert result["technology"] == "Generic Web Server"


def test_unknown_fingerprint():

    fp = FingerprintDiscovery()

    result = fp.fingerprint(
        {
            "service": "smtp"
        }
    )

    assert result["technology"] == "Unknown"
