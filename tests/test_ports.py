#!/bin/python

from recon.discovery.ports import PortDiscovery
from recon.scope.loader import ScopeLoader
from recon.scope.validator import ScopeValidator


def test_port_scan():

    loader = ScopeLoader().load(
        "../EVIDENCE PACK/ethical-hacking-stage-5-shared-b1/evidence/lab-runtime/scope.csv"
    )

    scope = ScopeValidator(loader)

    scanner = PortDiscovery(scope)

    results = scanner.scan(
        "127.0.0.1",
        [19271, 22557, 26508],
    )

    assert isinstance(results, list)
