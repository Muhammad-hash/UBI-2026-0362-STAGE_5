#!/bin/python

from recon.discovery.text import TextAdapter


def test_caps():

    adapter = TextAdapter()

    result = adapter.caps(
        "127.0.0.1",
        22557,
    )

    assert "response" in result
