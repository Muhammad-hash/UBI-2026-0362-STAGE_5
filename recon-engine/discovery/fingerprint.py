#!/bin/python

#!/usr/bin/env python3

class FingerprintDiscovery:

    def fingerprint(self, asset):

        service = asset.get("service", "").lower()

        if service in ("http", "https"):

            return {
                "technology": "Generic Web Server",
                "confidence": "medium",
            }

        if service == "ssh":

            return {
                "technology": "OpenSSH",
                "confidence": "high",
            }

        return {
            "technology": "Unknown",
            "confidence": "low",
        }
