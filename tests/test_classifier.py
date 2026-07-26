#!/bin/python

from recon.discovery.classifier import ServiceClassifier


def test_classifier():

    classifier = ServiceClassifier()

    result = classifier.classify(
        "127.0.0.1",
        19271,
    )

    assert "protocol" in result
