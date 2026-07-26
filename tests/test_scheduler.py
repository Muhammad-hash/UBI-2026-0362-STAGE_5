#!/bin/python

from recon.core.scheduler import Scheduler


def test_scheduler():

    s = Scheduler()

    s.add("dns")

    s.add("ports")

    assert s.size() == 2

    assert s.next() == "dns"

    assert s.next() == "ports"

    assert s.empty()
