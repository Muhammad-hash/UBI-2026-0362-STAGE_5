#!/bin/python

from pathlib import Path

from recon.evidence.ledger import RequestLedger


def test_request_written():

    ledger = RequestLedger(
        "run/test-ledger.csv"
    )

    ledger.record(
        "127.0.0.1",
        80,
        "tcp",
        "connect",
        "allowed",
    )

    assert Path(
        "run/test-ledger.csv"
    ).exists()
