#!/bin/python

from recon.discovery.banner import BannerDiscovery


def test_banner():

    banner = BannerDiscovery()

    result = banner.collect(
        "127.0.0.1",
        19271
    )

    assert "host" in result
    assert "port" in result
    assert "banner" in result
