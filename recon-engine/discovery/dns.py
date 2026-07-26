#!/bin/python

#!/usr/bin/env python3

import socket


class DNSDiscovery:

    def resolve(self, host):

        try:

            ip = socket.gethostbyname(host)

            return {
                "host": host,
                "ip": ip,
                "status": "resolved"
            }

        except socket.gaierror:

            return {
                "host": host,
                "status": "failed"
            }
