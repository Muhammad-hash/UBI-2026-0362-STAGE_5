#!/bin/python

#!/usr/bin/env python3

import xml.etree.ElementTree as ET


class XMLParser:

    def parse(self, xml_data):

        root = ET.fromstring(xml_data)

        host = root.find("address").attrib["addr"]

        port = root.find("ports/port").attrib["portid"]

        protocol = root.find("ports/port").attrib["protocol"]

        service = root.find("ports/port/service").attrib["name"]

        state = root.find("ports/port/state").attrib["state"]

        return {
            "host": host,
            "port": int(port),
            "transport": protocol,
            "service": service,
            "state": state,
        }
