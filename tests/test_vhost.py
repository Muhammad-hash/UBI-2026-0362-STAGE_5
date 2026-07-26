#!/bin/python

from recon.discovery.vhost import VHostDiscovery


def test_vhost_discovery():

    v = VHostDiscovery()

    result = v.enumerate("127.0.0.1")

    assert len(result) == 3
    assert result[0]["vhost"] == "www"
    assert result[1]["status"] == 403
