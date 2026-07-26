#!/bin/python

from recon.runtime.loader import RuntimeLoader


def test_runtime_loader():

    runtime = RuntimeLoader(
        "../EVIDENCE PACK/ethical-hacking-stage-5-shared-b1/evidence/lab-runtime/assignment.json"
    ).load()

    assert runtime.bind_address == "127.0.0.1"

    assert runtime.entry_url.startswith("http://")

    assert runtime.request_budget == 240

    assert runtime.rate_limit == 25

    assert len(runtime.authorized_ports) == 2
