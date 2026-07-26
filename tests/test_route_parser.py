#!/bin/python

from recon.parsers.route import RouteParser


def test_route_parser():

    parser = RouteParser()

    sample = """
HOST: hidden.internal
PROOF: ABCD1234
"""

    result = parser.parse(sample)

    assert result["virtual_host"] == "hidden.internal"

    assert result["route_key"] == "ABCD1234"
