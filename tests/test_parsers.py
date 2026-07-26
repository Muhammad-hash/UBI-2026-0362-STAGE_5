#!/bin/python

from recon.parsers.registry import ParserRegistry


def test_xml_parser():

    xml = (
        "<host>"
        "<address addr='192.0.2.10'/>"
        "<ports>"
        "<port protocol='tcp' portid='8443'>"
        "<state state='open'/>"
        "<service name='https'/>"
        "</port>"
        "</ports>"
        "</host>"
    )

    parser = ParserRegistry()

    result = parser.parse("xml", xml)

    assert result["port"] == 8443


def test_json_parser():

    parser = ParserRegistry()

    result = parser.parse(
        "json",
        {
            "host": "example",
            "ip": "192.0.2.1",
            "port": 80,
            "protocol": "tcp",
        },
    )

    assert result["transport"] == "tcp"


def test_line_parser():

    parser = ParserRegistry()

    result = parser.parse(
        "line",
        "192.0.2.12:8022 ssh OpenSSH_9.2",
    )

    assert result["service"] == "ssh"
