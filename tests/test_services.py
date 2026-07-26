#!/bin/python

from recon.discovery.services import ServiceDiscovery


def test_service_detection():

    detector = ServiceDiscovery()

    assert detector.identify(22) == "ssh"

    assert detector.identify(80) == "http"

    assert detector.identify(443) == "https"

    assert detector.identify(3306) == "mysql"

    assert detector.identify(9999) == "unknown"
