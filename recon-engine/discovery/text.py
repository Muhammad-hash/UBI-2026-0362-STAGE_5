#!/bin/python

#!/usr/bin/env python3

import socket


class TextAdapter:

    def __init__(self, timeout=3):

        self.timeout = timeout

    def send(self, host, port, command):

        sock = socket.create_connection(
            (host, port),
            timeout=self.timeout,
        )

        sock.settimeout(self.timeout)

        # Receive initial banner if present
        try:
            banner = sock.recv(4096)
        except Exception:
            banner = b""

        sock.sendall(
            command.encode() + b"\n"
        )

        response = b""

        while True:

            try:

                chunk = sock.recv(4096)

                if not chunk:
                    break

                response += chunk

            except socket.timeout:
                break

        sock.close()

        return {
            "banner": banner.decode(
                errors="ignore"
            ),
            "response": response.decode(
                errors="ignore"
            ),
        }

    def caps(self, host, port):

        return self.send(
            host,
            port,
            "CAPS",
        )

    def route(self, host, port):

        return self.send(
            host,
            port,
            "ROUTE",
        )
