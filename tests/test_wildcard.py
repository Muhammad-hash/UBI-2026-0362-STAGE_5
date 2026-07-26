#!/bin/python

from recon.discovery.wildcard import WildcardDetector


def test_wildcard_suppress():

    detector = WildcardDetector()

    baseline = {
        "status": 200,
        "bytes": 812,
        "body_hash": "aaa111",
    }

    candidate = {
        "status": 200,
        "bytes": 812,
        "body_hash": "aaa111",
    }

    assert detector.compare(
        baseline,
        candidate
    ) == "suppress"


def test_wildcard_retain():

    detector = WildcardDetector()

    baseline = {
        "status": 200,
        "bytes": 812,
        "body_hash": "aaa111",
    }

    candidate = {
        "status": 401,
        "bytes": 1240,
        "body_hash": "bbb222",
    }

    assert detector.compare(
        baseline,
        candidate
    ) == "retain"
