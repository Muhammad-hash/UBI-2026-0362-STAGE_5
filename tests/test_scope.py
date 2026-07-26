#!/bin/python

from recon.scope import ScopeLoader
from recon.scope import ScopeValidator


def test_scope_loader():

    loader = ScopeLoader().load(
        "../EVIDENCE PACK/ethical-hacking-stage-5-shared-b1/evidence/lab-runtime/scope.csv"
    )

    assert len(loader.allowed) == 2
    assert len(loader.denied) == 2


def test_scope_validator():

    loader = ScopeLoader().load(
        "../EVIDENCE PACK/ethical-hacking-stage-5-shared-b1/evidence/lab-runtime/scope.csv"
    )

    validator = ScopeValidator(loader)

    assert validator.allowed("127.0.0.1", 19271)

    assert not validator.allowed("127.0.0.1", 26508)
