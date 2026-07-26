#!/bin/python

#!/usr/bin/env python3

import socket


class ServiceClassifier:
    """
    Determines whether an allowed service is
    HTTP or a line-oriented text protocol.
    """

    def __init__(self, timeout=3):

        self.timeout = timeout

    def classify(self, host, port):

        try:

            sock = socket.create_connection(
                (host, port),
                timeout=self.timeout,
            )

            sock.settimeout(self.timeout)

            # Try HTTP first
            sock.sendall(
                b"HEAD / HTTP/1.0\r\n\r\n"
            )

            response = sock.recv(512)

            sock.close()

            if response.startswith(b"HTTP/"):

                return {
                    "host": host,
                    "port": port,
                    "protocol": "http",
                }

        except Exception:
            pass

        try:

            sock = socket.create_connection(
                (host, port),
                timeout=self.timeout,
            )

            sock.settimeout(self.timeout)

            banner = sock.recv(512)

            sock.close()

            return {
                "host": host,
                "port": port,
                "protocol": "text",
                "banner": banner.decode(
                    errors="ignore"
                ),
            }

        except Exception:

            return {
                "host": host,
                "port": port,
                "protocol": "unknown",
            }
