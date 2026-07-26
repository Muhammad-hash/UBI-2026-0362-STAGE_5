#!/bin/python

##!/usr/bin/env python3

import socket


class PortDiscovery:

    def __init__(self, scope, limiter=None):
        self.scope = scope
        self.limiter = limiter

    def scan(self, host, ports, timeout=1):

        results = []

        for port in ports:

            if not self.scope.allowed(host, port):
                continue
            
            if self.limiter is not None:
                self.limiter.wait()
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)

            try:
                rc = sock.connect_ex((host, port))

                if rc == 0:
                    results.append(
                        {
                            "host": host,
                            "port": port,
                            "transport": "tcp",
                            "state": "open",
                        }
                    )

            finally:
                sock.close()

        return results
