#!/bin/python

from recon.discovery.technology import TechnologyDiscovery


def test_technology():

    tech = TechnologyDiscovery()

    asset = {
        "service": "http",
        "banner": "Server: nginx/1.25.3"
    }

    result = tech.identify(asset)

    assert result["technology"] == "nginx"
    assert result["version"] == "1.25.3"
    assert result["category"] == "web-server"
