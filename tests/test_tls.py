#!/bin/python

from recon.discovery.tls import TLSDiscovery


def test_tls_enabled():

    tls = TLSDiscovery()

    result = tls.inspect(
        "127.0.0.1",
        443,
    )

    assert result["enabled"] is True


def test_tls_disabled():

    tls = TLSDiscovery()

    result = tls.inspect(
        "127.0.0.1",
        80,
    )

    assert result["enabled"] is False
