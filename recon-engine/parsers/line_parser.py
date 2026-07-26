#!/bin/python

#!/usr/bin/env python3


class LineParser:

    def parse(self, line):

        endpoint, service, product = line.split()

        ip, port = endpoint.split(":")

        return {

            "ip": ip,

            "port": int(port),

            "service": service,

            "product": product,

        }
