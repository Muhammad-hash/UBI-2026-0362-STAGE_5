#!/bin/python

#!/usr/bin/env python3

import socket


class BannerDiscovery:

    def collect(self, host, port, timeout=3):

        try:

            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM,
            )

            sock.settimeout(timeout)

            sock.connect((host, port))

            try:

                banner = sock.recv(1024)

            except socket.timeout:

                banner = b""

            sock.close()

            return {
                "host": host,
                "port": port,
                "banner": banner.decode(
                    errors="ignore"
                ).strip()
            }

        except Exception:

            return {
                "host": host,
                "port": port,
                "banner": ""
            }
