#!/bin/python

from recon.discovery.http_probe import HTTPProbe


def test_http_probe():

    probe = HTTPProbe()

    result = probe.probe("http://127.0.0.1:1")

    assert isinstance(result, dict)
