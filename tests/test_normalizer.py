#!/bin/python

from recon.evidence.normalize import Normalizer


def test_normalization():

    n = Normalizer()

    record = {

        "host": "127.0.0.1",

        "port": 80,

        "transport": "tcp",

        "service": "http"

    }

    result = n.normalize(

        record,

        "nmap",

        "raw-output/nmap.xml"

    )

    assert result["target"] == "127.0.0.1"

    assert result["port"] == 80

    assert result["service"] == "http"

    assert result["source_tool"] == "nmap"

    assert result["schema_version"] == "1.0"
