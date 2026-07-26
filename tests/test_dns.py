#!/bin/python

from recon.discovery.dns import DNSDiscovery


def test_dns_localhost():

    dns = DNSDiscovery()

    result = dns.resolve("localhost")

    assert result["status"] == "resolved"

    assert result["ip"] == "127.0.0.1"
