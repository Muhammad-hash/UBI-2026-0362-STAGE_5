#!/bin/python

from recon.parsers.commands import CommandParser


def test_command_parser():

    parser = CommandParser()

    sample = """
VERSION 1.0
CAPS
ROUTE
PING
AUTH NONE
"""

    result = parser.parse(sample)

    assert "CAPS" in result["commands"]

    assert "ROUTE" in result["commands"]

    assert result["version"] == "1.0"
